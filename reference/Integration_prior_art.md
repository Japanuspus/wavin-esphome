# Wavin AHC 9000 integration prior art

These projects implement or explore the **Wavin AHC 9000 / Jablotron AC-116** proprietary Modbus-over-RS485 protocol for home automation. The planned device is a **LaskaKit ESPlan v2.1 over wired Ethernet**, preferably with version-pinned standalone firmware. Pin mappings below are copied from each linked project's *specific wiring source*; generic ESP32 example GPIOs are **not** the ESPlan's GPIO assignment. The common **Wavin RJ45 pinout** is documented separately in [Wavin.md](Wavin.md).

## ESPHome implementations

- **[heinekmadsen — ESPHome AHC9000 v3](https://github.com/heinekmadsen/esphome_wavinahc9000v3)** — 16 zones, grouped climate entities, readings, writes, discovery-assisted YAML. **Example UART mapping:** ESP32 `GPIO17 → RS485 transceiver DI (TX)`; `GPIO16 ← RO (RX)`; optional `GPIO4 → DE/RE` direction control. Transceiver `A ↔ Wavin RJ45 pin 6`, `B ↔ pin 3`, common ground `↔ pin 1/2` using the [Wavin CTS pinout](Wavin.md). **Exact project source:** [README — Quick Start UART example](https://github.com/heinekmadsen/esphome_wavinahc9000v3/blob/main/README.md#quick-start-final-config-example) (see `uart:` and `flow_control_pin:`). GPIO17 conflicts with the ESPlan Ethernet clock; remap for this board.
- **[jascdk — ESPHome AHC9000 v4](https://github.com/jascdk/esphome_wavinahc9000v4)** — additional control features. **Explicit generic-board wiring:** Wavin `A → RS485 A+`, `B → RS485 B−`; transceiver `RO → ESP GPIO16`, `DI → GPIO17`, `DE → GPIO5`, `/RE → GPIO5`, `VCC → module-rated 3.3/5 V`, `GND → GND`. **Exact source:** [README — Typical Wiring](https://github.com/jascdk/esphome_wavinahc9000v4/blob/main/README.md#typical-wiring). Its example says `38400 EVEN` parity, whereas the [Jablotron specification §5.1](Wavin.md) explicitly says **38400 8N1**; verify before using. GPIO17 is unsuitable as the ESPlan RS485 TX.
- **[heinekmadsen — older ESPHome components (v1/v2)](https://github.com/heinekmadsen/esphome_components)** — previous components and examples; replaced by v3. The [legacy README's mixed Wavin/Genvex board example](https://github.com/heinekmadsen/esphome_components/blob/main/README.md#example-yaml-for-pcb-to-handle-both-wavin-and-genvex-from-one-esp) assigns `UART1 RX GPIO4 / TX GPIO5` to **that board**, not the ESPlan.

## ESP8266 MQTT implementation — complete original schematic

- **[dkjonas — Wavin-AHC-9000-mqtt](https://github.com/dkjonas/Wavin-AHC-9000-mqtt)** — classic ESP8266/NodeMCU with MAX3072E, DC/DC supply and MQTT Discovery. The [actual original schematic](https://github.com/dkjonas/Wavin-AHC-9000-mqtt/blob/master/electronics/schematic.png) shows:

  | Wavin RJ45 (T568B) | MAX3072E / supply |
  |---|---|
  | Pin 1 (white/orange): GND | DC/DC `IN−`, common GND (pin 2 unused *in this schematic*) |
  | Pin 3 (white/green): B | MAX3072E pin 7 (`B`) |
  | Pin 6 (green): A | MAX3072E pin 6 (`A`) |
  | Pin 8 (brown): +24 V | DC/DC `IN+` (pin 7 unused *in this schematic*) |

  **NodeMCU ↔ MAX3072E mapping:** `D7 / GPIO13 (RX) ← RO pin 1`; `D8 / GPIO15 (TX) → DI pin 4`; `D1 / GPIO5 → /RE pin 2 and DE pin 3`; `3V3 → VCC pin 8`; `GND → GND pin 5`. **Exact source:** [schematic.png](https://raw.githubusercontent.com/dkjonas/Wavin-AHC-9000-mqtt/master/electronics/schematic.png), also linked from the [README Hardware section](https://github.com/dkjonas/Wavin-AHC-9000-mqtt/blob/master/README.md#hardware). This is a **different board and 3.3 V regulator**; do not replicate its power conversion on ESPlan.

## USB/Python alternatives and community notes

- **[plazmdk — Home Assistant Wavin USB integration](https://github.com/plazmdk/homeassistant-wavin)** (archived): `USB–RS485 adapter → /dev/ttyUSB0`; its [README setup example](https://github.com/plazmdk/homeassistant-wavin/blob/master/README.md#installationsetup) **does not provide a wire-by-wire adapter pinout**. Use the Wavin manufacturer's RJ45 mapping from [Wavin.md](Wavin.md), checking the particular USB adapter's A/B labels.
- **[paller — wavin-controller](https://github.com/paller/wavin-controller)** (Python backend referenced by plazmdk): [README example](https://github.com/paller/wavin-controller/blob/master/README.md#example) uses a USB–RS485 converter at `/dev/ttyUSB0`; **no separate electrical pin mapping documented**.
- **[spiff42 — wavin-python](https://github.com/spiff42/wavin-python)** (minimalmodbus driver / register examples): [README — Establish communication](https://github.com/spiff42/wavin-python/blob/master/README.md#establish-communication) uses an FT232-based USB–RS485 adapter via `/dev/ttyUSB0`; **no adapter-specific A/B wiring map**.
- **[IHC-User.dk discussion](https://www.ihc-user.dk/forum/forums/topic/7499-gulvvarmestyring-af-wavin-ahc9000-brug-af-wavin-termostater/)** — Danish user experiences and ESP8266/RS485 integration reports; not a manufacturer wiring specification.

**Reference protocol documents:** [Wavin CTS/RJ45 note](Wavin.md) and [Jablotron's full AC-116 Modbus register specification](https://github.com/heinekmadsen/esphome_wavinahc9000v3/blob/main/Wavin%20Modbus%20specification%20AHC9000%20direkte.pdf). Treat older code/YAML as implementation examples, not authoritative pinouts or firmware-compatibility guarantees.
