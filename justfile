# List the available activities.
default: requirements
    @{{quote(just_executable())}} --list

# Check that both required host commands are on PATH.
requirements:
    @./scripts/requirements

# Create the local room map and a private encryption key on first use.
init: requirements
    @python3 scripts/init-config.py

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

# Verify every file in the archived release.
verify-release: requirements
    @cd release && sha256sum -c SHA256SUMS

# Prepare the archived toolchain for offline builds with Podman.
restore: verify-release
    @./scripts/restore
