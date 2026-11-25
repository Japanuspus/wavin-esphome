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

**Physical source:** [Wavin technical note 1422-3-2014, p. 1, RJ45 table](https://14540804012878994533.googlegroups.com/attach/63ca78bec9afc/1422-3-2014_Teknisk%20information_Modbus.pdf?part=0.1&vt=AF4Y-qUY97jZzvxSW6ik5-BiEVy4h7KvtYhChqRNYGYPJJoR0bPk5cUAbRyqSSTsWqvdX4qAkk7FvDUSk5pjG05YVgQ1nuDfHwklyOGir_nZuYo_puQt2Q8); [ESPlan terminal definitions](https://github.com/LaskaKit/ESPlan/blob/main/README.md#-rs485--wiring--terminal-voltage). For an independently hosted wiring reference, see [Visility application note, p. 5 (A/B and T568B colours)](https://www.visility.com/media/ewuhr1gb/visility-applikationnote-wavin-gulvvarmestyring-v1-2.pdf). Wavin specifies no maximum current for the RJ45's 24 V feed in these documents; its actuator current rating is **not** a rating for this output. Measure/verify before powering the ESPlan from Wavin. Do not plug the Wavin RJ45 directly into Ethernet equipment.

## Protocol and documents

- **Serial:** 38400 baud, 8 data bits, **no parity**, 1 stop bit (8N1), per [Jablotron AC-116 register specification, §5.1, p. 43](https://github.com/heinekmadsen/esphome_wavinahc9000v3/blob/main/Wavin%20Modbus%20specification%20AHC9000%20direkte.pdf). Custom function codes include `0x43` (read by index), `0x44` (write by index) and `0x45` (masked write by index); use the register specification for exact framing.
- **Firmware requirement:** controller MC61015 or later for the documented CTS interface; no simultaneous Wavin display [Wavin CTS technical note](https://14540804012878994533.googlegroups.com/attach/63ca78bec9afc/1422-3-2014_Teknisk%20information_Modbus.pdf?part=0.1&vt=AF4Y-qUY97jZzvxSW6ik5-BiEVy4h7KvtYhChqRNYGYPJJoR0bPk5cUAbRyqSSTsWqvdX4qAkk7FvDUSk5pjG05YVgQ1nuDfHwklyOGir_nZuYo_puQt2Q8).
- [Wavin installation manual (PDF)](https://mediahub.wavin.com/m/3af5478834e491ad/original/Wavin-AHC-9000-styreenhed-til-gulvvarme-1-16-kredse.pdf) — socket locations and wired-thermostat terminals.
- [Jablotron AC-116 / Wavin Modbus register map (PDF)](https://github.com/heinekmadsen/esphome_wavinahc9000v3/blob/main/Wavin%20Modbus%20specification%20AHC9000%20direkte.pdf) — command formats, channels and registers.
- [Jablotron AC-116-NW declaration (PDF)](https://www.jablotron.com/upload/downloads/prohlaseni_o_shode/EU_2018.17_AC-116-NW.pdf) — OEM identity.
