# Retained implementation commits

Use these anchors to find active implementations. The December 6 check verified
each linked commit as an ancestor of the relevant published branch tip.
The [source ledger](repositories.yaml) owns exact heads, and
[validation](validation.md) owns build and device acceptance. Archived IDs remain
available in the [superseded index](../evidence/implementation-links-superseded-20261206.md).

| Feature | Retained source commits | Technical or evidence owner |
| --- | --- | --- |
| XiaomiParts Kotlin and Compose | [cfa6d4e](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/cfa6d4e072cdf51cc96168c60a56b7ccef851c6a) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Touch restore, refresh defaults and Clear Speaker lifecycle | [8d58dc8](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/8d58dc807d0eeeb7e3c0363ffa3474639172b7a6) · [f7f4efc](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/f7f4efc1fa19b885d2d7d81c4b28f1abc4f9717a) · [d412e34](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/d412e34fe7a2d21e08d0b3df11dd2db69037dad7) | [Owner](../memory/xiaomiparts-device-ux.md) |
| Per-app profile signer and visible package identity | [e5084cf](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/e5084cff8da2a2e603a8b1757a0374c360af1d10) · [2087f94](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/2087f946fd2a91e5a7fde5e3809285712fac9f63) · [963f8c9](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/963f8c9850e788e20c671a6a00ed159890810dd9) | [Owner](../evidence/daybreak-20261205.md#rom-device-check-december-6-rebuild) |
| Parts host test coverage | [8582cc4](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/8582cc4ef2fabd2227866ce92cb1c4dd383e93ba) · [594bcac](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/594bcac9548f02cc24bc9b40c6c042e181bedf6a) | [Owner](validation.md#v-parts) |
| MiSound headset choices and product calibration | [db3022b](https://github.com/PocoF3Releases/device_xiaomi_alioth/commit/db3022bd87920e75b0ded5c04fce7e4b16818fc1) | [Owner](../operations/stock-firmware.md) |
| MiSound native headphone route and calibration catalogues | [d371376](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/d371376fc470dc8057e5fa398ca8a5f08f7b35cb) · [1a0ccb5](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/1a0ccb59b968682fb354abe67358c363037dbabf) · [6d5a4d3](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/6d5a4d3ea50b6f60b22985b9c8daa80b9405fc55) · [bc6b180](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/bc6b1805f0969a8fd78975d5cd5dd4bad3773df4) | [Owner](../memory/dolby-audio.md) |
| MiSound worker and calibration replay binary | [08e0852](https://github.com/PocoF3Releases/vendor_xiaomi_sm8250-common/commit/08e08525c28b86261a2dc803f073c48af18edd43) · [a6afb91](https://github.com/PocoF3Releases/vendor_xiaomi_sm8250-common/commit/a6afb9149c025cfb5d6e8f52d2268f2503e11345) | [Owner](../operations/stock-firmware.md) |
| Dolby native DAP, game route and restore policy | [265bb83](https://github.com/PocoF3Releases/hardware_xiaomi/commit/265bb831d43924155264f166adc285fe8bff81ad) · [45b913e](https://github.com/PocoF3Releases/hardware_xiaomi/commit/45b913ed4df6c08935e5f5ad8a065044844f7cdb) · [51750d2](https://github.com/PocoF3Releases/hardware_xiaomi/commit/51750d270eb264401d0f1ad73e0f6515720f4d1e) · [9754d6e](https://github.com/PocoF3Releases/hardware_xiaomi/commit/9754d6eef26ceb8a7ccf339990cd3c559736308b) | [Owner](../memory/dolby-audio.md) |
| Dolby boot handling | [d694ca9](https://github.com/PocoF3Releases/hardware_xiaomi/commit/d694ca98fccbb1976cfdbbdebc31b4020a052050) | [Owner](../evidence/daybreak-20261205.md#rom-device-check-december-6-rebuild) |
| AudioFlinger DAP and MiSound ownership | [0e83af9](https://github.com/PocoF3Releases/frameworks_av/commit/0e83af922c563a16b4e812a673af56c893292944) | [Owner](../memory/dolby-audio.md) |
| DSP media volume route recovery | [61f16bf](https://github.com/PocoF3Releases/hardware_xiaomi/commit/61f16bffc1e239a08468ea06bd72a5171bfb665c) · [9b4aaed](https://github.com/PocoF3Releases/hardware_xiaomi/commit/9b4aaed22ec0f3ca886468ddf6f84c56499d828a) | [Owner](../memory/dolby-audio.md) |
| Fingerprint lifecycle | [8be018d](https://github.com/PocoF3Releases/hardware_xiaomi/commit/8be018d9a4195acebc043cbf67256947d0e71fa8) · [d32b96b](https://github.com/PocoF3Releases/hardware_xiaomi/commit/d32b96bbb7fcd5cb185b4a66a9c600b24beb48d2) | [Owner](../memory/xiaomiparts-device-ux.md) |
| AW8697 Alioth integration | [1dad0bd](https://github.com/PocoF3Releases/device_xiaomi_alioth/commit/1dad0bd3c2f9cdac4d44ded9d8cd32e50f99ed16) | [Owner](../memory/haptics.md) |
| Stock-backed vendor haptic data | [c16eb26](https://github.com/PocoF3Releases/vendor_xiaomi_alioth/commit/c16eb26291a69c271de2092978c491e7e18744ac) | [Owner](../operations/stock-firmware.md) |
| FocalTech touch programming and display resume | [e85874a](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/e85874aa8437b345548e0b68c624e692f66f76d6) · [1a1114a](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/1a1114a3eccbe49528186a6b974e6534d0ba90ad) | [Owner](../memory/kernel-frameworks.md) |
| USB gadget proxy recovery | [863c8d8](https://github.com/PocoF3Releases/frameworks_base/commit/863c8d8e964b33b7bcf6c18e91b96c9b2fa342c1) | [Owner](../memory/kernel-frameworks.md) |
| USB service configfs recovery | [81b738a](https://github.com/PocoF3Releases/vendor_qcom_opensource_usb/commit/81b738a7fc5ddba0d63f7f882023f7c400b18f83) | [Owner](../memory/kernel-frameworks.md) |
| Enhanced native recovery and integration series | [aff84f9](https://github.com/PocoF3Releases/android_bootable_recovery/commit/aff84f930d20fb0dd3e5aa776b07cae7ba6783a0) · [c294fa4](https://github.com/PocoF3Releases/android_bootable_recovery/commit/c294fa41769256d3c5172f10560094a12c67e13f) | [Owner](../operations/framework-manifest.md#recovery-overlay) |

When a tip changes, verify any updated anchor against its owning branch and
describe the retained behavior. Preserve a dated check's actual source and
artifact identity. Keep translation-only commits separate from feature mapping.
