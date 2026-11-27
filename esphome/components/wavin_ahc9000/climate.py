import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import climate
from esphome.const import CONF_ID, CONF_NAME

from . import WavinAHC9000, WavinZoneClimate

CONF_PARENT_ID = "wavin_ahc9000_id"
CONF_CHANNEL = "channel"
CONF_MEMBERS = "members"


CONF_STRICT_MODE_WRITES = "strict_mode_writes"

CONF_USE_FLOOR_TEMPERATURE = "use_floor_temperature"

CONFIG_SCHEMA = climate.climate_schema(WavinZoneClimate).extend(
    {
        cv.GenerateID(CONF_PARENT_ID): cv.use_id(WavinAHC9000),
        cv.Optional(CONF_CHANNEL): cv.int_range(min=1, max=16),
        cv.Optional(CONF_MEMBERS): cv.ensure_list(cv.int_range(min=1, max=16)),
        cv.Optional(CONF_STRICT_MODE_WRITES, default=False): cv.boolean,
        cv.Optional(CONF_USE_FLOOR_TEMPERATURE, default=False): cv.boolean,
    }
)


async def to_code(config):
    hub = await cg.get_variable(config[CONF_PARENT_ID])
    var = cg.new_Pvariable(config[CONF_ID])
    await climate.register_climate(var, config)
    # Bind to hub
    cg.add(var.set_parent(hub))
    if CONF_CHANNEL in config:
        cg.add(var.set_single_channel(config[CONF_CHANNEL]))
        cg.add(hub.add_active_channel(config[CONF_CHANNEL]))
        if config[CONF_STRICT_MODE_WRITES]:
            cg.add(hub.set_strict_mode_write(config[CONF_CHANNEL], True))
        if config[CONF_USE_FLOOR_TEMPERATURE]:
            cg.add(var.set_use_floor_temperature(True))
        cg.add(hub.add_channel_climate(var))
    if CONF_MEMBERS in config:
        cg.add(var.set_members(config[CONF_MEMBERS]))
        for ch in config[CONF_MEMBERS]:
            cg.add(hub.add_active_channel(ch))
        cg.add(hub.add_group_climate(var))


def validate_room_assignments(config):
    from esphome import final_validate as fv

    assigned = set()
    for room in fv.full_config.get()["climate"]:
        if room.get("platform") != "wavin_ahc9000" or room[CONF_PARENT_ID] != config[CONF_PARENT_ID]:
            continue
        if (CONF_CHANNEL in room) == (CONF_MEMBERS in room):
            raise cv.Invalid("Specify exactly one of channel or members for each Wavin climate")
        outputs = [room[CONF_CHANNEL]] if CONF_CHANNEL in room else room[CONF_MEMBERS]
        if not outputs:
            raise cv.Invalid("A Wavin climate must have at least one output")
        for output in outputs:
            if output in assigned:
                raise cv.Invalid(f"Wavin output {output} appears more than once")
            assigned.add(output)
    return config


FINAL_VALIDATE_SCHEMA = validate_room_assignments
