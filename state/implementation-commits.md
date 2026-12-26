# Retained implementation commits

Use these links to find the current code. On December 25, after the move to QPR2, each commit was opened
and is part of the published `aosp-17` branch.
The [source ledger](repositories.yaml) owns exact heads, and
[validation](validation.md) owns build and device acceptance. Archived IDs remain
available in the [superseded index](../evidence/implementation-links-superseded-20261206.md).

| Feature | Retained source commits | Technical or evidence owner |
| --- | --- | --- |
| XiaomiParts Kotlin and Compose | [ab4b64e](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/ab4b64e34ed179f34ac2d2ae04c5a2e4e8202458) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Settings restored at boot | [ac113d1](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/ac113d190837b5d57fa1860a54a8cf3f97549d64) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Touch tuning per app | [e5d9558](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/e5d955870d212beeae311167ce07be9f7cb0b060) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Refresh rate per app and tile | [8232a5a](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/8232a5a8ece87d79c70b99af32375686f5cf1128) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Speaker cleaning | [41f701f](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/41f701fa8ac40e544c9beb8d1057ec4bbb4c465b) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Per-app settings bound to the signer of the app | [0ce4fe6](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/0ce4fe64d59daa7d8201366fdfdf3185920fe5f5) | [Owner](../evidence/daybreak-20261205.md#rom-device-check-december-6-rebuild) |
| Parts host tests | [7ad2cec](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/7ad2cec5a7d0d80ca8c12315ee4e246bef656c4d) | [Owner](validation.md#v-parts) |
| MiSound headset choices and product calibration | [a2ac3c8](https://github.com/PocoF3Releases/device_xiaomi_alioth/commit/a2ac3c860e99da6dbe92bcabb226387a7a46ad7b) | [Owner](../operations/stock-firmware.md) |
| MiSound effect, calibration worker and controls | [9168c3d](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/9168c3d964b57a68e5449a40c0eb809e83e4dfd5) · [4d28b25](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/4d28b255ea5a137543f0be2baeeea069da7788b1) | [Owner](../memory/dolby-audio.md) |
| Patched MiSound effect file | [37b24be](https://github.com/PocoF3Releases/vendor_xiaomi_sm8250-common/commit/37b24bebe536d724725fd819a25c02e22d694c86) | [Owner](../operations/stock-firmware.md) |
| Dolby effect control and start at boot | [e5b5161](https://github.com/PocoF3Releases/hardware_xiaomi/commit/e5b5161e87ba1d3786cebf32367dea06ea2f6d44) | [Owner](../memory/dolby-audio.md) |
| Dolby game audio | [a25ba6e](https://github.com/PocoF3Releases/hardware_xiaomi/commit/a25ba6e9e0e97b90ce574dc1bf22ecda8eeaedd3) | [Owner](../memory/dolby-audio.md) |
| AudioFlinger: Dolby (DAP) ownership, MiSound across output changes | [365a8e3](https://github.com/PocoF3Releases/frameworks_av/commit/365a8e323e1489db7366319590bb00ee8a0dbf02) · [62dd3b1](https://github.com/PocoF3Releases/frameworks_av/commit/62dd3b13752e09111404a6f00fe0f9a5b165dee1) | [Owner](../memory/dolby-audio.md) |
| DSP media volume after restarts and output changes | [cf71140](https://github.com/PocoF3Releases/hardware_xiaomi/commit/cf71140849481f03bf9cba05cbb1e73066531fff) · [347f632](https://github.com/PocoF3Releases/hardware_xiaomi/commit/347f6320c04ce9e69610fa39df2a641ee3bf25df) | [Owner](../memory/dolby-audio.md) |
| Fingerprint lifecycle | [02e4469](https://github.com/PocoF3Releases/hardware_xiaomi/commit/02e4469f155cd7821c43aa63da8f9476259be634) · [e87c0dd](https://github.com/PocoF3Releases/hardware_xiaomi/commit/e87c0ddbccc7d0940c14232d1239f09f0593505a) | [Owner](../evidence/hal-regressions-20261024.md) |
| AW8697 Alioth integration | [1ba6203](https://github.com/PocoF3Releases/device_xiaomi_alioth/commit/1ba6203d1819281b25083d0a5b02385f5c862b20) | [Owner](../memory/haptics.md) |
| Stock-backed vendor haptic data | [dd6f2a5](https://github.com/PocoF3Releases/vendor_xiaomi_alioth/commit/dd6f2a5922c5871418727efbf6f1d9c07ff22663) | [Owner](../operations/stock-firmware.md) |
| FocalTech touch programming and display resume | [430e774](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/430e774feae31c3b4c671942b588132897776159) · [db0bd1e](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/db0bd1e5478808d4c829e63bf9ab4f0613ae88c7) | [Owner](../memory/kernel-frameworks.md) |
| USB gadget proxy recovery | [7030f37](https://github.com/Evolution-X/frameworks_base/commit/7030f37168dbf2dde6064c702b948e7a97b6dfdf) in Evolution X | [Owner](../evidence/upstream-prs-20261222.md) |
| USB service configfs recovery | [0fccf8c](https://github.com/PocoF3Releases/vendor_qcom_opensource_usb/commit/0fccf8c19fbedc597a079de76b21b75425ed9f52) | [Owner](../memory/kernel-frameworks.md) |
| Wi-Fi download speed | [2ec89d5](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/2ec89d5a49be1669b95da8457a2d3cc8d12ce167) · [0a3741f](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/0a3741f01fffaa93fb0e24e3a7a37ba4a3f3fb54) | [Owner](../evidence/wifi-speed-20261223.md) |
| Stock brightness range and the switches of the driver; DC dimming | [455f138](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/455f138b699869c84bd5460122ea2530ee58e7c2) · [22c48e7](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/22c48e7b8e11eaef5cf86300c9630835c6307ab5) | [Owner](../evidence/device-recheck-20261224.md) |
| Display protections, thermal profiles, power-off alarm | [f591224](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/f59122495cd0eacdcc6bcfa08a4db107899e74b5) · [75475bb](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/75475bbd6edff7bc83c8bf9238e4260a27eac313) · [1b0a82c](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/1b0a82ccb363e7024df07b3eac2b4a9f5bc4877c) | [Owner](../evidence/user-controls-20261224.md) |
| Automatic thermal profiles | [38164e5](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/38164e5d123f963ed9e7d97a892a6ab70701961b) | [Owner](../evidence/automatic-profiles-20261224.md) |
| Recovery patch series and its QPR2 update | [1b101b7](https://github.com/PocoF3Releases/android_bootable_recovery/commit/1b101b7fae550112203f7a1713f2d90f0c5e14ed) | [Owner](../operations/framework-manifest.md#recovery-overlay) |

When a tip changes, verify any updated anchor against its owning branch and
describe the retained behavior. Preserve a dated check's actual source and
artifact identity. Keep translation-only commits separate from feature mapping.
