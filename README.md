# Wavin AHC 9000 bridge

This ESPHome firmware connects a Wavin AHC 9000 (Jablotron AC-116) to Home Assistant over wired Ethernet using a LaskaKit ESPlan v2.1. Each configured thermostat appears as one room climate control.

## Requirements

Install **just** and **Podman** on a Linux x86-64 host and make both commands available on `PATH`. Configure rootless Podman for your user. USB upload uses the `crun` runtime to retain serial-device group access. Local setup uses Python 3, and release recovery uses GNU tar with zstd support.

## Configure and build

From the repository root, verify the release and load the archived ESPHome image and toolchain once with `just restore`. Checks and builds then run in Podman with networking disabled. For a checkout without the release archives, see the [online bootstrap instructions](docs/build.md#online-bootstrap).

```sh
just init
```

This creates `rooms.yaml` and `secrets.yaml` and preserves existing copies. Edit `rooms.yaml` to match the output numbers on your Wavin controller. Use `name: Bedroom` and `channel: 1` for a thermostat controlling output 1, or `members: [2, 3]` for a thermostat shared by outputs 2 and 3. Use each connected output once. Keep the encryption key for pairing and subsequent builds. The build uses local configuration and works with Home Assistant disconnected.

```sh
just check
just build
```

See the [technical overview](docs/overview.md) for the data flow and the [build notes](docs/build.md) for release recovery.

## Install over USB

Connect the ESPlan to the build computer with a USB-C data cable. Run `just ports` and pass the board’s device path to the upload recipe. Your account needs serial access.

```sh
just upload /dev/ttyUSB0
```

## Connect to the Wavin controller

Use a separate Ethernet patch cable from the ESPlan LAN jack to your network. For the Wavin connection, wire a modified patch cable from either Wavin CTS socket to the ESPlan screw terminals. Identify conductors by RJ45 pin number and check continuity before connecting power.

Read the colours below in pin order. Check the crimp on the Wavin end to identify the cable’s colour standard.

| Wavin CTS RJ45 pins | T568B conductors | T568A conductors | ESPlan terminal |
| --- | --- | --- | --- |
| 1 and 2 | White/orange, orange | White/green, green | GND |
| 3 | White/green | White/orange | B |
| 4 and 5 | Blue, white/blue | Blue, white/blue | Leave disconnected |
| 6 | Green | Orange | A |
| 7 and 8 | White/brown, brown | White/brown, brown | +24 V, conditional on supply capacity |

For initial testing, power the ESPlan over USB and insulate pins 7 and 8. Before using those pins for power, verify the CTS port can supply the board’s operating and startup current. The installation assumes a controller with firmware MC61015 or later and no Wavin display sharing the bus. [Wavin wiring references](reference/Wavin.md) and [ESPlan schematic and board notes](reference/ESPlan.md)

## Pair with Home Assistant

Open **Settings → Devices & services** and configure the discovered ESPHome device. For manual setup, add **ESPHome** and enter the board’s DHCP address or `wavin-bridge.local`, port `6053`. Supply the `api_key` from your local secrets file. The climate names come from `rooms.yaml`. [Home Assistant ESPHome integration](https://www.home-assistant.io/integrations/esphome/)
