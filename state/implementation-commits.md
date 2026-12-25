# Retained implementation commits

Use these links to find the current code. On December 25, after the move to QPR2, each commit was opened
and is part of the published `aosp-17` branch.
The [source ledger](repositories.yaml) owns exact heads, and
[validation](validation.md) owns build and device acceptance. Archived IDs remain
available in the [superseded index](../evidence/implementation-links-superseded-20261206.md).

| Feature | Retained source commits | Technical or evidence owner |
| --- | --- | --- |
| XiaomiParts Kotlin and Compose | [6641e74](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/6641e744e6d2a1b266f80d4c674c4827b90df8ef) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Settings restored at boot | [6924585](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/69245856764f4bd0ae536bcb1aecff1bc425fa77) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Touch tuning per app | [ec41269](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/ec4126940eda7cc7f2c938a0b103518d7985e57b) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Refresh rate per app and tile | [bf746f8](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/bf746f8b5111cd6d3222b3b51dd2363dd3eb1d81) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Speaker cleaning | [8066f2a](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/8066f2a8ac7c329d343e2227f3606731c9a62eb4) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Per-app settings bound to the signer of the app | [f351c2e](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/f351c2e97619dd5c5429bf69567afc83c5b912ec) | [Owner](../evidence/daybreak-20261205.md#rom-device-check-december-6-rebuild) |
| Parts host tests | [af1639d](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/af1639d427053851ecb61c896000f309571f9666) | [Owner](validation.md#v-parts) |
| MiSound headset choices and product calibration | [a2ac3c8](https://github.com/PocoF3Releases/device_xiaomi_alioth/commit/a2ac3c860e99da6dbe92bcabb226387a7a46ad7b) | [Owner](../operations/stock-firmware.md) |
| MiSound effect, calibration worker and controls | [9168c3d](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/9168c3d964b57a68e5449a40c0eb809e83e4dfd5) · [1941f41](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/1941f4102bc9b04cbaceae626bf708e090fca069) | [Owner](../memory/dolby-audio.md) |
| Patched MiSound effect file | [37b24be](https://github.com/PocoF3Releases/vendor_xiaomi_sm8250-common/commit/37b24bebe536d724725fd819a25c02e22d694c86) | [Owner](../operations/stock-firmware.md) |
| Dolby effect control and start at boot | [e5b5161](https://github.com/PocoF3Releases/hardware_xiaomi/commit/e5b5161e87ba1d3786cebf32367dea06ea2f6d44) | [Owner](../memory/dolby-audio.md) |
| Dolby game audio | [aa02f92](https://github.com/PocoF3Releases/hardware_xiaomi/commit/aa02f922af2992131fdf5ccc3717649ab6c29765) | [Owner](../memory/dolby-audio.md) |
| AudioFlinger: Dolby (DAP) ownership, MiSound across output changes | [522d1d9](https://github.com/PocoF3Releases/frameworks_av/commit/522d1d9b7d6ebd4133c63e317bec41c286cbce0c) · [8e13c84](https://github.com/PocoF3Releases/frameworks_av/commit/8e13c84786f41ae7ead5cbf6f7060ef6480c7c29) | [Owner](../memory/dolby-audio.md) |
| DSP media volume after restarts and output changes | [44bb960](https://github.com/PocoF3Releases/hardware_xiaomi/commit/44bb96061b6816546ba0b90aac672d924e391dbe) · [5d3e46b](https://github.com/PocoF3Releases/hardware_xiaomi/commit/5d3e46b06ce4c9635d96ed73e8028d74064cccf5) | [Owner](../memory/dolby-audio.md) |
| Fingerprint lifecycle | [9815fd1](https://github.com/PocoF3Releases/hardware_xiaomi/commit/9815fd1df0b2c60928c42a6f2a7d2778e2e11545) · [e87c0dd](https://github.com/PocoF3Releases/hardware_xiaomi/commit/e87c0ddbccc7d0940c14232d1239f09f0593505a) | [Owner](../evidence/hal-regressions-20261024.md) |
| AW8697 Alioth integration | [1ba6203](https://github.com/PocoF3Releases/device_xiaomi_alioth/commit/1ba6203d1819281b25083d0a5b02385f5c862b20) | [Owner](../memory/haptics.md) |
| Stock-backed vendor haptic data | [dd6f2a5](https://github.com/PocoF3Releases/vendor_xiaomi_alioth/commit/dd6f2a5922c5871418727efbf6f1d9c07ff22663) | [Owner](../operations/stock-firmware.md) |
| FocalTech touch programming and display resume | [430e774](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/430e774feae31c3b4c671942b588132897776159) · [db0bd1e](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/db0bd1e5478808d4c829e63bf9ab4f0613ae88c7) | [Owner](../memory/kernel-frameworks.md) |
| USB gadget proxy recovery | [b617570](https://github.com/PocoF3Releases/frameworks_base/commit/b617570c145659d9c56988b2b1dc5da7e1733662) by way of Evolution X | [Owner](../evidence/upstream-prs-20261222.md) |
| USB service configfs recovery | [0fccf8c](https://github.com/PocoF3Releases/vendor_qcom_opensource_usb/commit/0fccf8c19fbedc597a079de76b21b75425ed9f52) | [Owner](../memory/kernel-frameworks.md) |
| Wi-Fi download speed | [2ec89d5](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/2ec89d5a49be1669b95da8457a2d3cc8d12ce167) · [0a3741f](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/0a3741f01fffaa93fb0e24e3a7a37ba4a3f3fb54) | [Owner](../evidence/wifi-speed-20261223.md) |
| Stock brightness range and the switches of the driver; DC dimming | [455f138](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/455f138b699869c84bd5460122ea2530ee58e7c2) · [22c48e7](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/22c48e7b8e11eaef5cf86300c9630835c6307ab5) | [Owner](../evidence/device-recheck-20261224.md) |
| Display protections, thermal profiles, power-off alarm | [17553ef](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/17553ef9f66abd2debff9806c1707000f31c747e) · [843bdd2](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/843bdd2b1a63331d8099bda7ae6409057385af18) · [556a8df](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/556a8df6059516d318215985ffb60013ae0b3185) | [Owner](../evidence/user-controls-20261224.md) |
| Automatic thermal profiles | [4aff8b3](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/4aff8b3889abcf0f05fbd7a112f421bc66e51b9b) | [Owner](../evidence/automatic-profiles-20261224.md) |
| Recovery patch series and its QPR2 update | [c6bf198](https://github.com/PocoF3Releases/android_bootable_recovery/commit/c6bf198183d928858886bad3f5245dc083518e83) · [0b5fc31](https://github.com/PocoF3Releases/android_bootable_recovery/commit/0b5fc31cfbabbb8029b15fef78ad5485fdfe6573) | [Owner](../operations/framework-manifest.md#recovery-overlay) |

When a tip changes, verify any updated anchor against its owning branch and
describe the retained behavior. Preserve a dated check's actual source and
artifact identity. Keep translation-only commits separate from feature mapping.
