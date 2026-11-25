# LaskaKit ESPlan v2.1

The LaskaKit ESPlan v2.1 is an ESP32-WROOM-32E board with **wired 10/100 Ethernet (LAN8720A)**, an onboard **half-duplex RS485 transceiver (WS3081)**, USB-C programming and a four-way RS485/power terminal. It is suitable for a self-contained Wavin bridge running either a pinned ESPHome image or custom Rust firmware (Embassy/ESP-IDF); the PCB versus IPEX variants only change the Wi-Fi antenna arrangement.

## Power and connectors

| Interface | Specification |
|---|---|
| DC screw terminal | **7–40 V DC**, manufacturer recommends 12/24 V; LMR14050 buck to 5 V, then 3.3 V LDO |
| USB-C | 5 V, flashing / development |
| PoE | Optional SDaPo DP9900M module; **not fitted by default** |
| RS485 screw terminal | `12/24V IN/OUT`, `GND`, `A`, `B` (power terminal is the board's DC input/output rail) |
| RS485 termination | Selectable onboard 120 Ω via `BUS_TERM` jumper |
| Ethernet pins | LAN8720A: MDC `GPIO23`, MDIO `GPIO18`, PHY reset `GPIO5`, 50 MHz clock **output `GPIO17`** |
| RS485 UART | TX `GPIO4`, RX `GPIO36`; onboard transistor provides automatic half-duplex direction control |

**Sources:** [local ESPlan v2.1 schematic](ESPlan_v2.1_schematic.pdf), [LaskaKit ESPlan v2.1 repository — power/RS485/GPIO tables](https://github.com/LaskaKit/ESPlan/blob/main/README.md), [manufacturer product page](https://www.laskakit.cz/en/laskakit-esplan-esp32-lan8720a-max485-poe/), [manufacturer v2.1 product pinout](https://cdn.myshoptet.com/usr/www.laskakit.cz/user/documents/upload/Katalog/Laskakit-Devkit-Pinouts/ESPLan_Pinout.svg) (confirm against physical PCB revision). See [SOURCES.md](SOURCES.md) for provenance and hashes.

## Wavin connection and firmware caveats

- [Wavin RJ45 pins](Wavin.md): `1/2 → GND`, `3 → B`, `6 → A`, `7/8 → 24 V DC` (last connection **conditional** on verifying Wavin's available current); use a custom cable, **not** the ESPlan Ethernet jack.
- Neither manufacturer's online overview gives a verified **complete-board operating current or startup peak**; do not infer supply capability from the regulator's rating. A separate 12/24 V supply is the conservative initial choice.
- **Do not copy `GPIO17 TX / GPIO16 RX` from generic Wavin ESPHome YAML:** the ESPlan uses GPIO17 for Ethernet clock. For v2.1, use TX `GPIO4` and RX `GPIO36`; omit ESPHome direction-control pins because the onboard circuit switches automatically.
- [LaskaKit hardware repository](https://github.com/LaskaKit/ESPlan) (see `HW/`, `datasheet/`, `SW/`), [ESPHome Ethernet/LAN8720 documentation](https://esphome.io/components/ethernet/), [ESPHome CLI](https://esphome.io/guides/cli/).
