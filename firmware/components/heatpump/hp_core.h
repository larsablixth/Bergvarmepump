// The heat pump's own rules, with no hardware and no ESPHome in it, so that they can be tested on a
// computer (see firmware/tests). The rules come from docs/electrical-wiring-plan.md and docs/frikyla.md.
#pragma once
#include <cmath>
#include <cstdint>
#include <string>

namespace hp {

constexpr float NONE = NAN;
constexpr uint32_t NEVER = UINT32_MAX;

// Alarms. A latched alarm stays until the reset button is pressed; the others clear by themselves.
enum Alarm : uint32_t {
  A_LEAK = 1u << 0,             // latched: propane in the box
  A_GAS_FAULT = 1u << 1,        // propane sensor silent or faulty
  A_GAS_FAULT_REPEAT = 1u << 2, // latched: sensor failed three times in 24 h
  A_FAST_DROP = 1u << 3,        // latched: circuit pressure fell fast
  A_LOW_PRESSURE = 1u << 4,     // latched: pressure too low for the temperature, propane missing
  A_FAN_TEST = 1u << 5,         // latched: weekly fan test failed
  A_NO_AIRFLOW = 1u << 6,       // latched: fan told to run, but no air
  A_CHAIN = 1u << 7,            // latched: HP, LP, discharge thermostat or emergency stop opened
  A_TRIPS = 1u << 8,            // latched: three protective stops in 24 h
  A_GAS_TRACE = 1u << 9,        // 3-10 % LFL: fan runs, look for a leak
  A_GAS_OLD = 1u << 10,         // sensor nears the end of its life
  A_DRIVE = 1u << 11,           // drive tripped or silent
  A_EEV = 1u << 12,             // valve controller alarm or silent
  A_SENSOR = 1u << 13,          // a sensor the compressor needs is missing
  A_BRINE_COLD = 1u << 14,      // brine out too cold, waiting
  A_DHW_VALVE = 1u << 15,       // latched: hot water valve did not move
  A_POOL_VALVE = 1u << 16,      // pool valve or pool flow problem
  A_SHUNT_HOT = 1u << 17,       // radiator supply above 60 C, shunt closed
  A_IMMERSION = 1u << 18,       // overheat cut-out opened, or tank top sensor missing
  A_TEMP_SENSOR = 1u << 19,     // another temperature sensor is missing
  A_COOLING = 1u << 20,         // cooling: brine too warm, or valves not switched over
};
constexpr int A_COUNT = 21;
constexpr uint32_t LATCHED = A_LEAK | A_GAS_FAULT_REPEAT | A_FAST_DROP | A_LOW_PRESSURE | A_FAN_TEST | A_NO_AIRFLOW |
                             A_CHAIN | A_TRIPS | A_DHW_VALVE;
// Kept through a restart, so that switching the power off and on does not clear a leak alarm.
constexpr uint32_t PERSISTENT = A_LEAK | A_GAS_FAULT_REPEAT | A_FAST_DROP | A_LOW_PRESSURE | A_CHAIN;

// Settings that Home Assistant can change.
struct Settings {
  bool heating_on = true, dhw_on = true, pool_on = true, cooling_on = false;
  // Radiator supply temperature wanted at +10, 0, -10 and -20 C outdoors.
  float curve[4] = {28, 33, 39, 45};
  float curve_shift = 0;
  float summer_limit = 15;  // no house heating above this 24 h outdoor average
  float dhw_start = 50, dhw_stop = 57;
  float solar_stop = 75;
  bool additive_on = true;  // immersion heater helps in the coldest weather
  float cool_start = 25, cool_stop = 23.5f;
};

// How the plant is built. Not changed in daily use.
struct Config {
  bool valve_feedback = false;    // valves bought with end-position switches (DI6, DI7)
  bool immersion_contact = false; // cut-out has a spare contact (DI5)
  bool frikyla = false;           // cooling loop fitted
  float min_rps = 20, start_rps = 30, max_rps = 90, dhw_rps = 70, dhw_end_rps = 28;
  float pool_rps = 45;
  float full_flow_rps = 66;       // both pumps at full speed here
};

struct Inputs {
  // Propane sensor. gas_age is ms since the last valid answer, NEVER if none.
  uint32_t gas_age = NEVER;
  bool gas_measuring = false, gas_leak = false;
  uint16_t gas_faults = 0;
  float gas_lfl = NONE;
  // Circuit
  float p_dis = NONE, t_dis = NONE;        // bar(g), C; read by the ESP32 itself
  uint32_t eev_age = NEVER;                // valve controller (Modbus)
  float p_suc = NONE, t_suc = NONE, superheat = NONE;
  uint32_t drive_age = NEVER;              // drive (Modbus)
  float rps = NONE, heatsink = NONE;
  bool drive_tripped = false;
  // Digital inputs, true = the thing named is true
  bool airflow = false, chain_ok = false, drive_fault = false, eev_alarm = false;
  bool immersion_overheat = false, dhw_at_top = false, pool_at_pool = false, pool_flow = false;
  // Water and air
  float brine_in = NONE, brine_out = NONE, hp_flow = NONE, hp_return = NONE;
  float tank_top = NONE, tank_mid = NONE, tank_bot = NONE;
  float shunt_supply = NONE, pool_water = NONE, pool_return = NONE, outdoor = NONE, cool_supply = NONE;
  // From the network
  bool ha_pool_boost = false;  // already checked for age
  float pool_target = NONE;
  bool ha_cooling = false;     // Home Assistant is alive and sends a room temperature
  float room = NONE;
  int month = 0;               // 1-12, 0 = clock not set
};

struct Outputs {
  // Safety relays
  bool run_permit = false;  // KR
  bool fan_off = false;     // KF, true = fan stopped
  // Drive
  bool drive_run = false;
  float drive_rps = 0;
  int eev_open = -1;        // forced valve opening in %, -1 = the controller decides
  bool heater[3] = {false, false, false};
  bool dhw_valve = false, coil = false, coil_fan = false, pool_valve = false;
  bool shunt_open = false, shunt_close = false;
  bool radiator_pump = false, cooling_pump = false, heatsink_fan = false;
  float brine_pump = 0, heating_pump = 0;  // 0 = stop, else 0.2-1
  bool pool_pump_request = false;          // asks Home Assistant to run the pool's filter pump
};

// Buttons for testing and commissioning. The valves only obey in service mode.
struct Service {
  bool on = false;
  bool pumps = false, dhw_valve = false, pool_valve = false, coil = false;
  int shunt = 0;  // 1 open, -1 close
};

enum class State : uint8_t { OFF, PREPARE, START, RUN, VALVE_SLOW, VALVE_WAIT, STOPPING };
enum class Mode : uint8_t { NONE, DHW, HEAT, POOL, TEST };

const char *state_name(State s);
const char *mode_name(Mode m);
const char *alarm_text(int bit);
float psat_barg(float t);  // propane saturation pressure, bar(g)
float tsat(float barg);

// True once a condition has held without a break for a time.
class Held {
 public:
  bool operator()(bool cond, uint64_t now, uint32_t ms) {
    if (!cond) {
      this->since_ = 0;
      return false;
    }
    if (this->since_ == 0)
      this->since_ = now + 1;
    return now + 1 - this->since_ >= ms;
  }
  void clear() { this->since_ = 0; }

 private:
  uint64_t since_ = 0;
};

class Core {
 public:
  Config cfg;
  Settings set;
  Service service;
  Inputs in;
  Outputs out;

  // Call two to four times a second. now is ms since power-up and never goes backwards.
  void tick(uint64_t now);
  // Shelly-style requests from the energy controller: 0-2 heater steps, 3 pool, 4 pool above target.
  bool request(int id, bool on);
  bool request_active(int id) const;
  void reset_alarms();
  void restore(uint32_t latched, bool service_on);
  void run_fan(bool on) { this->fan_manual_ = on; }
  void test_fan() { this->fan_test_due_ = true; }
  void hygiene(bool on) { this->hygiene_ = on; }    // one-off 65 C after a long absence
  void test_run(float rps);                         // fixed speed for commissioning, 0 = off, ends after 2 h

  uint32_t alarms() const { return this->alarms_; }
  uint32_t persistent() const { return this->alarms_ & PERSISTENT; }
  bool compressor_allowed() const { return this->permit_; }
  bool compressor_on() const { return this->out.drive_run; }
  State state() const { return this->state_; }
  Mode mode() const { return this->mode_; }
  std::string status() const;
  std::string alarm_list() const;
  float supply_target() const { return this->shunt_target_; }
  float degree_minutes() const { return this->dm_; }
  float outdoor_mean() const { return this->out24_; }
  float speed_limit() const { return this->limit_; }
  bool hygiene_active() const { return this->hygiene_; }
  float test_rps() const { return this->test_rps_; }

 private:
  void raise_(uint32_t a) { this->alarms_ |= a; }
  void show_(uint32_t a, bool on) { this->alarms_ = on ? (this->alarms_ | a) : (this->alarms_ & ~a); }
  void kill_();                       // stop now, through hardware
  void soft_trip_(const char *why);   // protective stop, may restart by itself
  void filters_();
  void gas_();
  void circuit_leak_();
  void chain_();
  void fan_();
  void permit_check_();
  void demand_();
  void protect_();
  void compressor_();
  void radiator_side_();
  void brine_side_();
  void pumps_();
  void heaters_();
  void service_outputs_();
  float speed_target_();
  bool pool_condition_();
  float bottom_() const { return std::isnan(this->in.tank_bot) ? this->in.tank_mid : this->in.tank_bot; }
  bool at_speed_() const { return this->state_ == State::RUN || this->state_ == State::START; }
  uint64_t since_(uint64_t t) const { return this->now_ - t; }

  uint64_t now_ = 0, boot_ = 0, last_ = 0;
  float dt_ = 0;  // seconds
  bool booted_ = false;
  uint32_t alarms_ = 0;
  const char *trip_reason_ = "";

  // filters
  float out3_ = NONE, out24_ = NONE;
  // gas
  bool gas_bad_ = true, gas_was_bad_ = true, gas_ready_ = false;
  Held gas_good_, gas_clean_;
  uint64_t gas_fault_times_[3] = {0, 0, 0};
  int gas_fault_n_ = 0;
  uint64_t trace_t_ = 0, trace_times_[3] = {0, 0, 0};
  int trace_n_ = 0;
  Held trace_gone_;
  // pressure watch
  static constexpr int NP = 16;
  float p_hist_[NP] = {};
  uint64_t p_time_[NP] = {};
  int p_n_ = 0;
  uint64_t quiet_until_ = 0;  // no fast-drop check until then
  float cold_ = NONE;         // coldest place in the circuit, rises slowly
  Held low_p_;
  // chain
  Held chain_open_;
  // fan
  enum class FanTest : uint8_t { IDLE, STILL, BLOW } ftest_ = FanTest::IDLE;
  uint64_t ftest_t_ = 0, fan_ok_ = 0;
  bool fan_ok_ever_ = false, fan_test_due_ = false, fan_manual_ = false, fan_given_up_ = false;
  Held blow_no_air_, blow_air_, still_air_;
  // compressor
  bool permit_ = false;
  State state_ = State::OFF;
  Mode mode_ = Mode::NONE, want_ = Mode::NONE;
  uint64_t state_t_ = 0, stopped_ = 0, started_ = 0, mode_t_ = 0;
  bool gentle_ = false, valve_target_ = false;
  float cmd_ = 0, limit_ = 0;
  Held wrong_way_, slow_end_, sh_low_, no_turn_, no_lift_, brine_cold_, p_low_;
  uint64_t trips_[3] = {0, 0, 0};
  int trips_n_ = 0;
  float low_minutes_ = 0;
  uint64_t boost_until_ = 0;
  float mid_ref_ = NONE;
  // demand
  float dm_ = 0, mid_target_ = NONE, shunt_target_ = NONE;
  bool season_ = false, heat_want_ = false, dhw_want_ = false, pool_heat_ = false;
  uint64_t dhw_hold_ = 0;
  float test_rps_ = 0;
  uint64_t test_until_ = 0;
  // radiator side
  bool pool_active_ = false;
  uint64_t pool_t_ = 0, pool_hold_ = 0, shunt_t_ = 0, shunt_until_ = 0;
  int shunt_dir_ = 0;
  Held flow_ok_, pool_req_, pool_no_heat_, pool_pos_;
  // brine side
  bool coil_ = false, cooling_ = false, cool_cold_ = false;
  uint64_t cool_t_ = 0, cool_hold_ = 0;
  Held cool_warm_;
  float brine_trim_ = 0, water_trim_ = 0, dhw_pump_ = 0.2f;
  // heaters
  struct Req {
    bool on = false;
    uint64_t t = 0;
  } req_[5];
  Held no_comp_, additive_up_, additive_down_, solar_hot_;
  bool backup_top_ = false, backup_mid_ = false, hygiene_ = false, solar_full_ = false;
  int additive_ = 0;
};

}  // namespace hp
