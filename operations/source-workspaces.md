# Alioth source workspaces

Use this map to find the source owner and verify the effective Android Repo
checkout. The [source ledger](../state/repositories.yaml) owns exact refs.
The [validation register](../state/validation.md) owns dated acceptance.

## Android 17 checkout

![Android source layout](../.github/assets/source-workspaces.svg)

On December 24 all 21 build sources matched the ledger, apart from the local recovery
commits it lists. The base EvoX manifest was at
`201768fd6815932e6cbbf401733359b3c0291e47`. The live checkout also has manually selected product,
vendor, kernel, and Xiaomi HAL projects and branch overrides. Read each actual
Git top-level, HEAD, remote, and local edits before relying on the effective
selection. Follow the [manifest workflow](framework-manifest.md) for setup.

| Layer | Source owner |
| --- | --- |
| Alioth product and device overlays | `device/xiaomi/alioth` |
| Shared Kona build, policy and XiaomiParts | `device/xiaomi/sm8250-common` |
| Board firmware, calibration and prebuilts | `vendor/xiaomi/alioth` and `vendor/xiaomi/sm8250-common` |
| Redline kernel and board drivers | `kernel/xiaomi/sm8250` |
| Xiaomi interfaces, Dolby and hardware services | Standalone `hardware/xiaomi` |
| Framework services and effects | `frameworks/base` and `frameworks/av` |
| HAL interfaces, audio, media and display | `hardware/interfaces` and the SM8250 Qualcomm HALs |
| USB and compressed capture | `vendor/qcom/opensource/usb` and `external/tinycompress` |
| Optional enhanced recovery | `bootable/recovery` and the local integration series |
| Finalized MiuiCamera | `device/xiaomi/camera` and required GitLab prebuilts at `vendor/xiaomi/camera` |

The product begins in Alioth's `lineage_alioth.mk` and `device.mk`, inherits
`device/xiaomi/sm8250-common/kona.mk`, and selects `alioth_defconfig`.
The common board config places recovery resources in `vendor_boot`.
The enhanced recovery preflight reported zero pending patches across
31 target projects and 32 patches on December 19. The December 6 device record scopes the
installed rebuild separately. [Device evidence](../evidence/daybreak-20261205.md#rom-device-check-december-6-rebuild).

## Reference and extraction checkouts

- `~/references_code` holds partial Android T and historical Qualcomm SM8250
  source views and the ready indexes. Use both trees for historical search and
  the live checkout for the actual Android 17 contract.
  [Search workflow](repoindex.md).
- The indexer is developed in [johnmart19/repoindex](https://github.com/johnmart19/repoindex). The copy in
  `~/references_code/tools/repoindex` works with the checked-in bundles.
- `~/miui` is the DumprX checkout. Git-ignored `input/` contains stock
  firmware and `out/` contains its extracted artifacts. Use the exact stock
  ABI, config, or binary in scoped comparisons.
  [Stock artifact map](stock-firmware.md).

Project forks publish to [PocoF3Releases](https://github.com/PocoF3Releases).
The source ledger records the camera prebuilt exception and standalone
tool upstream.
