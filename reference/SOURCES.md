# Local reference sources

These files are preserved locally so the hardware and protocol facts needed to
rebuild or debug the bridge do not depend on mutable web links. Downloaded or
copied on 2026-11-25.

- [ESPlan_v2.1_schematic.pdf](ESPlan_v2.1_schematic.pdf) from [LaskaKit/ESPlan `HW/ESPlan_v2.1.pdf`](https://github.com/LaskaKit/ESPlan/blob/d823b104a24937088e833f0f00b60d13abdead0e/HW/ESPlan_v2.1.pdf).
- [Jablotron_AC-116_Modbus_register_specification.pdf](Jablotron_AC-116_Modbus_register_specification.pdf) from [Wavin v3 repository copy](https://github.com/heinekmadsen/esphome_wavinahc9000v3/blob/b63b0d23ff09cf40371a77f5f80091ddac63649d/Wavin%20Modbus%20specification%20AHC9000%20direkte.pdf).
- [Wavin_AHC_9000_CTS_Modbus_technical_note.pdf](Wavin_AHC_9000_CTS_Modbus_technical_note.pdf) from [Wavin technical note 1422-3-2014](https://14540804012878994533.googlegroups.com/attach/63ca78bec9afc/1422-3-2014_Teknisk%20information_Modbus.pdf?part=0.1).
- [Wavin_AHC_9000_installation_manual.pdf](Wavin_AHC_9000_installation_manual.pdf) from [Wavin Mediahub](https://mediahub.wavin.com/m/3af5478834e491ad/original/Wavin-AHC-9000-styreenhed-til-gulvvarme-1-16-kredse.pdf).
- [Jablotron_AC-116-NW_EU_declaration.pdf](Jablotron_AC-116-NW_EU_declaration.pdf) from [Jablotron download](https://www.jablotron.com/upload/downloads/prohlaseni_o_shode/EU_2018.17_AC-116-NW.pdf).
- [Visility_Wavin_application_note_v1.2.pdf](Visility_Wavin_application_note_v1.2.pdf) from [Visility application note](https://www.visility.com/media/ewuhr1gb/visility-applikationnote-wavin-gulvvarmestyring-v1-2.pdf).
- [ESPlan product pinout](ESPlan_product_pinout.svg) from the [manufacturer’s product CDN](https://cdn.myshoptet.com/usr/www.laskakit.cz/user/documents/upload/Katalog/Laskakit-Devkit-Pinouts/ESPLan_Pinout.svg).
- [ESPlan manufacturer README](ESPlan_v2.1_manufacturer_README.txt) from the [schematic source revision](https://github.com/LaskaKit/ESPlan/blob/d823b104a24937088e833f0f00b60d13abdead0e/README.md), preserved as plain text.
- [ESP8266 MQTT schematic](Wavin_MQTT_schematic.png) from [dkjonas’s electronics directory](https://raw.githubusercontent.com/dkjonas/Wavin-AHC-9000-mqtt/master/electronics/schematic.png).

The ESPlan schematic was copied from LaskaKit repository commit
`d823b104a24937088e833f0f00b60d13abdead0e`. The Modbus register specification
was copied from the v3 component repository at tag `v0.1`, commit
`b63b0d23ff09cf40371a77f5f80091ddac63649d`.

Verify every file against [SHA256SUMS](SHA256SUMS) from the repository root.

```sh
sha256sum -c reference/SHA256SUMS
```

