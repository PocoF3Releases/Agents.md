# Retained implementation commits

Use these anchors to find active implementations. The December 19 and 24 checks verified
each linked commit as an ancestor of the relevant published branch tip.
The [source ledger](repositories.yaml) owns exact heads, and
[validation](validation.md) owns build and device acceptance. Archived IDs remain
available in the [superseded index](../evidence/implementation-links-superseded-20261206.md).

| Feature | Retained source commits | Technical or evidence owner |
| --- | --- | --- |
| XiaomiParts Kotlin and Compose | [1519527](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/1519527b183cf5511daa8470a78faf216c157050) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Touch restore, refresh defaults and Clear Speaker lifecycle | [981b95e](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/981b95e473c2c93163291ecbe2d83c57721a3f89) · [e68a45a](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/e68a45ab144aaa288f33c80c2c23290cd30a3214) · [e48096a](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/e48096a950353e2c388242d972dce31517ffa4c4) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Per-app profile signer and visible package identity | [34a32d9](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/34a32d97feac619c285ba547c4eb9f2debd0abd1) | [Owner](../evidence/daybreak-20261205.md#rom-device-check-december-6-rebuild) |
| Parts host test coverage | [d16e7d4](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/d16e7d488259fe703a58f233af315f2766198886) | [Owner](validation.md#v-parts) |
| MiSound headset choices and product calibration | [2f80743](https://github.com/PocoF3Releases/device_xiaomi_alioth/commit/2f807432864296d29315407b5e94833ca91d85d3) | [Owner](../operations/stock-firmware.md) |
| MiSound native headphone route and calibration catalogues | [a2e70f5](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/a2e70f59cd13bc14824e754448fa360bdd888c94) · [0764839](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/0764839a130f9a192c785289ef20e96264b92684) | [Owner](../memory/dolby-audio.md) |
| MiSound worker and calibration replay binary | [6099a91](https://github.com/PocoF3Releases/vendor_xiaomi_sm8250-common/commit/6099a91ebab2dbfd9dded531c4156196385580e4) · [69ea8dc](https://github.com/PocoF3Releases/vendor_xiaomi_sm8250-common/commit/69ea8dc17f96f1da7d26583a7bec8bb8e1d2406c) | [Owner](../operations/stock-firmware.md) |
| Dolby native DAP, game route and restore policy | [edc05e7](https://github.com/PocoF3Releases/hardware_xiaomi/commit/edc05e7276d48941acd560c670246ddff5114128) | [Owner](../memory/dolby-audio.md) |
| Dolby boot handling | [edc05e7](https://github.com/PocoF3Releases/hardware_xiaomi/commit/edc05e7276d48941acd560c670246ddff5114128) | [Owner](../evidence/daybreak-20261205.md#rom-device-check-december-6-rebuild) |
| AudioFlinger DAP and MiSound ownership | [bf03998](https://github.com/PocoF3Releases/frameworks_av/commit/bf03998a729196c4b1c097e5d00d2d426b6915c2) | [Owner](../memory/dolby-audio.md) |
| DSP media volume route recovery | [e7f8e01](https://github.com/PocoF3Releases/hardware_xiaomi/commit/e7f8e012cb064c9f0bcffce6aeda84fffb52d574) | [Owner](../memory/dolby-audio.md) |
| Fingerprint lifecycle | [316ef51](https://github.com/PocoF3Releases/hardware_xiaomi/commit/316ef5117e929fbd1da81693265d17aeb97c1a46) · [46daca8](https://github.com/PocoF3Releases/hardware_xiaomi/commit/46daca8bdecc489ff7eb3289a3816cc3163d6785) | [Owner](../memory/xiaomiparts-device-ux.md) |
| AW8697 Alioth integration | [745374b](https://github.com/PocoF3Releases/device_xiaomi_alioth/commit/745374b36d5eae9b4cbe827f4869a4dbe7ae3aec) | [Owner](../memory/haptics.md) |
| Stock-backed vendor haptic data | [dd6f2a5](https://github.com/PocoF3Releases/vendor_xiaomi_alioth/commit/dd6f2a5922c5871418727efbf6f1d9c07ff22663) | [Owner](../operations/stock-firmware.md) |
| FocalTech touch programming and display resume | [57e2716](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/57e2716f4ef6d344d8819e7a491c433c6adba753) · [dfe9fd0](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/dfe9fd0714bde31df8e3b203cfd768e3479649a6) | [Owner](../memory/kernel-frameworks.md) |
| USB gadget proxy recovery | [af47788](https://github.com/PocoF3Releases/frameworks_base/commit/af47788aff4428658fdd24054492250c0ad4bf34) by way of Evolution X | [Owner](../evidence/upstream-prs-20261222.md) |
| USB service configfs recovery | [0fccf8c](https://github.com/PocoF3Releases/vendor_qcom_opensource_usb/commit/0fccf8c19fbedc597a079de76b21b75425ed9f52) | [Owner](../memory/kernel-frameworks.md) |
| Wi-Fi download speed | [ae76f2d](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/ae76f2dd2ecb4ef20277bf091808512311fb75bb) · [a2bb18c](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/a2bb18c10c0664c05ebd0090a256b6fb9be0262c) | [Owner](../evidence/wifi-speed-20261223.md) |
| Stock brightness range, DC dimming, display choices | [7afea09](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/7afea091e081301728f2a553f3d3cac1b0c299d1) · [f5fb4cc](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/f5fb4cca2f00df156603edeaac0d8fca12f3855a) · [9fe1681](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/9fe16814290063452214de174fd3e83912db81d1) | [Owner](../evidence/device-recheck-20261224.md) |
| Display protections, thermal profiles, power-off alarm | [766c2d2](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/766c2d2e6519d7f060a91419cfd8d6dcb38181ce) · [b4bbedb](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/b4bbedbe3d95c2000f869a8b203fff1cf6dfc9cd) · [e371910](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/e3719100d139f88b9b3a5e05c3e939c675703f30) | [Owner](../evidence/user-controls-20261224.md) |
| Touch rate meter and switch text | [3e35b2a](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/3e35b2ae41043060c8cf68da21adcdff84881d60) | [Owner](../evidence/touch-rate-20261224.md) |
| Enhanced native recovery and integration series | [3e7d111](https://github.com/PocoF3Releases/android_bootable_recovery/commit/3e7d11112a5825d2f16b2274340dbf5ed41af6bd) · [0667a9a](https://github.com/PocoF3Releases/android_bootable_recovery/commit/0667a9aaafef21885ef2c12a3cab3533e7b04571) · [23c2a2d](https://github.com/PocoF3Releases/android_bootable_recovery/commit/23c2a2d9363d74e344858dd2b9921f91ec726492) · [cfa42e6](https://github.com/PocoF3Releases/android_bootable_recovery/commit/cfa42e643ae0ecab6ab00c81c9a510cbd8d53c28) | [Owner](../operations/framework-manifest.md#recovery-overlay) |

When a tip changes, verify any updated anchor against its owning branch and
describe the retained behavior. Preserve a dated check's actual source and
artifact identity. Keep translation-only commits separate from feature mapping.
