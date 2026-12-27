"""The heat pump controller as an ESPHome component: connects hp_core (the rules) to sensors and outputs."""

import esphome.codegen as cg
from esphome.components import binary_sensor, modbus, output, sensor
import esphome.config_validation as cv
from esphome.const import CONF_ID
from esphome.core import CORE

DEPENDENCIES = ["modbus"]


def AUTO_LOAD():
    return ["web_server_base"] if CORE.is_esp32 else []


heatpump_ns = cg.esphome_ns.namespace("heatpump")
HeatPump = heatpump_ns.class_("HeatPump", cg.Component)

# name: (must exist, longest age in s before the value is thrown away)
SENSORS = {
    "gas_mode": (True, 5),
    "gas_leak": (True, 5),
    "gas_faults": (True, 5),
    "gas_lfl": (True, 5),
    "discharge_pressure": (True, 5),
    "discharge_temperature": (True, 30),
    "suction_pressure": (True, 30),
    "suction_temperature": (True, 30),
    "superheat": (True, 30),
    "drive_status": (True, 10),
    "drive_speed": (True, 10),
    "drive_heatsink": (True, 60),
    "brine_in": (True, 120),
    "brine_out": (True, 120),
    "flow": (True, 120),
    "return": (True, 120),
    "tank_top": (True, 120),
    "tank_middle": (True, 120),
    "tank_bottom": (True, 120),
    "shunt_supply": (True, 120),
    "outdoor": (True, 600),
    "pool_water": (False, 120),
    "pool_return": (False, 120),
    "cooling_supply": (False, 120),
    "pool_target": (False, 0),
    "room": (False, 0),
}
INPUTS = {
    "airflow": True,
    "chain_ok": True,
    "drive_fault": True,
    "valve_alarm": True,
    "immersion_overheat": False,
    "hot_water_valve_at_top": False,
    "pool_valve_at_pool": False,
    "pool_flow": False,
    "pool_boost": False,
}
OUTPUTS = {
    "run_permit": True,
    "fan_hold_off": True,
    "heater_1": True,
    "heater_2": True,
    "heater_3": True,
    "hot_water_valve": True,
    "coil_valve": True,
    "coil_fan": True,
    "pool_valve": False,
    "shunt_open": True,
    "shunt_close": True,
    "radiator_pump": True,
    "cooling_pump": False,
    "heatsink_fan": True,
}
PUMPS = ["brine_pump", "heating_pump"]

CONF_MODBUS = "modbus_id"
CONF_DRIVE = "drive_address"
CONF_VALVE = "valve_controller_address"
CONF_VALVE_OFFSET = "valve_register_offset"


def _key(name, required):
    return cv.Required(name) if required else cv.Optional(name)


CONFIG_SCHEMA = cv.Schema(
    {
        cv.GenerateID(): cv.declare_id(HeatPump),
        cv.Required(CONF_MODBUS): cv.use_id(modbus.ModbusClient),
        cv.Optional(CONF_DRIVE, default=1): cv.int_range(min=1, max=63),
        cv.Optional(CONF_VALVE, default=2): cv.int_range(min=1, max=250),
        # 1 if register 40077 is sent as address 76, 0 if it is sent as 77
        cv.Optional(CONF_VALVE_OFFSET, default=1): cv.int_range(min=0, max=1),
        # The valves were bought with end-position switches
        cv.Optional("valve_feedback", default=False): cv.boolean,
        cv.Optional("immersion_contact", default=False): cv.boolean,
        cv.Optional("cooling_fitted", default=False): cv.boolean,
        cv.Required("sensors"): cv.Schema(
            {_key(k, v[0]): cv.use_id(sensor.Sensor) for k, v in SENSORS.items()}
        ),
        cv.Required("inputs"): cv.Schema(
            {_key(k, v): cv.use_id(binary_sensor.BinarySensor) for k, v in INPUTS.items()}
        ),
        cv.Required("outputs"): cv.Schema(
            {
                **{_key(k, v): cv.use_id(output.BinaryOutput) for k, v in OUTPUTS.items()},
                **{cv.Required(k): cv.use_id(output.FloatOutput) for k in PUMPS},
            }
        ),
    }
).extend(cv.COMPONENT_SCHEMA)


async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)
    bus = await cg.get_variable(config[CONF_MODBUS])
    cg.add(var.set_modbus(bus, config[CONF_DRIVE], config[CONF_VALVE], config[CONF_VALVE_OFFSET]))
    cg.add(var.set_plant(config["valve_feedback"], config["immersion_contact"], config["cooling_fitted"]))
    for index, (name, (_, age)) in enumerate(SENSORS.items()):
        if name in config["sensors"]:
            source = await cg.get_variable(config["sensors"][name])
            cg.add(var.set_sensor(index, source, age * 1000))
    for index, name in enumerate(INPUTS):
        if name in config["inputs"]:
            cg.add(var.set_input(index, await cg.get_variable(config["inputs"][name])))
    for index, name in enumerate(OUTPUTS):
        if name in config["outputs"]:
            cg.add(var.set_output(index, await cg.get_variable(config["outputs"][name])))
    for index, name in enumerate(PUMPS):
        cg.add(var.set_pump(index, await cg.get_variable(config["outputs"][name])))
