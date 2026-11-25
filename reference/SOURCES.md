# Local reference sources

These files are preserved locally so the hardware and protocol facts needed to
rebuild or debug the bridge do not depend on mutable web links. Downloaded or
copied on 2026-11-25.

| Local file | Upstream source | SHA-256 |
|---|---|---|
| `ESPlan_v2.1_schematic.pdf` | [LaskaKit/ESPlan `HW/ESPlan_v2.1.pdf`](https://github.com/LaskaKit/ESPlan/blob/d823b104a24937088e833f0f00b60d13abdead0e/HW/ESPlan_v2.1.pdf) | `0fd7fb4c2fa7c1d97222ece9262b8a362e290f213e5353e2a5475595d83b65c1` |
| `Jablotron_AC-116_Modbus_register_specification.pdf` | [Wavin v3 repository copy](https://github.com/heinekmadsen/esphome_wavinahc9000v3/blob/b63b0d23ff09cf40371a77f5f80091ddac63649d/Wavin%20Modbus%20specification%20AHC9000%20direkte.pdf) | `a2b220125ca491bb04818e0c3181c44f5f5373f180a46c107c4d1fa48df2f767` |
| `Wavin_AHC_9000_CTS_Modbus_technical_note.pdf` | [Wavin technical note 1422-3-2014](https://14540804012878994533.googlegroups.com/attach/63ca78bec9afc/1422-3-2014_Teknisk%20information_Modbus.pdf?part=0.1) | `8083dc080a3e2dd4d93d94685816eb7edd095406b2113355bee498619a7556b5` |
| `Wavin_AHC_9000_installation_manual.pdf` | [Wavin Mediahub](https://mediahub.wavin.com/m/3af5478834e491ad/original/Wavin-AHC-9000-styreenhed-til-gulvvarme-1-16-kredse.pdf) | `0abd60e76f6cc4a4065b729083d1a66f36741a621e58d0a5b0fb582e65cff04e` |
| `Jablotron_AC-116-NW_EU_declaration.pdf` | [Jablotron download](https://www.jablotron.com/upload/downloads/prohlaseni_o_shode/EU_2018.17_AC-116-NW.pdf) | `f01b2a4b81f7d734626babfe0ba454264ade38fcf986c8d445d19da9c50e536c` |
| `Visility_Wavin_application_note_v1.2.pdf` | [Visility application note](https://www.visility.com/media/ewuhr1gb/visility-applikationnote-wavin-gulvvarmestyring-v1-2.pdf) | `a176ed37b895c22f0dc57769efbd9abf42d4a893032dd1c62494b0e373dd7766` |

The ESPlan schematic was copied from LaskaKit repository commit
`d823b104a24937088e833f0f00b60d13abdead0e`. The Modbus register specification
was copied from the v3 component repository at tag `v0.1`, commit
`b63b0d23ff09cf40371a77f5f80091ddac63649d`.

Verify the archive at any time with:

```sh
sha256sum -c reference/SHA256SUMS
```

