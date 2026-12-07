# List the available activities.
default: requirements
    @{{quote(just_executable())}} --list

# Check that all required host commands are on PATH.
requirements:
    @./scripts/requirements

# Create the local room map and a private encryption key on first use.
init: requirements
    @uv run --no-project scripts/init-config.py

# Build online to populate the Podman image store and toolchain cache.
bootstrap: init
    WAVIN_OFFLINE=0 ./scripts/firmware build

# Validate the room map and hardware configuration.
check:
    ./scripts/firmware check

# Compile the configured factory image.
build:
    ./scripts/firmware build

# List attached USB serial devices.
ports: requirements
    @bash -c 'shopt -s nullglob; ports=(/dev/serial/by-id/* /dev/ttyUSB* /dev/ttyACM*); if (( ${#ports[@]} )); then printf "%s\n" "${ports[@]}"; else echo "No USB serial ports found"; fi'

# Flash the compiled image to the selected device.
upload device:
    ./scripts/firmware upload {{quote(device)}}

# Monitor USB debug logs at 115200 baud using GNU Screen.
monitor device:
    screen {{quote(device)}} 115200
