// Connects the rules in hp_core to ESPHome's sensors, outputs, Modbus and web server.
#pragma once
#include <atomic>
#include "esphome/components/binary_sensor/binary_sensor.h"
#include "esphome/components/modbus/modbus.h"
#include "esphome/components/output/binary_output.h"
#include "esphome/components/output/float_output.h"
#include "esphome/components/sensor/sensor.h"
#include "esphome/core/component.h"
#include "esphome/core/preferences.h"
#include "hp_core.h"
#ifdef USE_ESP32
#include "esphome/components/web_server_base/web_server_base.h"
#endif

namespace esphome::heatpump {

// Same order as in __init__.py
enum SensorIndex {
  S_GAS_MODE, S_GAS_LEAK, S_GAS_FAULTS, S_GAS_LFL, S_P_DIS, S_T_DIS, S_P_SUC, S_T_SUC, S_SUPERHEAT, S_DRIVE_STATUS,
  S_DRIVE_SPEED, S_HEATSINK, S_BRINE_IN, S_BRINE_OUT, S_FLOW, S_RETURN, S_TANK_TOP, S_TANK_MID, S_TANK_BOT, S_SHUNT,
  S_OUTDOOR, S_POOL_WATER, S_POOL_RETURN, S_COOL_SUPPLY, S_POOL_TARGET, S_ROOM, S_COUNT
};
enum InputIndex {
  I_AIRFLOW, I_CHAIN, I_DRIVE_FAULT, I_VALVE_ALARM, I_OVERHEAT, I_DHW_AT_TOP, I_POOL_AT_POOL, I_POOL_FLOW, I_POOL_BOOST, I_COUNT
};
enum OutputIndex {
  O_RUN, O_FAN_OFF, O_HEATER1, O_HEATER2, O_HEATER3, O_DHW, O_COIL, O_COIL_FAN, O_POOL, O_SHUNT_OPEN, O_SHUNT_CLOSE,
  O_RADIATOR_PUMP, O_COOLING_PUMP, O_HEATSINK_FAN, O_COUNT
};

class HeatPump : public Component
#ifdef USE_ESP32
    , public AsyncWebHandler
#endif
{
 public:
  hp::Core core;

  void set_modbus(modbus::ModbusClientHub *bus, uint8_t drive, uint8_t valve, int valve_offset) {
    this->drive_.set_parent(bus);
    this->drive_.set_address(drive);
    this->valve_.set_parent(bus);
    this->valve_.set_address(valve);
    this->valve_offset_ = valve_offset;
  }
  void set_plant(bool feedback, bool immersion, bool cooling) {
    this->core.cfg.valve_feedback = feedback;
    this->core.cfg.immersion_contact = immersion;
    this->core.cfg.frikyla = cooling;
  }
  void set_sensor(int index, sensor::Sensor *s, uint32_t max_age);
  void set_input(int index, binary_sensor::BinarySensor *b) { this->inputs_[index] = b; }
  void set_output(int index, output::BinaryOutput *o) { this->outputs_[index] = o; }
  void set_pump(int index, output::FloatOutput *o) { this->pumps_[index] = o; }

  void setup() override;
  void loop() override;
  void dump_config() override;
  // Before an update or a restart: compressor off and fan on, while there is still a program to do it.
  void on_shutdown() override { this->safe_state(); }
  void safe_state();
  float get_setup_priority() const override { return setup_priority::DATA; }

  void service_mode(bool on) { this->core.service.on = on; }

#ifdef USE_ESP32
  // The energy controller talks to this as if it were a Shelly: /rpc/Switch.Set?id=0&on=true
  bool canHandle(AsyncWebServerRequest *request) const override;
  void handleRequest(AsyncWebServerRequest *request) override;
#endif

 protected:
  float value_(int index) const;
  uint32_t age_(int index) const;
  bool input_(int index) const { return this->inputs_[index] != nullptr && this->inputs_[index]->state; }
  void read_();
  void write_(bool force);
  void command_drive_(bool force);
  void command_valve_();
  void save_();

  struct Reading {
    sensor::Sensor *source = nullptr;
    uint32_t max_age = 0, time = 0;
    bool seen = false;
  } sensors_[S_COUNT];
  binary_sensor::BinarySensor *inputs_[I_COUNT] = {};
  output::BinaryOutput *outputs_[O_COUNT] = {};
  output::FloatOutput *pumps_[2] = {};
  int8_t written_[O_COUNT];
  float pump_written_[2] = {-1, -1};
  modbus::ModbusClientDevice drive_, valve_;
  int valve_offset_ = 1;

  uint64_t clock_ = 0;
  uint32_t last_ms_ = 0, last_tick_ = 0, last_write_ = 0, drive_sent_ = 0, connected_ = 0;
  bool drive_run_ = false, was_connected_ = false, stopping_ = false;
  float drive_rps_ = 0;
  int8_t valve_open_ = 0;  // 0 = not told yet, 1 = forced open, -1 = normal

  struct Saved {
    uint32_t alarms;
    uint8_t service;
  } saved_{0, 0};
  ESPPreferenceObject store_;

  // The web server runs in its own task, so requests are handed over here. 0 = none, 1 = off, 2 = on
  std::atomic<uint8_t> pending_[5] = {};
  std::atomic<bool> switch_on_[5] = {};
};

}  // namespace esphome::heatpump
