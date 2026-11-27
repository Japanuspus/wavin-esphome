# How the Wavin bridge works

The AHC 9000 pairs the room thermostats with actuator outputs and runs the heating loops. The ESPlan v2.1 reads the controller over RS485 and exposes the configured rooms through ESPHome’s encrypted native API on Ethernet. Home Assistant can read room temperatures and request changes to the controller’s settings.

## From output labels to climate entities

At build time, ESPHome includes the installer’s room map from `rooms.yaml`. A `channel` entry identifies one physical output numbered 1–16. A `members` entry lists the outputs sharing a thermostat. Both produce a single named climate entity. Validation rejects repeated output numbers within or across rooms. The controller supplies the primary thermostat element index during polling, so the installer can configure a room from the printed output labels without entering a sensor serial number. [Example room map](../rooms.example.yaml) and [register specification §§1.3.13 and 1.4.4](../reference/Jablotron_AC-116_Modbus_register_specification.pdf)

## From controller registers to Ethernet

The ESP32 sends requests to controller address 1 using UART TX on GPIO4 and RX on GPIO36 at 38400 baud, 8N1. The onboard transceiver switches RS485 direction automatically. The local Wavin component reads channel and element registers with function 0x43 and uses 0x44 and 0x45 for writes and masked writes. It polls temperatures and setpoints and sends a grouped setpoint change to each configured member in turn. [Component implementation](../esphome/components/wavin_ahc9000/wavin_ahc9000.cpp)

The LAN8720A uses GPIO17 for its 50 MHz clock output, GPIO23 and GPIO18 for management, and GPIO5 for reset. The ESPlan LAN jack goes to the IP network. The Wavin CTS cable goes to the separate screw terminals. A DHCP address and the key compiled from `secrets.yaml` allow Home Assistant to pair after installation. Building, USB flashing, and controller polling work independently of Home Assistant. [Board configuration](../wavin.yaml) and [wiring table](../README.md#connect-to-the-wavin-controller)

## Build and hardware verification

The host builds the application with a local copy of the Wavin component and a pinned ESPHome toolchain. The USB recipe flashes the resulting factory image. The firmware has compiled successfully with the Podman bootstrap recipe. USB installation, controller communication, and Ethernet pairing on the physical board are the remaining hardware checks. [Build notes](build.md) and [task tracker](../todo.md)
