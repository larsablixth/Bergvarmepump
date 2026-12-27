// A simple simulated heat pump, tank, house and pool. It is not a design calculation: it only has to behave
// roughly like the real thing, so that the rules in hp_core meet pressures and temperatures that react to them.
#pragma once
#include <algorithm>
#include <cmath>
#include <functional>
#include "../components/heatpump/hp_core.h"

struct Sim {
  hp::Core core;
  uint64_t ms = 0;
  // World
  float outdoor = 0, ground = 2, room = 21;
  float top = 52, mid = 34, bot = 28;   // sensors; a test may write here, which sets that third of the tank
  float T[9] = {52, 52, 52, 34, 34, 34, 28, 28, 28};  // 600 l in nine layers, top first
  float seen[3] = {52, 34, 28};
  float pool = 24;
  bool pool_exists = false, pool_pump_works = true;
  float hot_water_w = 0;                // heat drawn by the taps
  float house_w_per_k = 180;            // heat loss of the house
  // Plant
  float brine_in = 2, brine_out = 2, flow = 30, ret = 28, p_dis = 7, p_suc = 7, t_dis = 20, t_suc = 20, sh = 8;
  float rps = 0, shunt = 0, supply = 25, pool_ret = 24, heatsink = 25;
  float charge = 1;                     // share of the propane left
  // Things that can be broken
  bool gas_alive = true, gas_leak = false, chain = true, air_blocked = false, air_stuck = false, dhw_valve_stuck = false;
  bool drive_alive = true, drive_trip = false, compressor_dead = false, eev_alive = true, energy_controller = false;
  bool gas_silent_fault = false;
  float lfl = 0, sh_error = 0, tdis_extra = 0;
  int req = 0;                          // bit mask of energy controller requests
  // Statistics
  double kwh_el = 0, kwh_heat = 0, kwh_heater = 0;
  int starts = 0;
  bool was_on = false, was_valve = false;
  float fastest_valve_move = 0;         // rps when the hot water valve moved
  bool heater_and_fast = false;
  uint64_t gas_dead_since = 0, last_start = 0, last_stop = 0;
  uint64_t shortest_run = UINT64_MAX, shortest_rest = UINT64_MAX;
  float max_supply = 0;

  bool blower() const { return !core.out.fan_off || !chain; }

  // Water in at layer a and out at layer b, m = share of a layer.
  void push(int a, int b, float t_in, float m) {
    const int d = b > a ? 1 : -1;
    float carry = t_in;
    for (int k = a;; k += d) {
      const float was = T[k];
      T[k] += (carry - T[k]) * m;
      carry = was;
      if (k == b) break;
    }
  }

  void step() {
    const auto &o = core.out;
    const float dt = 0.5f;
    float *const sensor[3] = {&top, &mid, &bot};
    for (int k = 0; k < 3; k++)
      if (*sensor[k] != seen[k]) T[3 * k] = T[3 * k + 1] = T[3 * k + 2] = *sensor[k];
    ms += 500;
    const bool run = o.run_permit && o.drive_run && chain && drive_alive && !drive_trip && !compressor_dead;
    const float want = run ? o.drive_rps : 0;
    rps += std::clamp(want - rps, -12.f * dt, 6.f * dt);
    if (!o.run_permit || !chain)
      rps = 0;
    const bool turning = rps > 1;

    // Compressor: 8 kW heat at 66 rps with 0/35 C, less with a colder evaporator and hotter water.
    float heat = 0, el = 0;
    if (turning) {
      const float te = brine_out - 3, tc = flow + 2;
      heat = 8000 * rps / 66 * std::exp(0.033f * (te + 6)) * (1 - 0.004f * (tc - 37));
      const float cop = std::max(1.5f, 0.55f * (tc + 273) / std::max(10.f, tc - te));
      el = heat / cop;
      p_suc += (hp::psat_barg(te) * charge - p_suc) * dt / 15;
      p_dis += (hp::psat_barg(tc) * charge - p_dis) * dt / 15;
      t_dis += (tc + 22 + 0.55f * std::max(0.f, tc - te - 30) + tdis_extra - t_dis) * dt / 60;
      sh += (5 + sh_error - sh) * dt / 20;
      t_suc = te + sh;
      heatsink += (30 + rps * 0.4f - heatsink) * dt / 300;
    } else {
      const float cold = std::min({brine_in, brine_out, 20.f});
      p_suc += (hp::psat_barg(cold) * charge - p_suc) * dt / 120;
      p_dis += (hp::psat_barg(20) * charge - p_dis) * dt / 60;
      t_dis += (20 - t_dis) * dt / 1800;
      t_suc += (20 - t_suc) * dt / 1800;
      sh += (8 - sh) * dt / 60;
      heatsink += (25 - heatsink) * dt / 300;
    }

    // Brine
    if (o.brine_pump > 0) {
      brine_in += (ground - (heat - el) * 0.0004f - brine_in) * dt / 200;
      brine_out += (brine_in - (heat - el) / (1900 * 1.15f * o.brine_pump) - brine_out) * dt / 20;
    } else {
      brine_in += (20 - brine_in) * dt / 7200;
      brine_out += (20 - brine_out) * dt / 7200;
    }

    // Tank, 67 l per layer = 279 kJ/K
    const float C = 279000;
    const float q = o.heating_pump * 1400.f / 3600;  // kg/s through the condenser
    if (q > 0) {
      ret += (T[8] - ret) * dt / 10;
      flow += (ret + heat / (q * 4186) - flow) * dt / 15;
      push(o.dhw_valve && !dhw_valve_stuck ? 0 : 4, 8, flow, q * 4186 * dt / C);
    }
    // Shunt and radiators or pool
    shunt = std::clamp(shunt + (o.shunt_open ? dt / 30 : 0) - (o.shunt_close ? dt / 30 : 0), 0.f, 1.f);
    const bool pool_flow_on = pool_exists && pool_pump_works && o.pool_pump_request;
    float out_w = 0, back = room;
    if (o.radiator_pump) {
      if (o.pool_valve) {
        out_w = pool_flow_on ? std::max(0.f, (supply - pool) * 900) : 0;
        pool_ret += (supply - out_w / (0.25f * 4186) - pool_ret) * dt / 20;
        back = pool_ret;
        pool += out_w * dt / (30000 * 4186.f);
      } else {
        out_w = std::max(0.f, (supply - room) * 300);  // radiators: 6 kW at 20 K over the room
        back = supply - out_w / (0.25f * 4186);
        room += out_w * dt / 3.6e7f;
      }
      supply += (shunt * T[4] + (1 - shunt) * back - supply) * dt / 20;
      const float mcp = shunt * 0.25f * 4186 * dt / C;
      push(8, 4, back, mcp);
    }
    room += ((21.5f - room) * 0 - (room - outdoor) * house_w_per_k + 500) * dt / 3.6e7f;
    if (hot_water_w > 0)  // the coil runs through the whole tank, most of the heat is taken at the top
      for (int k = 0; k < 9; k++) T[k] -= hot_water_w * (k < 3 ? 0.2f : 0.4f / 6) * dt / C;
    for (float &x : T) x -= 8 * dt / C;
    // Immersion heater, low in the tank
    const int steps = o.heater[0] + o.heater[1] + o.heater[2];
    T[7] += steps * 2000 * dt / C;
    kwh_heater += steps * 2.0 * dt / 3600;
    // Hot water rises
    for (int pass = 0; pass < 2; pass++)
      for (int k = 8; k > 0; k--)
        if (T[k] > T[k - 1]) T[k] = T[k - 1] = (T[k] + T[k - 1]) / 2;
    for (int k = 0; k < 3; k++) seen[k] = *sensor[k] = T[3 * k + 1];

    // Leak: the box fills up, the fan empties it.
    if (gas_leak && charge > 0) {
      charge = std::max(0.f, charge - dt / 1500);
      lfl += 0.25f * dt;
    }
    if (blower() && !air_blocked)
      lfl += (0 - lfl) * dt / 8;
    if (!gas_alive && gas_dead_since == 0) gas_dead_since = ms;
    if (gas_alive) gas_dead_since = 0;

    // Statistics
    kwh_el += el * dt / 3.6e6;
    kwh_heat += heat * dt / 3.6e6;
    if (run && !was_on) {
      starts++;
      if (last_stop) shortest_rest = std::min(shortest_rest, ms - last_stop);
      last_start = ms;
    }
    if (!run && was_on) {
      shortest_run = std::min(shortest_run, ms - last_start);
      last_stop = ms;
    }
    was_on = run;
    if (o.dhw_valve != was_valve) fastest_valve_move = std::max(fastest_valve_move, rps);
    was_valve = o.dhw_valve;
    if (steps && rps > 60.5f) heater_and_fast = true;
    max_supply = std::max(max_supply, supply);

    // Hand the readings to the program
    auto &i = core.in;
    i.gas_age = gas_alive ? 500 : (uint32_t) (ms - gas_dead_since + 500);
    i.gas_measuring = ms > 30000;
    i.gas_lfl = gas_silent_fault ? 0 : lfl;
    i.gas_leak = i.gas_lfl >= 10;
    i.p_dis = p_dis; i.t_dis = t_dis;
    i.eev_age = eev_alive ? 1000 : 60000;
    i.p_suc = p_suc; i.t_suc = t_suc; i.superheat = sh;
    i.drive_age = drive_alive && chain ? 1000 : 60000;
    i.rps = rps; i.heatsink = heatsink; i.drive_tripped = drive_trip;
    i.airflow = air_stuck || (blower() && !air_blocked);
    i.chain_ok = chain;
    i.pool_flow = pool_flow_on;
    i.brine_in = brine_in; i.brine_out = brine_out; i.hp_flow = flow; i.hp_return = ret;
    i.tank_top = top; i.tank_mid = mid; i.tank_bot = bot;
    i.shunt_supply = supply; i.outdoor = outdoor;
    if (pool_exists) { i.pool_water = pool; i.pool_return = pool_ret; }
    if (ms % 30000 == 0)
      for (int k = 0; k < 5; k++)
        if (energy_controller) core.request(k, req >> k & 1);
    core.tick(ms);
  }
  void run(double minutes, std::function<void()> each = nullptr) {
    for (uint64_t n = (uint64_t) (minutes * 120); n > 0; n--) {
      step();
      if (each) each();
    }
  }
  bool on() const { return core.out.run_permit; }
};
