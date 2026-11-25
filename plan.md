# Wavin AHC 9000 bridge implementation plan

Build a standalone ESPHome node for the LaskaKit ESPlan v2.1. The installer enters the output numbers printed on the Wavin controller and the room name associated with each thermostat. The bridge publishes one climate entity per thermostat over Ethernet. The existing Wavin controller continues to manage its actuators.

## How to enter the installation

For an already paired system, the physical output-to-thermostat mapping is sufficient to configure climate entities for the controller’s primary room thermostats. Use `channel` for one output and `members` for all outputs sharing a thermostat. Give each entry its room name. Omit unused outputs. The installer does not need thermostat serial numbers or Home Assistant entity IDs.

The controller exposes a primary element for each channel. Zero means unused. Joined channels should report the same primary element, and its value minus one identifies the element page for temperature readings. The v3 component performs this lookup during polling and sends a grouped setpoint to each member. Enter output labels 1–16 directly in YAML. Two actuators wired to one physical output share one channel entry. An additional sensor learned to a channel does not automatically become a separate climate entity. See [register specification §§1.3.13 and 1.4.4](reference/Jablotron_AC-116_Modbus_register_specification.pdf) and the [pinned v3 component implementation](https://github.com/heinekmadsen/esphome_wavinahc9000v3/blob/b63b0d23ff09cf40371a77f5f80091ddac63649d/esphome/components/wavin_ahc9000/wavin_ahc9000.cpp).

This example puts Bedroom on output 1 and Living Room on outputs 2 and 3. The installer edits the climate entries and supplies a locally generated base64-encoded 32-byte API key in an untracked adjacent `secrets.yaml` under `api_key`. Use that same key when adding the node to Home Assistant after installation.

```yaml
esphome:
  name: wavin-bridge
esp32:
  board: esp32dev
  framework:
    type: esp-idf
external_components:
  - source:
      type: local
      path: esphome/components
    components: [wavin_ahc9000]
ethernet:
  type: LAN8720
  mdc_pin: GPIO23
  mdio_pin: GPIO18
  clk:
    pin: GPIO17
    mode: CLK_OUT
  phy_addr: 0
  power_pin: GPIO5
uart:
  id: wavin_uart
  tx_pin: GPIO4
  rx_pin: GPIO36
  baud_rate: 38400
  parity: NONE
  stop_bits: 1
api:
  reboot_timeout: 0s
  encryption:
    key: !secret api_key
wavin_ahc9000:
  id: wavin
  uart_id: wavin_uart
climate:
  - platform: wavin_ahc9000
    wavin_ahc9000_id: wavin
    name: Bedroom
    channel: 1
  - platform: wavin_ahc9000
    wavin_ahc9000_id: wavin
    name: Living Room
    members: [2, 3]
```

## Implementation sequence

1. Copy the v3 `esphome/components/wavin_ahc9000` component from commit `b63b0d23ff09cf40371a77f5f80091ddac63649d` into the path shown above. Retain author attribution, upstream notices and a record of the commit and local changes. Apply the project’s CC BY-NC-SA assumption to prior art missing license terms and record it as a project assumption. Keep all application code, YAML and build recipes in this repository. Use ESPHome’s native API and ESP-IDF framework. The example uses air temperature only.
2. Start with ESPHome 2025.9.3, the version used to validate the example. Pin the build environment by image digest and host architecture. Record resolved ESP-IDF, PlatformIO platform, compiler and framework package versions with hashes. Preserve the image and verified framework/toolchain downloads in a release archive outside Git so a future build can restore them even if upstream removes a package. Record the restore commands in `docs/`.
3. Provide a justfile with `just check` for configuration validation, `just build` for compilation, and `just upload /dev/ttyUSB0` for uploading the built image to an explicitly selected local USB port. Use the same pinned environment throughout and map the selected serial device into the uploader if containerized. Keep the API key local. Building and flashing require neither a running Home Assistant instance nor network discovery. Document the commands and Ethernet API pairing in the README. [ESPHome CLI](https://esphome.io/guides/cli/)
4. Check the example and reject duplicate or overlapping output assignments across climate entries, out-of-range outputs, and entries specifying both grouping forms. Compile from a clean checkout using a test key. Repeat from a fresh directory with restored build inputs and network access disabled. Record firmware hashes and investigate any differences before claiming binary reproducibility. Save the verified firmware, build manifest and USB command for the subsequent upload test.

## Verification and hardware handoff

The example passed `esphome config` with ESPHome 2025.9.3 and the pinned local component. ESPHome flagged GPIO5 as a strapping pin. The v2.1 schematic assigns it to PHY reset. Schema validation establishes that manual configuration is accepted. Compilation, USB upload and communication with the installed controller are separate milestones.

Before using Wavin bus power, establish that the RJ45 supply supports the board’s operating and startup current. The archived documents establish voltage and polarity but omit the available current. The USB programming connection can power the board for the next upload test. Keep the Wavin CTS cable distinct from the Ethernet cable. The documented CTS interface requires controller firmware MC61015 or later and exclusive use of the bus in this installation. [ESPlan hardware notes](reference/ESPlan.md) and [Wavin wiring and firmware notes](reference/Wavin.md)
