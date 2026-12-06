# Alioth stock firmware reference

The December 6 inventory checked the existing DumprX workspace in `~/miui`.
Its `input/` and `out/` are Git-ignored. Use local artifact identities
for comparison and keep raw proprietary files in the private extraction.
[Artifact workflow](alioth-reverse-engineering.md).

## Stock provenance

![Stock extraction map](../.github/assets/stock-firmware.svg)

The input A/B OTA identifies Alioth Global HyperOS
`OS1.0.5.0.TKHMIXM`, embedded build `V816.0.5.0.TKHMIXM` and SDK 33.
The extracted framework partitions show Android 13 and the shared `missi`
device name. The Alioth vendor and ODM properties report SDK 30. The dump
contains vendor/ODM, system/system_ext, product/mi_ext, boot/vendor_boot,
modem, and DTBO artifacts. The Alioth DTB is one of 29 DTBO entries.

| Need | Stock starting point under `~/miui/out` |
| --- | --- |
| Service and interface names | `vendor/etc/init`, VINTF and the corresponding binaries in `vendor/bin/hw` |
| Dolby and MiSound effect definitions | `vendor/etc/audio_effects.xml` and the vendor `soundfx` directories |
| Stock user controls | `product/app/MiSound` and relevant framework/app archives |
| Touch and display ABI | `vendor/lib64/hw`, the Alioth DTBO and current kernel consumers |
| Haptics and calibration | `vendor/firmware`, `vendor/etc` and `vendor/lib/rfsa/adsp` |

## Verified cross-layer comparisons

- The TouchFeature HIDL service and arm64 implementation match the common EvoX
  vendor prebuilts byte for byte. The implementation build ID is
  `527604ff8ccd39a128d349f18bca9b9a`. XiaomiParts uses the HIDL interface and
  the active kernel owns touch mode programming and resume behavior.
  [Device UX](../memory/xiaomiparts-device-ux.md).
- The stock and EvoX configs register MiSound, DAP and game DAP consistently.
  The headphone DSP data matches. The stock 32-bit `libmisoundfx.so` is
  50,636 bytes, while the EvoX counterpart is 54,732 bytes with the worker
  and headphone calibration-replay changes. Track the service, effect,
  configuration and binary separately when testing runtime routing.
  [Audio](../memory/dolby-audio.md).
- The two AW8697 firmware banks and `libaachaptics.so` match the active
  Alioth vendor copies byte for byte. EvoX also packages derived primitive
  waveforms through its extraction fixups. Validate physical effects separately.
  [Haptics](../memory/haptics.md).

Read the product selection and active call path before using a stock blob or
configuration as evidence for current behavior. Keep source and device evidence
bound to the particular build being discussed.
