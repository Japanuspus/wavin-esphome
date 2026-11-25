# Wavin AHC 9000 (Jablotron AC-116)

The Wavin AHC 9000 is a multi-zone floor-heating controller manufactured by Jablotron (AC-116/AC-116-NW). Its two interchangeable RJ45 sockets expose an RS-485 Modbus RTU/CTS connection (not Ethernet); the separate `+U/A/B/GND` screw terminals are for wired room thermostats, not the documented CTS interface. No Wavin display is installed in this setup. The Modbus interface is **not galvanically isolated** and uses manufacturer-specific register operations.

## CTS RJ45 pinout

| RJ45 pin(s) | Signal | Proposed ESPlan v2.1 RS485 terminal |
|---|---|---|
| 1, 2 | GND | GND |
| 3 | B (TX/RX−) | B |
| 4, 5 | Not connected | — |
| 6 | A (TX/RX+) | A |
| 7, 8 | +24 V DC | `12/24V IN/OUT` **only after verifying supply current capacity** |

**Physical source:** local [Wavin technical note 1422-3-2014, p. 1, RJ45 table](Wavin_AHC_9000_CTS_Modbus_technical_note.pdf); [ESPlan terminal definitions](https://github.com/LaskaKit/ESPlan/blob/main/README.md#-rs485--wiring--terminal-voltage). For an independent wiring reference, see the local [Visility application note, p. 5 (A/B and T568B colours)](Visility_Wavin_application_note_v1.2.pdf). Wavin specifies no maximum current for the RJ45's 24 V feed in these documents; its actuator current rating is **not** a rating for this output. Measure/verify before powering the ESPlan from Wavin. Do not plug the Wavin RJ45 directly into Ethernet equipment. File provenance and hashes are in [SOURCES.md](SOURCES.md).

## Protocol and documents

- **Serial:** 38400 baud, 8 data bits, **no parity**, 1 stop bit (8N1), per the local [Jablotron AC-116 register specification, §5.1, p. 43](Jablotron_AC-116_Modbus_register_specification.pdf). Custom function codes include `0x43` (read by index), `0x44` (write by index) and `0x45` (masked write by index); use the register specification for exact framing.
- **Firmware requirement:** controller MC61015 or later for the documented CTS interface; no simultaneous Wavin display [Wavin CTS technical note](Wavin_AHC_9000_CTS_Modbus_technical_note.pdf).
- [Wavin installation manual (PDF)](Wavin_AHC_9000_installation_manual.pdf) — socket locations and wired-thermostat terminals.
- [Jablotron AC-116 / Wavin Modbus register map (PDF)](Jablotron_AC-116_Modbus_register_specification.pdf) — command formats, channels and registers.
- [Jablotron AC-116-NW declaration (PDF)](Jablotron_AC-116-NW_EU_declaration.pdf) — OEM identity.
