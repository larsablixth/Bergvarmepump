#include "hp_core.h"
#include <algorithm>

namespace hp {

namespace {
constexpr uint64_t SEC = 1000, MIN = 60 * SEC, HOUR = 60 * MIN, DAY = 24 * HOUR;

bool ok(float x) { return !std::isnan(x); }
float clamp(float x, float lo, float hi) { return x < lo ? lo : (x > hi ? hi : x); }
float lower(float a, float b) { return !ok(a) ? b : (!ok(b) ? a : std::min(a, b)); }

// Remembers a time and says if this was the third within 24 h.
bool third(uint64_t *t, int &n, uint64_t now) {
  if (n == 3) {
    t[0] = t[1];
    t[1] = t[2];
    n = 2;
  }
  t[n++] = now;
  return n == 3 && now - t[0] < DAY;
}
}  // namespace

// Antoine equation for propane, within about 4 % of the tables from -20 to 75 C.
float psat_barg(float t) { return std::pow(10.0f, 4.53678f - 1149.36f / (t + 298.056f)) - 1.013f; }
float tsat(float p) { return 1149.36f / (4.53678f - std::log10(p + 1.013f)) - 298.056f; }

const char *state_name(State s) {
  switch (s) {
    case State::OFF: return "Off";
    case State::PREPARE: return "Starting pumps";
    case State::START: return "Starting";
    case State::RUN: return "Running";
    case State::VALVE_SLOW: return "Slowing for valve";
    case State::VALVE_WAIT: return "Moving valve";
    case State::STOPPING: return "Stopping";
  }
  return "";
}
const char *mode_name(Mode m) {
  switch (m) {
    case Mode::NONE: return "Nothing needed";
    case Mode::DHW: return "Hot water";
    case Mode::HEAT: return "House heating";
    case Mode::POOL: return "Pool";
    case Mode::TEST: return "Test run";
  }
  return "";
}
const char *alarm_text(int bit) {
  static const char *const TEXT[A_COUNT] = {
      "PROPANE LEAK: fan on, compressor locked",
      "Propane sensor silent or faulty",
      "Propane sensor has failed 3 times in 24 h",
      "Circuit pressure fell fast: possible leak",
      "Circuit pressure too low: propane may be missing",
      "Fan test failed",
      "Fan told to run, but no airflow",
      "Safety chain opened (pressure, hot gas or emergency stop)",
      "Three protective stops in 24 h",
      "Trace of propane: look for a leak",
      "Propane sensor near end of life: order a new one",
      "Compressor drive tripped or silent",
      "Expansion valve controller alarm or silent",
      "Sensor missing: compressor stopped",
      "Brine too cold: waiting",
      "Hot water valve did not move",
      "Pool valve or pool flow problem",
      "Radiator supply too hot: shunt closed",
      "Immersion heater overheat or tank sensor missing",
      "Temperature sensor missing",
      "Cooling: brine too warm or valves not switched",
  };
  return bit >= 0 && bit < A_COUNT ? TEXT[bit] : "";
}

std::string Core::alarm_list() const {
  std::string s;
  for (int i = 0; i < A_COUNT; i++) {
    if (this->alarms_ & (1u << i)) {
      if (!s.empty())
        s += "; ";
      s += alarm_text(i);
    }
  }
  if (this->alarms_ & A_TRIPS)
    s += std::string(" (last: ") + this->trip_reason_ + ")";
  return s.empty() ? "None" : s;
}

std::string Core::status() const {
  if (this->service.on)
    return "Service mode";
  if (this->state_ != State::OFF)
    return std::string(mode_name(this->mode_)) + ": " + state_name(this->state_);
  if (!this->permit_)
    return this->alarms_ & (LATCHED | A_GAS_FAULT) ? "Locked: see alarms" : "Checking before start";
  if (this->want_ != Mode::NONE)
    return "Waiting to start";
  return this->cooling_ ? "Cooling" : "Resting";
}

bool Core::request(int id, bool on) {
  if (id < 0 || id > 4)
    return false;
  this->req_[id].on = on;
  this->req_[id].t = this->now_;
  return true;
}
bool Core::request_active(int id) const { return this->req_[id].on && this->since_(this->req_[id].t) < 2 * MIN; }

void Core::restore(uint32_t latched, bool service_on) {
  this->alarms_ |= latched & PERSISTENT;
  this->service.on = service_on;
}
void Core::reset_alarms() {
  this->alarms_ &= ~LATCHED;
  this->trips_n_ = 0;
  this->gas_fault_n_ = 0;
  this->trace_n_ = 0;
  this->low_p_.clear();
  this->p_n_ = 0;
  this->fan_given_up_ = false;
  this->fan_test_due_ = true;  // prove the fan again before the compressor may run
  this->fan_ok_ever_ = false;
}
void Core::test_run(float rps) {
  this->test_rps_ = rps <= 0 ? 0 : clamp(rps, this->cfg.min_rps, this->cfg.max_rps);
  this->test_until_ = this->now_ + 2 * HOUR;
}

void Core::kill_() {
  if (this->state_ != State::OFF) {
    this->stopped_ = this->now_;
    this->quiet_until_ = this->now_ + 30 * SEC;
  }
  this->state_ = State::OFF;
  this->state_t_ = this->now_;
  this->mode_ = Mode::NONE;
  this->mid_ref_ = NONE;
  this->cmd_ = 0;
  this->out.drive_run = false;
  this->out.run_permit = false;
}
void Core::soft_trip_(const char *why) {
  this->trip_reason_ = why;
  this->kill_();
  if (third(this->trips_, this->trips_n_, this->now_))
    this->raise_(A_TRIPS);
}

void Core::tick(uint64_t now) {
  if (!this->booted_) {
    this->booted_ = true;
    this->boot_ = this->last_ = now;
    this->stopped_ = now;  // unknown, so take the full minimum off time
    this->limit_ = this->cfg.max_rps;
  }
  this->now_ = now;
  this->dt_ = std::min<uint64_t>(now - this->last_, 5000) / 1000.0f;
  this->last_ = now;

  this->out.eev_open = -1;
  this->filters_();
  this->gas_();
  this->chain_();
  this->circuit_leak_();
  this->permit_check_();
  this->demand_();
  this->protect_();
  this->compressor_();
  this->radiator_side_();
  this->brine_side_();
  this->pumps_();
  this->heaters_();
  this->fan_();
  if (this->service.on)
    this->service_outputs_();
}

void Core::filters_() {
  const float t = this->in.outdoor;
  if (ok(t)) {
    if (!ok(this->out24_))
      this->out3_ = this->out24_ = t;
    this->out3_ += (t - this->out3_) * this->dt_ / (3 * 3600.0f);
    this->out24_ += (t - this->out24_) * this->dt_ / (24 * 3600.0f);
  } else if (!ok(this->out24_) && this->since_(this->boot_) > 2 * MIN) {
    this->out3_ = this->out24_ = 0;  // never seen: heat as for 0 C rather than not at all
  }
  this->show_(A_TEMP_SENSOR, this->since_(this->boot_) > MIN &&
                                 (!ok(t) || !ok(this->in.tank_mid) || !ok(this->in.tank_bot) || !ok(this->in.shunt_supply) || !ok(this->in.hp_flow) ||
                                  !ok(this->in.brine_in)));
}

// --- Propane sensor. Everything that is not a good reading counts as a fault. ---
void Core::gas_() {
  const Inputs &i = this->in;
  const bool fresh = i.gas_age <= 5 * SEC;
  const bool good = fresh && i.gas_measuring && ok(i.gas_lfl) && i.gas_lfl >= 0 && (i.gas_faults & 0x3B) == 0;

  // The leak itself is acted on at once, also from a sensor that reports a fault.
  if (fresh && (i.gas_leak || (ok(i.gas_lfl) && i.gas_lfl >= 10)))
    this->raise_(A_LEAK);

  const bool ready = this->gas_good_(good, this->now_, 60 * SEC);
  if (ready)
    this->gas_ready_ = true;
  // 60 s to wake up after power-on, without counting it as a fault.
  const bool waking = !this->gas_ready_ && this->since_(this->boot_) < 60 * SEC;
  // Once bad, it takes 60 s of good readings to be trusted again.
  this->gas_bad_ = !good || (this->gas_was_bad_ && !ready);
  if (!good && !this->gas_was_bad_ && third(this->gas_fault_times_, this->gas_fault_n_, this->now_))
    this->raise_(A_GAS_FAULT_REPEAT);
  this->gas_was_bad_ = this->gas_bad_;
  this->show_(A_GAS_FAULT, this->gas_bad_ && !waking && !(good && !this->gas_ready_));

  // A trace: the fan runs until the box has been clean for 10 minutes. A trace that will not go away, or comes back
  // a third time in 24 h, is a leak, even though the fan keeps it far below 10 %.
  if (fresh && i.gas_lfl >= 3) {
    if (!(this->alarms_ & A_GAS_TRACE)) {
      this->trace_t_ = this->now_;
      if (third(this->trace_times_, this->trace_n_, this->now_))
        this->raise_(A_LEAK);
    }
    this->raise_(A_GAS_TRACE);
  }
  if ((this->alarms_ & A_GAS_TRACE) && fresh && i.gas_lfl >= 1 && this->since_(this->trace_t_) > 15 * MIN)
    this->raise_(A_LEAK);
  if (this->trace_gone_(fresh && i.gas_lfl < 1, this->now_, 10 * MIN))
    this->show_(A_GAS_TRACE, false);
  this->show_(A_GAS_OLD, fresh && (i.gas_faults & 0x40));
  if (this->alarms_ & (A_LEAK | A_GAS_FAULT | A_GAS_FAULT_REPEAT))
    this->kill_();
}

// --- Hardwired chain: it has already cut the power, the program only follows. ---
void Core::chain_() {
  if (this->service.on || this->since_(this->boot_) < 10 * SEC) {
    this->chain_open_.clear();
    if (!this->in.chain_ok)
      this->kill_();
    return;
  }
  if (!this->in.chain_ok)
    this->kill_();
  if (this->chain_open_(!this->in.chain_ok, this->now_, 1 * SEC))
    this->raise_(A_CHAIN);
}

// --- Leak signs from the circuit itself. ---
void Core::circuit_leak_() {
  const Inputs &i = this->in;
  // Fast drop: more than 0.5 bar/s over 3 s. The compressor stopping, starting or changing tank level moves the
  // pressure quickly without any leak, so there is a short quiet time around those.
  const bool watching = ok(i.p_dis) && !this->service.on && this->now_ >= this->quiet_until_;
  if (!watching) {
    this->p_n_ = 0;
  } else if (this->p_n_ == 0 || this->now_ - this->p_time_[this->p_n_ - 1] >= 250) {
    if (this->p_n_ == NP) {
      for (int k = 1; k < NP; k++) {
        this->p_hist_[k - 1] = this->p_hist_[k];
        this->p_time_[k - 1] = this->p_time_[k];
      }
      this->p_n_--;
    }
    this->p_hist_[this->p_n_] = i.p_dis;
    this->p_time_[this->p_n_++] = this->now_;
    for (int k = 0; k < this->p_n_ - 1; k++) {
      const uint64_t age = this->now_ - this->p_time_[k];
      if (age >= 3 * SEC && age <= 5 * SEC && (this->p_hist_[k] - i.p_dis) / (age / 1000.0f) > 0.5f) {
        this->raise_(A_FAST_DROP);
        break;
      }
    }
  }

  // Standstill: as long as there is liquid propane, no place can have a lower pressure than the coldest spot gives.
  // There is no sensor for the box air, so the coldest pipe sensor is used. It may only rise 5 K an hour, because the
  // evaporator warms up more slowly than the pipes.
  float cold = lower(lower(i.brine_in, i.brine_out), lower(i.t_dis, i.eev_age < 30 * SEC ? i.t_suc : NONE));
  if (ok(cold))
    this->cold_ = ok(this->cold_) ? std::min(cold, this->cold_ + this->dt_ * 5 / 3600.0f) : cold;
  const float p = lower(i.p_dis, i.eev_age < 30 * SEC ? i.p_suc : NONE);
  const bool still = this->state_ == State::OFF && this->since_(this->stopped_) > 30 * MIN;
  const bool low = still && !this->service.on && ok(p) && ok(this->cold_) && p < psat_barg(this->cold_ - 2) - 0.2f;
  if (this->low_p_(low, this->now_, 10 * MIN))
    this->raise_(A_LOW_PRESSURE);
  if (this->alarms_ & (A_FAST_DROP | A_LOW_PRESSURE))
    this->kill_();
}

// --- The fan. It runs unless everything is known to be fine. ---
void Core::fan_() {
  const bool air = this->in.airflow;
  const bool gas_alarm = this->alarms_ & (A_LEAK | A_GAS_FAULT | A_GAS_FAULT_REPEAT | A_GAS_TRACE | A_FAST_DROP | A_LOW_PRESSURE);
  const bool waking = !this->gas_ready_;
  // An open chain runs the fan by itself (circuit C); follow it so that the airflow is checked too.
  const bool need = gas_alarm || waking || this->service.on || this->fan_manual_ || !this->in.chain_ok;

  if (this->ftest_ == FanTest::IDLE && this->fan_ok_ever_ && this->since_(this->fan_ok_) > 7 * DAY)
    this->fan_test_due_ = true;
  if (this->ftest_ == FanTest::IDLE && !this->fan_ok_ever_ && !(this->alarms_ & (A_FAN_TEST | A_NO_AIRFLOW)))
    this->fan_test_due_ = true;

  bool blow = need;
  if (need) {
    this->ftest_ = FanTest::IDLE;
  } else {
    switch (this->ftest_) {
      case FanTest::IDLE:
        if (this->fan_test_due_) {
          this->fan_test_due_ = false;
          this->ftest_ = FanTest::STILL;
          this->ftest_t_ = this->now_;
          this->still_air_.clear();
        }
        break;
      case FanTest::STILL:  // first the switch must say "no air" with the fan off
        if (this->still_air_(!air, this->now_, 15 * SEC)) {
          this->ftest_ = FanTest::BLOW;
          this->ftest_t_ = this->now_;
          this->blow_air_.clear();
        } else if (this->since_(this->ftest_t_) > 2 * MIN) {
          this->raise_(A_FAN_TEST);
          this->ftest_ = FanTest::IDLE;
        }
        break;
      case FanTest::BLOW:  // then "air" without a break for the last 40 s of one minute
        blow = true;
        if (this->blow_air_(air, this->now_, 40 * SEC)) {
          if (this->since_(this->ftest_t_) >= 60 * SEC) {
            this->ftest_ = FanTest::IDLE;
            this->fan_ok_ = this->now_;
            this->fan_ok_ever_ = true;
          }
        } else if (this->since_(this->ftest_t_) >= 60 * SEC) {
          this->raise_(A_FAN_TEST);  // the fan achieves nothing, so it is stopped again
          this->ftest_ = FanTest::IDLE;
        }
        break;
    }
  }
  if (this->blow_no_air_(need && !air, this->now_, 20 * SEC))
    this->raise_(A_NO_AIRFLOW);
  if (this->alarms_ & (A_FAN_TEST | A_NO_AIRFLOW))
    this->kill_();
  this->out.fan_off = !blow;
}

// --- May the compressor run at all? ---
void Core::permit_check_() {
  const Inputs &i = this->in;
  const bool settled = this->since_(this->boot_) > 60 * SEC;
  const bool sensors = ok(i.p_dis) && ok(i.t_dis) && ok(i.brine_out) && ok(this->bottom_());
  this->show_(A_SENSOR, settled && !sensors);
  const bool drive = i.drive_age < 10 * SEC && !i.drive_tripped && !i.drive_fault;
  const bool eev = i.eev_age < 30 * SEC && !i.eev_alarm && ok(i.p_suc) && ok(i.superheat);
  // With the chain open the drive has no mains and cannot answer; the chain alarm says it all.
  this->show_(A_DRIVE, settled && i.chain_ok && !this->service.on && !drive);
  this->show_(A_EEV, settled && !this->service.on && !eev);

  const bool gas = !this->gas_bad_ && this->gas_clean_(i.gas_lfl < 3, this->now_, 60 * SEC);
  const bool fan = this->fan_ok_ever_ && this->since_(this->fan_ok_) < 8 * DAY;
  this->permit_ = i.chain_ok && sensors && drive && eev && fan && !this->service.on && !(this->alarms_ & LATCHED) &&
                  // A trace of gas prevents a start, but does not stop a running compressor.
                  (gas || (this->state_ != State::OFF && !this->gas_bad_));

  if (this->state_ == State::OFF || this->permit_)
    return;
  if (!sensors)
    this->soft_trip_("sensor lost");
  else if (!drive)
    this->soft_trip_("drive fault");
  else if (!eev)
    this->soft_trip_("valve controller");
  else
    this->kill_();
}

// --- What should the heat pump make now? ---
void Core::demand_() {
  const Inputs &i = this->in;
  const Settings &s = this->set;

  // Heating curve: straight lines between the four points, by the 3 h outdoor average.
  float supply = NONE;
  if (ok(this->out24_)) {
    this->season_ = s.heating_on && this->out24_ < s.summer_limit + (this->season_ ? 0.5f : -0.5f);
    const float x = clamp((10 - this->out3_) / 10, -1, 3);  // 0 at +10, 3 at -20
    const int k = std::min(2, std::max(0, static_cast<int>(std::floor(x))));
    supply = s.curve[k] + (s.curve[k + 1] - s.curve[k]) * (x - k) + s.curve_shift;
    supply = clamp(supply, 20, 55);
  }

  if (this->pool_active_)
    this->shunt_target_ = std::min(38.0f, i.pool_water + 6);
  else
    this->shunt_target_ = this->season_ ? supply : NONE;
  this->mid_target_ = ok(this->shunt_target_) ? this->shunt_target_ + 2 : NONE;

  // Degree-minutes on the tank middle: how long and how much it has been too cold.
  if (!this->season_ || !ok(this->mid_target_) || !ok(i.tank_mid) || this->pool_active_) {
    this->dm_ = 0;
    this->heat_want_ = false;
  } else {
    this->dm_ = clamp(this->dm_ + (i.tank_mid - this->mid_target_) * this->dt_ / 60, -700, 0);
    if (this->dm_ <= -60 || i.tank_mid < this->mid_target_ - 5)
      this->heat_want_ = true;
    if (i.tank_mid >= this->mid_target_ + 3)
      this->heat_want_ = false;
  }

  if (!s.dhw_on || !ok(i.tank_top)) {
    this->dhw_want_ = false;
  } else {
    // The stop may be set higher by hand, but the compressor cannot make more than about 57 C.
    const float stop = clamp(s.dhw_stop, 45, 58), start = std::min(s.dhw_start, stop - 3);
    if (i.tank_top < start && this->now_ >= this->dhw_hold_)
      this->dhw_want_ = true;
    if (i.tank_top >= stop)
      this->dhw_want_ = false;
  }

  if (this->pool_active_ && this->pool_t_ + 15 * SEC < this->now_ && ok(i.tank_mid)) {
    if (i.tank_mid < this->mid_target_ - 1)
      this->pool_heat_ = true;
    if (i.tank_mid >= this->mid_target_ + 3)
      this->pool_heat_ = false;
  } else {
    this->pool_heat_ = false;
  }

  if (this->test_rps_ > 0 && this->now_ > this->test_until_)
    this->test_rps_ = 0;

  Mode want = Mode::NONE;
  if (this->dhw_want_)
    want = Mode::DHW;
  else if (this->heat_want_)
    want = Mode::HEAT;
  else if (this->pool_heat_)
    want = Mode::POOL;
  if (this->test_rps_ > 0 && want == Mode::NONE)
    want = Mode::TEST;
  // Never charge a hot tank: use up the sun's heat first.
  const bool running = this->state_ != State::OFF;
  if (this->bottom_() > (running ? 50 : 45))
    want = Mode::NONE;
  if (!running && want == Mode::DHW && i.tank_top > 52)
    want = Mode::NONE;
  this->want_ = want;
}

// --- Slow down before a limit is reached, stop if that is not enough. ---
void Core::protect_() {
  const Inputs &i = this->in;
  if (this->state_ == State::OFF || this->state_ == State::STOPPING || this->state_ == State::PREPARE) {
    this->limit_ = this->cfg.max_rps;
    this->slow_end_.clear();
    this->sh_low_.clear();
    this->no_turn_.clear();
    this->no_lift_.clear();
    this->brine_cold_.clear();
    this->p_low_.clear();
    return;
  }
  const bool hot = i.p_dis > 25 || i.t_dis > 110;
  const bool cold = i.p_suc < 1.9f || i.brine_out < -9.5f;
  const bool calm = i.p_dis < 24 && i.t_dis < 107 && !(i.p_suc < 2.0f) && !(i.brine_out < -9);
  if (hot || cold)
    this->limit_ = std::max(this->cfg.min_rps, std::min(this->limit_, this->cmd_) - 0.5f * this->dt_);
  else if (calm)
    this->limit_ = std::min(this->cfg.max_rps, this->limit_ + 0.1f * this->dt_);

  if (i.p_dis > 26 || i.t_dis > 116)
    return this->soft_trip_(i.p_dis > 26 ? "high pressure" : "hot discharge gas");
  if (this->slow_end_(hot && this->cmd_ <= this->cfg.min_rps + 0.5f, this->now_, 60 * SEC)) {
    if (this->mode_ == Mode::DHW) {  // as hot as it gets today: stop charging instead of tripping
      this->dhw_want_ = false;
      this->dhw_hold_ = this->now_ + HOUR;
      this->state_ = State::STOPPING;
      this->state_t_ = this->now_;
      return;
    }
    return this->soft_trip_("high pressure or hot gas at lowest speed");
  }
  if (this->p_low_(i.p_suc < 1.7f, this->now_, 5 * SEC)) {
    // With brine this much warmer than the evaporator the ground is not the reason. Stopping here keeps the low
    // pressure switch from tripping, so its job as a leak sign (fan on, locked) must be done here too.
    if (this->state_ != State::START && i.brine_out > tsat(i.p_suc) + 8) {
      this->raise_(A_LOW_PRESSURE);
      return this->kill_();
    }
    return this->soft_trip_("low suction pressure");
  }
  if (this->brine_cold_(i.brine_out < -10, this->now_, 30 * SEC)) {
    this->raise_(A_BRINE_COLD);
    this->kill_();
    return;
  }
  // Liquid on its way to the compressor.
  if (this->sh_low_(this->state_ != State::START && i.superheat < 2, this->now_, 30 * SEC))
    return this->soft_trip_("superheat too low");
  if (this->no_turn_(!(i.rps > 5), this->now_, 60 * SEC))
    return this->soft_trip_("compressor does not turn");
  if (this->no_lift_(i.p_dis - i.p_suc < 1, this->now_, 90 * SEC))
    return this->soft_trip_("no pressure difference");
}

float Core::speed_target_() {
  const Inputs &i = this->in;
  const Config &c = this->cfg;
  if (this->test_rps_ > 0)
    return this->test_rps_;
  switch (this->mode_) {
    case Mode::DHW: {
      // Full speed until the water leaving the condenser is 58 C, then slower, to the end speed at 62 C. The limit is
      // the condensing temperature, so this follows the water and not the tank top: with cool water from the tank
      // bottom, a slow compressor would deliver water that is too cold to heat the top at all.
      const float x = clamp((i.hp_flow - 58) / 4, 0, 1);
      return c.dhw_rps + (c.dhw_end_rps - c.dhw_rps) * x;
    }
    case Mode::HEAT:  // too cold now, plus too cold for how long
      return ok(this->mid_target_) && ok(i.tank_mid) ? c.min_rps + 4 * (this->mid_target_ - i.tank_mid) - this->dm_ / 10
                                                     : c.min_rps;
    case Mode::POOL:
      return clamp(30 + 5 * (this->mid_target_ - i.tank_mid), 30, c.pool_rps);
    default:
      return c.min_rps;
  }
}

// --- The compressor, step by step. ---
void Core::compressor_() {
  const Inputs &i = this->in;
  const Config &c = this->cfg;
  auto go = [this](State s) {
    this->state_ = s;
    this->state_t_ = this->now_;
  };
  const uint64_t t = this->since_(this->state_t_);

  if ((this->alarms_ & A_BRINE_COLD) && i.brine_out >= -7 && this->since_(this->stopped_) > 10 * MIN)
    this->show_(A_BRINE_COLD, false);

  // Hot water that never gets ready must not leave the house cold.
  if (this->mode_ == Mode::DHW && this->state_ != State::OFF && this->since_(this->mode_t_) > 2 * HOUR) {
    this->dhw_want_ = false;
    this->dhw_hold_ = this->now_ + HOUR;
    this->mode_t_ = this->now_;
  }

  switch (this->state_) {
    case State::OFF:
      this->cmd_ = 0;
      if (this->want_ != Mode::NONE && this->permit_ && !(this->alarms_ & A_BRINE_COLD) &&
          this->since_(this->stopped_) >= 10 * MIN) {
        this->mode_ = this->want_;
        this->mode_t_ = this->now_;
        go(State::PREPARE);
      }
      break;

    case State::PREPARE:  // valve in place and both pumps running for a minute before the compressor
      this->valve_target_ = this->mode_ == Mode::DHW;
      if (this->want_ == Mode::NONE) {
        go(State::OFF);
        this->mode_ = Mode::NONE;
      } else if (t >= 60 * SEC) {
        this->gentle_ = this->since_(this->stopped_) > 4 * HOUR || i.t_dis < 10;
        this->started_ = this->now_;
        this->quiet_until_ = this->now_ + 30 * SEC;
        this->low_minutes_ = 0;
        this->cmd_ = this->gentle_ ? c.min_rps : c.start_rps;
        go(State::START);
      }
      break;

    case State::START:  // two minutes at a fixed low speed
      this->cmd_ = this->gentle_ ? c.min_rps : c.start_rps;
      if (t >= 2 * MIN) {
        if (!this->gentle_ || i.superheat > 0)
          go(State::RUN);
        else if (t > 5 * MIN)
          this->soft_trip_("no superheat after a cold start");
      }
      break;

    case State::RUN: {
      // Finished?
      const bool young = this->since_(this->started_) < 15 * MIN;
      const bool too_warm = this->bottom_() > 50 || i.tank_top > 60 || i.hp_flow > 62;
      if (this->want_ == Mode::NONE && (!young || too_warm)) {
        go(State::STOPPING);
        break;
      }
      if (this->want_ != Mode::NONE && this->want_ != this->mode_) {
        const bool valve = (this->want_ == Mode::DHW) != this->valve_target_;
        this->mode_ = this->want_;
        this->mode_t_ = this->now_;
        if (valve) {
          go(State::VALVE_SLOW);
          break;
        }
      }
      float target = this->want_ == Mode::NONE ? c.min_rps : this->speed_target_();
      target = clamp(target, c.min_rps, c.max_rps);
      // Oil return: after 2 h below 35 rps, 3 minutes at 55.
      if (this->now_ < this->boost_until_)
        target = std::max(target, 55.0f);
      else if (this->cmd_ < 35)
        this->low_minutes_ += this->dt_ / 60;
      if (this->cmd_ >= 54 && this->now_ >= this->boost_until_)
        this->low_minutes_ = 0;
      if (this->low_minutes_ >= 120) {
        this->low_minutes_ = 0;
        this->boost_until_ = this->now_ + 3 * MIN;
      }
      // The 16 A feeder cannot carry the heater and a fast compressor together.
      if (this->out.heater[0] || this->out.heater[1] || this->out.heater[2] || this->additive_ > 0)
        target = std::min(target, 59.0f);
      target = std::min(target, this->limit_);
      const float step = this->dt_;
      this->cmd_ += clamp(target - this->cmd_, -2 * step, 1 * step);

      // Did the hot water valve really move? If not, the hot water arrives in the tank middle, which then becomes as
      // warm as the top. (That the top does not get warmer proves nothing: somebody may be taking a shower.)
      if (this->mode_ == Mode::DHW && !c.valve_feedback) {
        if (!ok(this->mid_ref_))
          this->mid_ref_ = i.tank_mid;
        if (this->wrong_way_(i.hp_flow > i.tank_top + 2 && i.tank_mid > i.tank_top - 1 && i.tank_mid > this->mid_ref_ + 3, this->now_,
                             5 * MIN)) {
          this->raise_(A_DHW_VALVE);
          this->kill_();
        }
      } else {
        this->mid_ref_ = NONE;
        this->wrong_way_.clear();
      }
      break;
    }

    case State::VALVE_SLOW:  // never move the valve against a compressor at speed
      this->cmd_ = std::max(c.min_rps, this->cmd_ - 2 * this->dt_);
      if (this->cmd_ <= 30 && i.rps <= 31) {
        this->valve_target_ = this->mode_ == Mode::DHW;
        this->quiet_until_ = this->now_ + 2 * MIN;
        go(State::VALVE_WAIT);
      } else if (t > 3 * MIN) {
        this->soft_trip_("drive does not slow down");
      }
      break;

    case State::VALVE_WAIT:
      this->cmd_ = c.min_rps;
      if (t >= 15 * SEC && (!c.valve_feedback || i.dhw_at_top == this->valve_target_)) {
        go(State::RUN);
      } else if (t >= 20 * SEC) {
        this->raise_(A_DHW_VALVE);
        this->kill_();
      }
      break;

    case State::STOPPING:
      this->quiet_until_ = this->now_ + 30 * SEC;
      if (i.rps < 1 || t >= 30 * SEC) {
        this->kill_();
      }
      break;
  }

  this->out.dhw_valve = this->state_ != State::OFF && this->valve_target_;
  this->out.run_permit = this->state_ == State::START || this->state_ == State::RUN || this->state_ == State::VALVE_SLOW ||
                         this->state_ == State::VALVE_WAIT || this->state_ == State::STOPPING;
  this->out.drive_run = this->out.run_permit && this->state_ != State::STOPPING;
  this->out.drive_rps = this->out.drive_run ? this->cmd_ : 0;
}

// --- Pool: may its valve be open? ---
bool Core::pool_condition_() {
  const Inputs &i = this->in;
  const bool sun = this->request_active(3) || this->request_active(4);
  // The energy controller tries loads for a minute at a time, so its request must hold for 10 minutes.
  const bool sun_held = this->pool_req_(sun, this->now_, 10 * MIN);
  const bool asked = this->set.pool_on && (i.ha_pool_boost || sun_held);
  if (!asked || this->season_ || !ok(i.pool_water) || !ok(i.shunt_supply) || !ok(i.pool_return) || this->now_ < this->pool_hold_)
    return false;
  float goal = clamp(ok(i.pool_target) ? i.pool_target : 27, 10, 32);
  if (this->request_active(4) && sun_held)
    goal = 32;
  if (i.pool_water >= goal + (this->pool_active_ ? 0 : -0.3f))
    return false;
  // A tank already hot from the sun can always give to the pool; otherwise the brine must be warm enough.
  const bool stored = i.tank_mid > i.pool_water + 10;
  return stored || i.brine_in >= (this->cooling_ ? 5 : 2);
}

// --- Radiator shunt, radiator pump and pool valve. ---
void Core::radiator_side_() {
  const Inputs &i = this->in;
  Outputs &o = this->out;

  const bool wanted = this->pool_condition_();
  o.pool_pump_request = wanted;
  const bool flow = this->flow_ok_(i.pool_flow, this->now_, 30 * SEC);
  if (this->pool_active_) {
    const uint64_t t = this->since_(this->pool_t_);
    const bool stuck = this->cfg.valve_feedback ? (t > 20 * SEC && !i.pool_at_pool) : false;
    if (this->pool_no_heat_(t > 5 * MIN && i.shunt_supply > i.pool_water + 4 && i.pool_return < i.pool_water, this->now_, 5 * MIN))
      this->raise_(A_POOL_VALVE);
    if (i.pool_return > 40 || stuck) {
      this->raise_(A_POOL_VALVE);
      this->pool_hold_ = this->now_ + HOUR;
      this->pool_active_ = false;
    }
    if (!wanted || !i.pool_flow)
      this->pool_active_ = false;
  } else if (wanted && flow && i.shunt_supply <= 40) {  // never send radiator-hot water to the pool
    this->pool_active_ = true;
    this->pool_t_ = this->now_;
    this->pool_no_heat_.clear();
    this->show_(A_POOL_VALVE, false);
  }
  o.pool_valve = this->pool_active_;

  const bool heat = this->pool_active_ || this->season_;
  o.radiator_pump = heat;

  // Shunt: short pushes every 10 s, longer the further away it is. The motor needs 30 s from end to end.
  if (i.shunt_supply > 60)
    this->raise_(A_SHUNT_HOT);
  else if (i.shunt_supply < 55)
    this->show_(A_SHUNT_HOT, false);
  int dir = this->now_ < this->shunt_until_ ? this->shunt_dir_ : 0;
  if (this->alarms_ & A_SHUNT_HOT) {
    dir = -1;
  } else if (!heat) {
    dir = this->since_(this->shunt_t_) < 40 * SEC ? -1 : 0;  // close once, then rest
  } else if (!ok(i.shunt_supply)) {
    // Blind: hold still if the tank is cool enough to be harmless, else close.
    const float hottest = std::max(ok(i.tank_top) ? i.tank_top : 99, ok(i.tank_mid) ? i.tank_mid : 99);
    dir = hottest > 58 ? -1 : 0;
  } else if (this->since_(this->shunt_t_) >= 10 * SEC) {
    this->shunt_t_ = this->now_;
    const float err = clamp(this->shunt_target_, 15, this->pool_active_ ? 38 : 55) - i.shunt_supply;
    if (std::fabs(err) > 0.5f) {
      this->shunt_dir_ = err > 0 ? 1 : -1;
      this->shunt_until_ = this->now_ + static_cast<uint64_t>(clamp(std::fabs(err) * 0.25f, 0.4f, 4) * 1000);
      dir = this->shunt_dir_;
    } else {
      dir = 0;
    }
  }
  if (heat && !ok(i.shunt_supply))
    this->shunt_t_ = this->now_;
  o.shunt_open = dir > 0;
  o.shunt_close = dir < 0;
}

// --- Outdoor coil and cooling. ---
void Core::brine_side_() {
  const Inputs &i = this->in;
  Outputs &o = this->out;

  // Cooling (frikyla): brine pump and loop pump only, never the compressor.
  bool cool = this->cooling_;
  if (!this->cfg.frikyla || !this->set.cooling_on || !i.ha_cooling || !ok(i.room) || this->season_ || !(this->out24_ > 15) ||
      this->now_ < this->cool_hold_)
    cool = false;
  else if (i.room > this->set.cool_start)
    cool = true;
  else if (i.room < this->set.cool_stop)
    cool = false;
  if (cool && !this->cooling_) {
    this->cool_t_ = this->now_;
    this->cool_cold_ = false;
    this->show_(A_COOLING, false);
  }
  if (cool && this->cool_warm_(i.brine_in > 16, this->now_, 30 * MIN)) {
    this->raise_(A_COOLING);
    this->cool_hold_ = this->now_ + 12 * HOUR;
    cool = false;
  }
  if (cool && this->since_(this->cool_t_) > 15 * MIN && i.cool_supply > i.brine_in + 6)
    this->raise_(A_COOLING);
  if (!cool)
    this->cool_warm_.clear();
  this->cooling_ = cool;
  if (i.cool_supply < 5 || !ok(i.cool_supply))
    this->cool_cold_ = true;
  else if (i.cool_supply > 7)
    this->cool_cold_ = false;
  o.cooling_pump = cool && !this->cool_cold_;

  // Outdoor coil: on the brine going back to the ground, used when the air is clearly warmer.
  const float cold_leg = ok(i.brine_out) ? i.brine_out : i.brine_in;
  bool coil = this->coil_;
  if (!ok(i.outdoor) || !ok(cold_leg) || i.brine_in > 18 || cool)
    coil = false;
  else if (o.brine_pump <= 0)
    ;  // at rest the sensors only show the room temperature
  else if (i.outdoor >= cold_leg + 3 && !(i.brine_in > 17))
    coil = true;
  else if (i.outdoor < cold_leg + 1.5f)
    coil = false;
  if (this->cfg.frikyla && i.month >= 6 && i.month <= 8 && i.brine_in > 8)
    coil = false;  // keep the cold in the borehole
  this->coil_ = coil;
  o.coil = coil;
}

// --- Pump speeds follow the compressor, trimmed to 3 K brine and 5 K water. ---
void Core::pumps_() {
  const Inputs &i = this->in;
  Outputs &o = this->out;
  const bool on = this->state_ != State::OFF;
  const bool after = this->state_ == State::OFF && this->started_ > 0 && this->since_(this->stopped_) < 60 * SEC;
  if (!on) {
    this->brine_trim_ = this->water_trim_ = 0;
    this->dhw_pump_ = 0.2f;
    o.brine_pump = after ? 0.4f : (this->cooling_ ? 0.63f : 0);
    o.heating_pump = after ? 0.3f : 0;
  } else {
    const float base = std::max(this->cmd_, this->cfg.start_rps) / this->cfg.full_flow_rps;
    if (this->state_ == State::RUN) {
      if (ok(i.brine_in) && ok(i.brine_out))
        this->brine_trim_ = clamp(this->brine_trim_ + (i.brine_in - i.brine_out - 3) * 0.0005f * this->dt_, -0.15f, 0.4f);
      if (ok(i.hp_flow) && ok(i.hp_return))
        this->water_trim_ = clamp(this->water_trim_ + (i.hp_flow - i.hp_return - 5) * 0.0005f * this->dt_, -0.15f, 0.4f);
    }
    o.brine_pump = clamp(base + this->brine_trim_, 0.35f, 1);
    if (this->cooling_)
      o.brine_pump = std::max(o.brine_pump, 0.63f);
    if (this->mode_ == Mode::DHW && this->valve_target_) {
      // Slow flow, so that the water arrives a few degrees warmer than the tank top.
      const float goal = clamp(i.tank_top + 5, 50, 60);
      if (this->at_speed_() && ok(i.hp_flow))
        this->dhw_pump_ = clamp(this->dhw_pump_ + (i.hp_flow - goal) * 0.001f * this->dt_, 0.2f, 1);
      o.heating_pump = this->dhw_pump_;
    } else {
      this->dhw_pump_ = 0.2f;
      o.heating_pump = clamp(base + this->water_trim_, 0.3f, 1);
    }
  }
  o.coil_fan = this->coil_ && o.brine_pump > 0;
  if (i.heatsink > 55 || (o.drive_run && !ok(i.heatsink)))
    o.heatsink_fan = true;
  else if (i.heatsink < 45 || !ok(i.heatsink))
    o.heatsink_fan = false;
}

// --- Immersion heater: spare sun, backup, and help in the coldest weather. ---
void Core::heaters_() {
  const Inputs &i = this->in;
  Outputs &o = this->out;
  const bool blind = !ok(i.tank_top);
  const bool overheat = this->cfg.immersion_contact && i.immersion_overheat;
  this->show_(A_IMMERSION, (blind && this->since_(this->boot_) > MIN) || overheat);

  // Backup: the compressor has not been able to run for 30 minutes.
  const bool gone = this->no_comp_((!this->permit_ || (this->alarms_ & A_BRINE_COLD)) && !this->service.on, this->now_, 30 * MIN);
  if (!gone || !this->set.dhw_on || i.tank_top >= 50)
    this->backup_top_ = false;
  else if (i.tank_top < 45)
    this->backup_top_ = true;
  if (!gone || !this->season_ || !ok(i.tank_mid) || !ok(this->mid_target_) || i.tank_mid >= this->mid_target_ + 2)
    this->backup_mid_ = false;
  else if (i.tank_mid < this->mid_target_ - 2)
    this->backup_mid_ = true;

  // Coldest weather: compressor flat out for an hour and still 2 K short.
  const bool heating = this->mode_ == Mode::HEAT && this->state_ == State::RUN && this->set.additive_on;
  const float gap = heating ? this->mid_target_ - i.tank_mid : 0;
  const float top_speed = this->additive_ > 0 ? 59 : this->cfg.max_rps;
  if (!heating && this->mode_ != Mode::DHW)
    this->additive_ = 0;
  if (this->additive_up_(heating && this->cmd_ >= std::min(top_speed, this->limit_) - 1 && gap > 2 && this->dm_ < -600, this->now_,
                         (this->additive_ > 0 ? 30 : 60) * MIN)) {
    this->additive_ = std::min(3, this->additive_ + 1);
    this->additive_up_.clear();
  }
  if (this->additive_down_(heating && this->additive_ > 0 && gap < 0.5f, this->now_, 10 * MIN)) {
    this->additive_--;
    this->additive_down_.clear();
  }

  if (this->hygiene_ && i.tank_top >= 65)
    this->hygiene_ = false;

  // Spare sun: up to the solar stop, whatever the tank temperature.
  const float stop = clamp(this->set.solar_stop, 50, 80);
  if (i.tank_top >= stop)
    this->solar_full_ = true;
  else if (i.tank_top < stop - 3)
    this->solar_full_ = false;

  const int own = this->hygiene_ ? 3 : std::max(this->backup_mid_ ? 3 : (this->backup_top_ ? 2 : 0), this->additive_);
  const bool speed_ok = this->cmd_ < 60 && !(i.rps >= 60);
  for (int k = 0; k < 3; k++) {
    const bool sun = this->request_active(k) && !this->solar_full_;
    // 80 C is the absolute stop, below the heater's own thermostat.
    o.heater[k] = (sun || k < own) && !blind && !overheat && i.tank_top < 80 && speed_ok;
  }
}

// --- Service mode: compressor blocked, fan on, expansion valve open. ---
void Core::service_outputs_() {
  Outputs &o = this->out;
  this->kill_();
  o.drive_rps = 0;
  o.fan_off = false;
  o.eev_open = 100;
  o.dhw_valve = this->service.dhw_valve;
  o.pool_valve = this->service.pool_valve;
  o.coil = this->service.coil;
  o.coil_fan = o.cooling_pump = false;
  o.radiator_pump = o.pool_pump_request = false;
  // The 60 C rule on the shunt stays, so that it can be tested.
  const int dir = this->alarms_ & A_SHUNT_HOT ? -1 : this->service.shunt;
  o.shunt_open = dir > 0;
  o.shunt_close = dir < 0;
  o.brine_pump = o.heating_pump = this->service.pumps ? 0.6f : 0;
}

}  // namespace hp
