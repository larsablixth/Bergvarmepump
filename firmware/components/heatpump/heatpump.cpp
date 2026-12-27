#include "heatpump.h"
#include <cmath>
#include "esphome/core/application.h"
#include "esphome/core/hal.h"
#include "esphome/core/log.h"
#ifdef USE_API
#include "esphome/components/api/api_server.h"
#endif

namespace esphome::heatpump {

static const char *const TAG = "heatpump";

void HeatPump::set_sensor(int index, sensor::Sensor *s, uint32_t max_age) {
  this->sensors_[index].source = s;
  this->sensors_[index].max_age = max_age;
  s->add_on_state_callback([this, index](float) {
    this->sensors_[index].time = millis();
    this->sensors_[index].seen = true;
  });
}

uint32_t HeatPump::age_(int index) const {
  const Reading &r = this->sensors_[index];
  return r.seen ? millis() - r.time : hp::NEVER;
}
float HeatPump::value_(int index) const {
  const Reading &r = this->sensors_[index];
  // An old value is not a value: a dead sensor must not look like a steady one.
  if (r.source == nullptr || !r.seen || (r.max_age != 0 && this->age_(index) > r.max_age))
    return NAN;
  return r.source->state;
}

void HeatPump::setup() {
  for (int8_t &w : this->written_)
    w = -1;
  this->last_ms_ = millis();
  this->store_ = global_preferences->make_preference<Saved>(0x48505631, true);
  if (this->store_.load(&this->saved_))
    this->core.restore(this->saved_.alarms, this->saved_.service != 0);
  this->write_(true);  // everything off, which means: compressor stopped and fan running
#ifdef USE_ESP32
  web_server_base::global_web_server_base->init();
  web_server_base::global_web_server_base->add_handler(this);
#endif
}

void HeatPump::loop() {
  const uint32_t now = millis();
  this->clock_ += now - this->last_ms_;  // 64 bits, because millis() starts over after 49 days
  this->last_ms_ = now;
  if (this->stopping_ || now - this->last_tick_ < 250)
    return;
  this->last_tick_ = now;

  for (int i = 0; i < 5; i++) {
    const uint8_t p = this->pending_[i].exchange(0);
    if (p != 0)
      this->core.request(i, p == 2);
  }
  this->read_();
  const uint32_t before = this->core.alarms();
  this->core.tick(this->clock_);
  if (this->core.alarms() != before)
    ESP_LOGW(TAG, "Alarms: %s", this->core.alarm_list().c_str());
  for (int i = 0; i < 5; i++)
    this->switch_on_[i] = i < 3 ? this->core.out.heater[i] : this->core.out.pool_valve;

  // All outputs are repeated every 10 s, in case a relay board has lost its memory.
  const bool force = now - this->last_write_ >= 10000;
  if (force)
    this->last_write_ = now;
  this->write_(force);
  this->command_drive_(false);
  this->command_valve_();
  this->save_();
}

void HeatPump::read_() {
  hp::Inputs &in = this->core.in;
  in.gas_age = std::max(std::max(this->age_(S_GAS_MODE), this->age_(S_GAS_LEAK)),
                        std::max(this->age_(S_GAS_FAULTS), this->age_(S_GAS_LFL)));
  in.gas_measuring = this->value_(S_GAS_MODE) == 1;
  in.gas_leak = this->value_(S_GAS_LEAK) >= 1;
  const float faults = this->value_(S_GAS_FAULTS);
  in.gas_faults = std::isnan(faults) ? 1 : static_cast<uint16_t>(faults);
  in.gas_lfl = this->value_(S_GAS_LFL);

  in.p_dis = this->value_(S_P_DIS);
  in.t_dis = this->value_(S_T_DIS);
  in.eev_age = std::max(this->age_(S_P_SUC), this->age_(S_SUPERHEAT));
  in.p_suc = this->value_(S_P_SUC);
  in.t_suc = this->value_(S_T_SUC);
  in.superheat = this->value_(S_SUPERHEAT);
  in.drive_age = std::max(this->age_(S_DRIVE_STATUS), this->age_(S_DRIVE_SPEED));
  in.rps = this->value_(S_DRIVE_SPEED);
  in.heatsink = this->value_(S_HEATSINK);
  const float status = this->value_(S_DRIVE_STATUS);
  in.drive_tripped = !std::isnan(status) && (static_cast<uint16_t>(status) & 0x02) != 0;

  in.airflow = this->input_(I_AIRFLOW);
  in.chain_ok = this->input_(I_CHAIN);
  in.drive_fault = this->input_(I_DRIVE_FAULT);
  in.eev_alarm = this->input_(I_VALVE_ALARM);
  in.immersion_overheat = this->input_(I_OVERHEAT);
  in.dhw_at_top = this->input_(I_DHW_AT_TOP);
  in.pool_at_pool = this->input_(I_POOL_AT_POOL);
  in.pool_flow = this->input_(I_POOL_FLOW);

  in.brine_in = this->value_(S_BRINE_IN);
  in.brine_out = this->value_(S_BRINE_OUT);
  in.hp_flow = this->value_(S_FLOW);
  in.hp_return = this->value_(S_RETURN);
  in.tank_top = this->value_(S_TANK_TOP);
  in.tank_mid = this->value_(S_TANK_MID);
  in.tank_bot = this->value_(S_TANK_BOT);
  in.shunt_supply = this->value_(S_SHUNT);
  in.outdoor = this->value_(S_OUTDOOR);
  in.pool_water = this->value_(S_POOL_WATER);
  in.pool_return = this->value_(S_POOL_RETURN);
  in.cool_supply = this->value_(S_COOL_SUPPLY);

  // Home Assistant's wishes count only while it is there, plus a short time after.
  const uint32_t now = millis();
#ifdef USE_API
  if (api::global_api_server != nullptr && api::global_api_server->is_connected()) {
    this->connected_ = now;
    this->was_connected_ = true;
  }
#endif
  const uint32_t gone = this->was_connected_ ? now - this->connected_ : hp::NEVER;
  in.ha_pool_boost = gone < 2 * 60 * 1000 && this->input_(I_POOL_BOOST);
  in.pool_target = this->value_(S_POOL_TARGET);
  in.ha_cooling = gone < 10 * 60 * 1000;
  in.room = this->value_(S_ROOM);
}

void HeatPump::write_(bool force) {
  const hp::Outputs &o = this->core.out;
  const bool want[O_COUNT] = {o.run_permit, o.fan_off, o.heater[0], o.heater[1], o.heater[2], o.dhw_valve, o.coil, o.coil_fan,
                              o.pool_valve, o.shunt_open, o.shunt_close, o.radiator_pump, o.cooling_pump, o.heatsink_fan};
  // Everything that switches off goes first, so that the shunt motor never gets both directions at once.
  for (int pass = 0; pass < 2; pass++) {
    for (int i = 0; i < O_COUNT; i++) {
      if (this->outputs_[i] == nullptr || want[i] != (pass == 1) || (!force && this->written_[i] == want[i]))
        continue;
      this->outputs_[i]->set_state(want[i]);
      this->written_[i] = want[i];
    }
  }
  const float speed[2] = {o.brine_pump, o.heating_pump};
  for (int i = 0; i < 2; i++) {
    if (this->pumps_[i] == nullptr || (!force && std::fabs(this->pump_written_[i] - speed[i]) < 0.005f))
      continue;
    // Heating-type PWM signal: 10 % = full speed, 84 % = lowest speed, above 95 % = stop.
    this->pumps_[i]->set_level(speed[i] <= 0 ? 0.98f : 0.84f - 0.74f * speed[i]);
    this->pump_written_[i] = speed[i];
  }
}

// The drive gets its command every 2 s. It stops by itself if it hears nothing (P6-04 and P6-05).
void HeatPump::command_drive_(bool force) {
  const hp::Outputs &o = this->core.out;
  const uint32_t now = millis();
  const bool changed = o.drive_run != this->drive_run_ || std::fabs(o.drive_rps - this->drive_rps_) >= 0.5f;
  if (!force && now - this->drive_sent_ < (changed ? 500 : 2000))
    return;
  this->drive_sent_ = now;
  this->drive_run_ = o.drive_run;
  this->drive_rps_ = o.drive_rps;
  const uint16_t values[2] = {static_cast<uint16_t>(o.drive_run ? 1 : 0),
                              static_cast<uint16_t>(std::lround(o.drive_rps * 10))};
  // Registers 1 (control word) and 2 (speed, 600 = 60.0 rps); register 1 has address 0.
  if (!this->drive_.write_multiple_registers(0, values))
    ESP_LOGW(TAG, "Command to the drive was not sent");
}

// Service mode holds the expansion valve open: run by Modbus instead of by the RUN input, and a forced opening.
// Written only when it changes, because the valve controller stores its settings.
void HeatPump::command_valve_() {
  const int8_t want = this->core.out.eev_open >= 0 ? 1 : -1;
  if (this->valve_open_ == want || (this->valve_open_ == 0 && want == -1)) {
    return;
  }
  this->valve_open_ = want;
  auto send = [this](uint16_t reg, int value) {
    this->valve_.write_single_register(reg - this->valve_offset_, static_cast<uint16_t>(value));
  };
  if (want == 1) {
    send(73, this->core.out.eev_open * 10);
    send(77, 2);
    send(101, 1);
  } else {
    send(101, 0);
    send(73, -10);
    send(77, 1);
  }
}

void HeatPump::save_() {
  const Saved s{this->core.persistent(), static_cast<uint8_t>(this->core.service.on)};
  if (s.alarms == this->saved_.alarms && s.service == this->saved_.service)
    return;
  this->saved_ = s;
  this->store_.save(&s);
  global_preferences->sync();
}

void HeatPump::safe_state() {
  this->stopping_ = true;
  this->core.out = hp::Outputs();
  this->write_(true);
  this->command_drive_(true);
}

void HeatPump::dump_config() {
  ESP_LOGCONFIG(TAG, "Heat pump controller:");
  ESP_LOGCONFIG(TAG, "  Valve feedback: %s, cooling loop: %s", YESNO(this->core.cfg.valve_feedback), YESNO(this->core.cfg.frikyla));
  ESP_LOGCONFIG(TAG, "  Alarms: %s", this->core.alarm_list().c_str());
}

#ifdef USE_ESP32
bool HeatPump::canHandle(AsyncWebServerRequest *request) const {
  char buf[AsyncWebServerRequest::URL_BUF_SIZE];
  const StringRef url = request->url_to(buf);
  return url == "/rpc/Switch.Set" || url == "/rpc/Switch.GetStatus";
}
void HeatPump::handleRequest(AsyncWebServerRequest *request) {
  char buf[AsyncWebServerRequest::URL_BUF_SIZE];
  const bool set = request->url_to(buf) == "/rpc/Switch.Set";
  const std::string id_text = request->hasArg("id") ? request->arg("id") : "";
  if (id_text.size() != 1 || id_text[0] < '0' || id_text[0] > '4') {
    request->send(404, "application/json", "{\"code\":404,\"message\":\"no such switch\"}");
    return;
  }
  const int id = id_text[0] - '0';
  const bool is_on = this->switch_on_[id];
  if (!set) {
    const std::string body = std::string("{\"id\":") + id_text + ",\"output\":" + (is_on ? "true" : "false") + "}";
    request->send(200, "application/json", body.c_str());
    return;
  }
  const std::string on = request->hasArg("on") ? request->arg("on") : "";
  if (on != "true" && on != "false") {
    request->send(400, "application/json", "{\"code\":400,\"message\":\"on must be true or false\"}");
    return;
  }
  this->pending_[id] = on == "true" ? 2 : 1;
  request->send(200, "application/json", is_on ? "{\"was_on\":true}" : "{\"was_on\":false}");
}
#endif

}  // namespace esphome::heatpump
