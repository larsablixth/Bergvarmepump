// Tests of the heat pump's rules on the simulated heat pump. Run with: make -C firmware/tests
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <memory>
#include <vector>
#include "sim.h"
using namespace hp;

static int failed = 0;
#define CHECK(x) \
  do { \
    if (!(x)) { \
      printf("    FAILED line %d: %s\n", __LINE__, #x); \
      failed++; \
    } \
  } while (0)

using P = std::unique_ptr<Sim>;
static P fresh(float outdoor = 0) {
  P s(new Sim());
  s->outdoor = outdoor;
  s->top = 53;
  return s;
}
// A heat pump that has been heating the house for a while.
static P running() {
  P s = fresh();
  s->run(60);
  CHECK(s->on());
  CHECK(s->core.alarms() == 0);
  return s;
}
static bool has(const P &s, uint32_t a) { return s->core.alarms() & a; }

// ---------------- Propane and fan ----------------
static void start_waits_for_sensor_and_fan_test() {
  P s = fresh();
  bool blew = false, still = false;
  s->run(30, [&] {
    if (s->on()) CHECK(s->ms > 60000 && still && blew);
    if (s->ms > 100000 && s->blower()) blew = true;
    if (!s->blower()) still = true;
  });
  CHECK(s->on());
  P b = fresh();
  b->run(0.4);
  CHECK(b->blower());  // the fan runs while the program wakes up
  P n = fresh();
  n->gas_alive = false;
  n->run(60, [&] { CHECK(!n->on()); });
  CHECK(has(n, A_GAS_FAULT) && n->blower());
}
static void leak_stops_and_locks() {
  P s = running();
  s->gas_leak = true;
  s->run(1);
  CHECK(has(s, A_GAS_TRACE) && s->blower());
  s->run(20);  // the fan holds it below 3 %, but it does not go away
  CHECK(!s->on() && s->blower() && (s->core.persistent() != 0));
  // The same leak with a sensor that sees nothing: the suction pressure tells.
  P v = running();
  v->gas_silent_fault = v->gas_leak = true;
  v->run(20);
  CHECK(!v->on() && v->blower() && has(v, A_LOW_PRESSURE));
  P t = running();
  t->lfl = 12;
  t->step(); t->step();
  CHECK(!t->on() && has(t, A_LEAK) && t->blower());
  t->run(120, [&] { CHECK(!t->on() && t->blower()); });  // gas long gone, still locked
  CHECK(t->lfl < 0.1f);
  // Power off and on does not clear it.
  const uint32_t kept = t->core.persistent();
  P u = fresh();
  u->core.restore(kept, false);
  u->run(60, [&] { CHECK(!u->on()); });
  CHECK(has(u, A_LEAK));
  u->core.reset_alarms();
  u->run(40);
  CHECK(u->on() && !has(u, A_LEAK));
}
static void reset_does_not_hide_a_leak() {
  P s = running();
  s->air_blocked = true;
  s->lfl = 30;
  s->run(1);
  s->core.reset_alarms();
  s->run(5, [&] { CHECK(!s->on()); });
  CHECK(has(s, A_LEAK));
}
static void silent_sensor_counts_as_leak() {
  P s = running();
  s->gas_alive = false;
  s->run(5.0 / 60);
  s->step(); s->step();
  CHECK(!s->on() && s->blower() && has(s, A_GAS_FAULT));
  s->gas_alive = true;
  s->run(0.9);
  CHECK(!s->on() && s->blower());
  s->run(30);
  CHECK(s->on() && !has(s, A_GAS_FAULT) && !s->blower());
  for (int k = 0; k < 2; k++) {
    s->gas_alive = false; s->run(1);
    s->gas_alive = true; s->run(30);
  }
  CHECK(has(s, A_GAS_FAULT_REPEAT) && !s->on() && s->blower());
}
static void every_fault_bit() {
  for (int bit = 0; bit < 8; bit++) {
    P s = running();
    s->core.in.gas_faults = 1 << bit;
    s->step(); s->step();
    const bool bad = bit == 0 || bit == 1 || bit == 3 || bit == 4 || bit == 5;
    CHECK(s->on() == !bad);
    CHECK(s->blower() == bad);
    if (bit == 6) CHECK(has(s, A_GAS_OLD));
  }
}
static void trace_of_gas() {
  P s = running();
  s->air_blocked = false;
  s->run(1, [&] { s->lfl = 5; });
  CHECK(s->on() && s->blower() && has(s, A_GAS_TRACE) && !has(s, A_LEAK));
  P t = fresh();
  t->run(40, [&] { t->lfl = 5; CHECK(!t->on()); });
}
static void fast_pressure_drop() {
  P s = running();
  s->gas_silent_fault = true;  // the sensor sees nothing, the circuit must tell
  const float p = s->p_dis;
  bool stopped = false;
  for (int k = 0; k < 20 && !stopped; k++) {
    s->p_dis = p - 0.4f * (k + 1);  // 0.8 bar/s
    s->step();
    stopped = !s->on();
  }
  CHECK(stopped && has(s, A_FAST_DROP) && s->blower());
}
static void empty_circuit_at_standstill() {
  P s = fresh(20);  // no heat wanted
  s->run(120);
  CHECK(!s->on() && s->core.alarms() == 0);
  s->gas_silent_fault = true;
  s->charge = 0.4f;
  s->run(60);
  CHECK(has(s, A_LOW_PRESSURE) && s->blower());
}
static void blocked_fan_locks() {
  P s = fresh();
  s->air_blocked = true;
  s->run(30, [&] { CHECK(!s->on()); });
  CHECK(has(s, A_NO_AIRFLOW | A_FAN_TEST));
  CHECK(!s->blower());  // no use, so it stops
  s->air_blocked = false;
  s->core.reset_alarms();
  s->run(30);
  CHECK(s->on());
  // ...but with a leak it keeps trying.
  s->air_blocked = true;
  s->lfl = 20;
  s->run(10, [&] { CHECK(!s->on()); });
  CHECK(s->blower() && has(s, A_NO_AIRFLOW));
}
static void stuck_airflow_switch() {
  P s = fresh();
  s->air_stuck = true;
  s->run(30, [&] { CHECK(!s->on()); });
  CHECK(has(s, A_FAN_TEST));
}
static void weekly_fan_test() {
  P s = fresh();
  s->run(10);
  int blows = 0;
  bool was = s->blower();
  double on_min = 0;
  s->run(60 * 24 * 15, [&] {
    if (s->blower() && !was) blows++;
    was = s->blower();
    on_min += was ? 1 / 120.0 : 0;
  });
  CHECK(blows == 2);
  CHECK(on_min > 1.8 && on_min < 2.5);
  s->air_blocked = true;
  s->run(60 * 24 * 7.2);
  CHECK(has(s, A_FAN_TEST) && !s->on());
}

// ---------------- Compressor protection ----------------
static void safety_chain() {
  P s = running();
  s->chain = false;
  s->step();
  CHECK(!s->on());
  s->run(1);
  s->chain = true;  // the low pressure switch closes by itself
  s->run(60, [&] { CHECK(!s->on()); });
  CHECK(has(s, A_CHAIN));
  s->core.reset_alarms();
  s->run(30);
  CHECK(s->on());
}
static void drive_faults() {
  P s = running();
  s->drive_trip = true;
  s->step(); s->step();
  CHECK(!s->on() && has(s, A_DRIVE));
  s->drive_trip = false;
  s->run(5);
  CHECK(!s->on());  // 10 minutes' rest first
  s->run(15);
  CHECK(s->on());
  for (int k = 0; k < 2; k++) {
    s->drive_alive = false; s->run(1);
    s->drive_alive = true; s->run(30);
  }
  CHECK(has(s, A_TRIPS) && !s->on());
  P d = fresh();
  d->compressor_dead = true;
  d->run(120);
  CHECK(has(d, A_TRIPS) && !d->on());
}
static void valve_controller_silent() {
  P s = running();
  s->eev_alive = false;
  s->step();
  CHECK(!s->on() && has(s, A_EEV));
}
static void liquid_to_the_compressor() {
  P s = running();
  s->sh_error = -5;
  s->run(3);
  CHECK(!s->on());
}
static void hot_gas_slows_then_stops() {
  P s = running();
  s->run(60);
  s->outdoor = -15;
  s->run(180);
  const float before = s->rps;
  s->tdis_extra = 118 - s->t_dis;
  float slowest = 99;
  s->run(6, [&] { if (s->on()) slowest = std::min(slowest, s->rps); });
  CHECK(slowest < before - 10 || !s->on());
  CHECK(s->t_dis < 118);
}
static void cold_brine_waits() {
  P s = fresh(-10);
  s->ground = -8.5f;
  float coldest = 9;
  s->run(300, [&] { coldest = std::min(coldest, s->brine_out); });
  CHECK(coldest > -10.8f);
  CHECK(!has(s, A_CHAIN));
  s->ground = 2;
  s->run(120);
  CHECK(!has(s, A_BRINE_COLD));
}
static void gentle_start_after_a_long_stop() {
  P s = fresh(20);
  s->run(60 * 5);
  s->outdoor = -5;
  s->mid = s->bot = 20;
  s->core.set.summer_limit = 30;
  bool seen = false;
  s->run(60, [&] {
    if (s->core.state() == State::START) { seen = true; CHECK(s->core.out.drive_rps <= 20.1f); }
  });
  CHECK(seen);
}
static void oil_return() {
  P s = fresh(6);
  double low = 0, worst = 0;
  bool boost = false;
  s->run(60 * 24, [&] {
    if (!s->on()) { low = 0; return; }
    if (s->rps < 35) low += 1 / 120.0;
    if (s->rps >= 54) { low = 0; boost = true; }
    worst = std::max(worst, low);
  });
  CHECK(boost && worst < 125);
}
static void missing_sensors() {
  P s = running();
  // Tank top gone: no hot water charge, no heater, but the house is still heated.
  s->run(120, [&] { s->core.in.tank_top = NAN; s->core.tick(s->ms); CHECK(!s->core.out.heater[0]); });
  CHECK(has(s, A_IMMERSION));
  P d = running();
  d->core.in.t_dis = NAN;
  d->core.tick(d->ms);
  CHECK(!d->on());
}

// ---------------- Heat ----------------
struct Weather { float t; };
static void a_year_in_two_weeks() {
  P s = fresh(-15);
  float coldest_top = 99, room_min = 99, room_max = 0;
  s->run(60 * 24 * 14, [&] {
    const double h = s->ms / 3.6e6;
    s->outdoor = -15 + 30 * h / (24 * 14) + 4 * std::sin(h / 24 * 6.283);
    const int m = (int) std::fmod(h * 60, 1440);
    s->hot_water_w = (m > 400 && m < 430) || (m > 1140 && m < 1185) ? 7000 : 0;
    CHECK(!(s->core.out.shunt_open && s->core.out.shunt_close));
    if (h > 12) coldest_top = std::min(coldest_top, s->top);
    if (h > 24) { room_min = std::min(room_min, s->room); room_max = std::max(room_max, s->room); }
  });
  printf("    room %.1f-%.1f C, tank top never below %.1f C, %d starts, %.0f kWh electricity, %.0f kWh heat, heater %.0f kWh,\n"
         "    shortest run %.0f min, shortest rest %.0f min\n",
         room_min, room_max, coldest_top, s->starts, s->kwh_el, s->kwh_heat, s->kwh_heater, s->shortest_run / 6e4,
         s->shortest_rest / 6e4);
  CHECK(s->core.alarms() == 0);
  CHECK(coldest_top > 38);
  CHECK(room_min > 19);
  CHECK(s->shortest_run >= 14.9 * 60000 && s->shortest_rest >= 10 * 60000);
  CHECK(s->fastest_valve_move <= 31);
  CHECK(!s->heater_and_fast);
  CHECK(s->starts < 14 * 12);
  CHECK(s->max_supply < 50);
}
static void hot_water() {
  P s = fresh(20);
  s->top = 48;
  float highest = 0;
  s->run(180, [&] { if (s->core.out.dhw_valve) highest = std::max(highest, s->top); });
  CHECK(highest >= 56.9f && highest < 58.5f);
  CHECK(!s->on() && s->core.alarms() == 0);
  s->run(60 * 6);
  CHECK(s->starts == 1);
}
static void stuck_hot_water_valve() {
  P s = fresh(20);
  s->top = 45;
  s->dhw_valve_stuck = true;
  s->run(120);
  CHECK(has(s, A_DHW_VALVE) && !s->on());
}
static void backup_heater() {
  P s = fresh(-5);
  s->gas_alive = false;
  s->run(60 * 24);
  CHECK(!s->on() && s->kwh_heater > 20 && s->room > 18);
  CHECK(s->top > 40);
}
static void coldest_weather() {
  P s = fresh(-25);
  s->house_w_per_k = 260;  // more than the compressor can make
  s->ground = -2;
  s->room = 19;
  s->run(60 * 48);
  CHECK(s->kwh_heater > 5);
  CHECK(!s->heater_and_fast);
  CHECK(s->core.alarms() == 0);
}

// ---------------- Sun and pool ----------------
static void spare_sun() {
  P s = fresh(18);
  s->run(20);
  s->energy_controller = true;
  s->req = 7;
  float top = 0;
  s->run(60 * 8, [&] {
    top = std::max(top, s->top);
    if (s->bot > 46) CHECK(!s->on());  // never charge a hot tank
  });
  CHECK(top > 74 && top < 76.5f);
  // The energy controller falls silent: off within 2 minutes.
  s->top = s->mid = s->bot = 55;
  s->run(1);
  CHECK(s->core.out.heater[0] && s->core.out.heater[1] && s->core.out.heater[2]);
  s->energy_controller = false;
  s->run(2.1);
  CHECK(!s->core.out.heater[0] && !s->core.out.heater[1] && !s->core.out.heater[2]);
  // Hot tank, cold weather: radiators still get the curve's temperature.
  s->top = s->mid = s->bot = 75;
  s->core.set.summer_limit = 30;
  s->outdoor = 0;
  s->max_supply = 0;
  s->run(120);
  CHECK(s->max_supply < 45);
}
static void pool() {
  P s = fresh(18);
  s->pool_exists = true;
  s->pool = 25;
  s->ground = 8;
  s->run(20);
  s->energy_controller = true;
  s->req = 1 << 3;
  s->run(9);
  CHECK(!s->core.out.pool_valve);  // one-minute trials must not start anything
  s->max_supply = 0;
  s->run(60 * 3);
  CHECK(s->core.out.pool_valve && s->max_supply < 39.5f);
  CHECK(s->core.alarms() == 0);
  s->pool_pump_works = false;
  s->run(2.0 / 60);
  CHECK(!s->core.out.pool_valve);
  s->pool_pump_works = true;
  s->run(60 * 60);
  CHECK(s->pool > 26.5f && s->pool < 27.2f && !s->core.out.pool_valve);  // target reached
  s->req = 1 << 3 | 1 << 4;
  s->run(60 * 90);
  CHECK(s->pool > 27.8f && s->pool < 32.2f);
  // Heating season: the house goes first.
  s->outdoor = 0;
  s->core.set.summer_limit = 40;
  s->run(1);
  CHECK(!s->core.out.pool_valve);
}
static void hot_radiator_supply() {
  P s = running();
  s->supply = 63;
  s->step(); s->step();
  CHECK(has(s, A_SHUNT_HOT) && s->core.out.shunt_close && !s->core.out.shunt_open);
}
static void cooling_is_not_a_leak() {
  P s = fresh(26);
  s->core.cfg.frikyla = true;
  s->core.set.cooling_on = true;
  s->run(60 * 12, [&] {
    s->core.in.ha_cooling = true;
    s->core.in.room = 27;
    s->core.in.cool_supply = s->brine_in + 2 < 5.5f ? 5.5f : s->brine_in + 2;
  });
  CHECK(s->core.out.brine_pump > 0.5f && s->core.out.cooling_pump && !s->on() && !s->core.out.coil);
  CHECK(s->core.alarms() == 0);
  s->run(60 * 6, [&] { s->core.in.ha_cooling = false; });
  CHECK(s->core.out.brine_pump == 0 && s->core.alarms() == 0);
}

// ---------------- Commissioning ----------------
static void service_mode() {
  P s = running();
  s->core.service.on = true;
  s->charge = 0;  // vacuum
  s->chain = false;
  s->run(60 * 6, [&] { CHECK(!s->on() && !s->core.out.drive_run && !s->core.out.fan_off && s->core.out.eev_open == 100); });
  CHECK(!(s->core.alarms() & LATCHED));
  s->core.service.dhw_valve = s->core.service.pumps = true;
  s->core.service.shunt = 1;
  s->step();
  CHECK(s->core.out.dhw_valve && s->core.out.brine_pump > 0 && s->core.out.shunt_open);
  s->charge = 1;
  s->chain = true;
  s->run(60);
  s->core.service.on = false;
  s->step();
  CHECK(s->core.out.eev_open == -1);
  s->run(60);
  CHECK(s->on() && s->core.alarms() == 0);
}
static void test_run() {
  P s = fresh(20);
  s->mid = 30;
  s->run(12);
  s->core.test_run(30);
  s->run(20);
  CHECK(s->on() && std::fabs(s->rps - 30) < 1);
  s->run(60 * 3);
  CHECK(!s->on() && s->core.test_rps() == 0);
}

// ---------------- Garbage in: the promises must hold for any readings ----------------
static float rnd(float lo, float hi) { return lo + (hi - lo) * (rand() / (float) RAND_MAX); }
static void random_readings() {
  srand(1);
  long ran = 0;
  for (int round = 0; round < 60; round++) {
    P s = fresh(rnd(-20, 28));
    s->pool_exists = rand() % 2;
    s->energy_controller = true;
    s->run(15);
    for (int n = 0; n < 6000; n++) {
      if (n % 100 == 0) {
        s->req = rand() % 32;
        s->core.in.ha_pool_boost = rand() % 2;
        s->outdoor = rnd(-25, 30);
        if (rand() % 8 == 0) s->core.reset_alarms();
      }
      if (rand() % 1500 == 0) s->chain = !s->chain; else if (rand() % 100 == 0) s->chain = true;
      if (rand() % 1500 == 0) s->gas_alive = false; else if (rand() % 100 == 0) s->gas_alive = true;
      if (rand() % 3000 == 0) s->lfl = rnd(0, 20);
      s->step();
      auto &i = s->core.in;
      if (rand() % 3 == 0) {  // break one reading for one tick
        float *all[] = {&i.p_dis, &i.t_dis, &i.p_suc, &i.superheat, &i.brine_in, &i.brine_out, &i.hp_flow, &i.hp_return, &i.tank_top,
                        &i.tank_mid, &i.tank_bot, &i.shunt_supply, &i.pool_water, &i.pool_return, &i.outdoor, &i.heatsink, &i.gas_lfl};
        if (rand() % 400 == 0) *all[rand() % 17] = rand() % 2 ? NAN : rnd(-60, 150);
        s->core.tick(s->ms);
      }
      const auto &o = s->core.out;
      ran += o.drive_run;
      const bool gas_bad = i.gas_age > 5000 || !(i.gas_lfl < 10) || i.gas_leak;
      if (gas_bad) CHECK(!o.run_permit && !o.fan_off);
      if (!i.chain_ok) CHECK(!o.run_permit);
      if (s->core.alarms() & LATCHED) CHECK(!o.run_permit);
      if (o.drive_run) CHECK(o.run_permit && o.drive_rps >= 19.9f && o.drive_rps <= 90.1f);
      CHECK(!(o.shunt_open && o.shunt_close));
      if (!(i.tank_top < 80)) CHECK(!o.heater[0] && !o.heater[1] && !o.heater[2]);
      if (o.heater[0] || o.heater[1] || o.heater[2]) CHECK(o.drive_rps < 60);
      if (!i.pool_flow) CHECK(!o.pool_valve);
      CHECK(o.brine_pump >= 0 && o.brine_pump <= 1 && o.heating_pump >= 0 && o.heating_pump <= 1);
      if (o.drive_run) CHECK(o.brine_pump > 0.3f && o.heating_pump >= 0.2f);
      if (failed > 20) return;
    }
  }
  CHECK(ran > 20000);
}

int main() {
  struct { const char *name; void (*f)(); } tests[] = {
#define T(x) {#x, x}
      T(start_waits_for_sensor_and_fan_test), T(leak_stops_and_locks), T(reset_does_not_hide_a_leak),
      T(silent_sensor_counts_as_leak), T(every_fault_bit), T(trace_of_gas), T(fast_pressure_drop),
      T(empty_circuit_at_standstill), T(blocked_fan_locks), T(stuck_airflow_switch), T(weekly_fan_test), T(safety_chain),
      T(drive_faults), T(valve_controller_silent), T(liquid_to_the_compressor), T(hot_gas_slows_then_stops),
      T(cold_brine_waits), T(gentle_start_after_a_long_stop), T(oil_return), T(missing_sensors), T(a_year_in_two_weeks),
      T(hot_water), T(stuck_hot_water_valve), T(backup_heater), T(coldest_weather), T(spare_sun), T(pool),
      T(hot_radiator_supply), T(cooling_is_not_a_leak), T(service_mode), T(test_run), T(random_readings),
  };
  int bad = 0, n = 0;
  for (auto &t : tests) {
    const int before = failed;
    t.f();
    n++;
    if (failed > before) bad++;
    printf("%s %s\n", failed > before ? "FAIL" : "ok  ", t.name);
  }
  printf("%d of %d tests passed\n", n - bad, n);
  return bad != 0;
}
