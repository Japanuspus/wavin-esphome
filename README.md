# Wavin AHC 9000 bridge

This ESPHome firmware connects a Wavin AHC 9000 (Jablotron AC-116) to Home Assistant over wired Ethernet using a LaskaKit ESPlan v2.1. Each configured thermostat appears as one room climate control.

## Configure and build

On Linux x86-64 install Docker Engine and `just`. From the repository root, create your local configuration once.

```sh
cp -n rooms.example.yaml rooms.yaml
(umask 077; set -C; printf 'api_key: "%s"\n' "$(openssl rand -base64 32)" > secrets.yaml)
```

Edit `rooms.yaml` to match the output numbers on your Wavin controller. Use `name: Bedroom` and `channel: 1` for a thermostat controlling output 1, or `members: [2, 3]` for a thermostat shared by outputs 2 and 3. Use each connected output once. Keep the encryption key for pairing and subsequent builds. The build uses local configuration and works with Home Assistant disconnected.

```sh
just check
just build
```

If this checkout includes the prepared release and unpacked image, you can use the bundled tools directly after creating your local YAML files.

```sh
export WAVIN_ROOTFS="$PWD/.build-tools/rootfs" WAVIN_OFFLINE=1
release/just check
release/just build
```

The first online build on a new host downloads the pinned ESPHome image and toolchain. For an archived build environment, follow the [offline restore instructions](docs/build.md).

## Install over USB

Connect the ESPlan to the build computer with a USB-C data cable. Identify its serial port under `/dev/serial/by-id/` or `/dev/ttyUSB*` and supply that path. Your account needs serial access.

```sh
just upload /dev/ttyUSB0
```

## Connect to the Wavin controller

Use a separate Ethernet patch cable from the ESPlan LAN jack to your network. For the Wavin connection, wire a modified patch cable from either Wavin CTS socket to the ESPlan screw terminals. Identify conductors by RJ45 pin number and check continuity before connecting power.

| Wavin CTS RJ45 pins | ESPlan terminal |
| --- | --- |
| 1 and 2 | GND |
| 3 | B |
| 4 and 5 | Leave disconnected |
| 6 | A |
| 7 and 8 | +24 V, conditional on supply capacity |

For initial testing, power the ESPlan over USB and insulate pins 7 and 8. Before using those pins for power, verify the CTS port can supply the board’s operating and startup current. The installation assumes a controller with firmware MC61015 or later and no Wavin display sharing the bus. [Wavin wiring references](reference/Wavin.md) and [ESPlan schematic and board notes](reference/ESPlan.md)

## Pair with Home Assistant

Open **Settings → Devices & services** and configure the discovered ESPHome device. For manual setup, add **ESPHome** and enter the board’s DHCP address or `wavin-bridge.local`, port `6053`. Supply the `api_key` from your local secrets file. The climate names come from `rooms.yaml`. [Home Assistant ESPHome integration](https://www.home-assistant.io/integrations/esphome/)
