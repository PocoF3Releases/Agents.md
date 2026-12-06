# Maintained repository audit — December 6, 2026

Scope: the 21 selected repository refs in the [source ledger](../state/repositories.yaml),
including the workhub, organization profile, reference snapshot, and standalone
indexer. All selected remote refs matched. All 34 [implementation anchors](../state/implementation-commits.md)
were ancestors of their owning published branches. The 17 Android components
matched the expected local HEADs, with five local recovery commits across four
components. The [organization profile](https://github.com/PocoF3Releases/.github/blob/main/profile/README.md)
lists all 16 manual ROM source selections and routes enhanced recovery separately.
The workhub revision at the start of the audit was `7d5e07d`.

## Fork changes

Counts compare each published fork with its primary upstream at the time of the
audit. Fork-side counts include retained imports and backports. Standalone
camera repositories have their own histories.

| Android source | Fork-side | Incoming | Retained work reviewed |
| --- | ---: | ---: | --- |
| `device/xiaomi/alioth` | 22 | 0 | Product overlays, MiSound calibration, AW8697 selection, health and proximity |
| `device/xiaomi/sm8250-common` | 178 | 0 | XiaomiParts, touch and refresh profiles, init, SELinux and audio contracts |
| `vendor/xiaomi/alioth` | 8 | 0 | Stock-based camera, audio, haptic firmware, sensors and init data |
| `vendor/xiaomi/sm8250-common` | 25 | 0 | MiSound worker and calibration replay, vendor init and packaging |
| `kernel/xiaomi/sm8250` | 384 | 0 | Redline, touch/display resume and board drivers. Primary LineageOS base `cc6eef7535ac` |
| `hardware/xiaomi` | 64 | 0 | Standalone Dolby/DSP, fingerprint and AW8697 services |
| `device/xiaomi/camera` | Standalone | — | Finalized product adaptation and camera compatibility |
| `vendor/xiaomi/camera` | Standalone | — | Accepted MiuiCamera prebuilt matched its recorded size and SHA-256 |
| `frameworks/base` | 6 | 7 | USB proxy reconnect, framework API fixtures, thermal listeners, torch recovery, camera inputs and window-manager listener permissions |
| `frameworks/av` | 4 | 0 | DAP/MiSound ownership, effect reply handling, recording metadata and media parsing |
| `hardware/interfaces` | 2 | 0 | Legacy audio output callback and HIDL effect compatibility |
| `hardware/qcom-caf/sm8250/display` | 2 | 0 | DisplayConfig 1.9/2.0 and legacy gralloc handling |
| `hardware/qcom-caf/sm8250/audio` | 1 | 0 | Health AIDL selection and battery-listener lifetime |
| `hardware/qcom-caf/sm8250/media` | 1 | 0 | C2D surfaces and GPU mapping lifetime |
| `vendor/qcom/opensource/usb` | 1 | 0 | Configfs ownership and gadget reset recovery |
| `external/tinycompress` | 1 | 0 | Blocking capture termination and partial-buffer handling |
| `bootable/recovery` | 7 | 0 | Alioth integration series, decrypted storage installation and touch/DRM handling |

## Framework update candidate

Published `frameworks/base:cnb` was `c15982774ec8`; the primary [Evolution X tip](https://github.com/Evolution-X/frameworks_base/commit/ae3e2da0cbce1c12b9fc61a87eb52c2d1b661900)
was `ae3e2da0cbce`, with common ancestor `9d392caa878b`. The seven incoming
commits cover freeform windows, DynamicBar, transition state, charging pulse,
notification icon reuse, theme callbacks, and protected boot-animation style
broadcasts. The cumulative path sets were disjoint and `git merge-tree --write-tree`
completed successfully. The refresh should retain the six fork-side patches and
reapply the local Keystore2 recovery overlay, then rerun affected framework tests
and the recovery preflight. [Rebase workflow](../operations/fork-rebase.md).

## Host and artifact checks

| Check | Result and scope |
| --- | --- |
| Recovery integration | All 31 patches across 30 projects reported zero pending. The 17 component worktrees were clean after inspection. |
| Redline defconfig | `scripts/update_defconfig --check -j 4 alioth` reproduced the committed config with Android Clang `r563880c`. |
| XiaomiParts and Dolby | Compiled the Blueprint-listed Kotlin sources with the checkout compiler and ran the six JUnit classes on the host. All 22 Parts and 7 Dolby tests passed. The Parts host signer fake accepts all packages. |
| Stock and existing ROM output | Both AW8697 banks matched byte for byte across stock, the vendor checkout, and the existing output. The output includes the AW8697 service, init script and `IVibrator/default` declaration, both DisplayConfig versions, the Qualcomm USB gadget service, the Parts/Dolby APKs, and `vendor_boot.img`. |
| MiSound and Dolby | The existing output and stock dumps declare the same MiSound and DAP effect UUIDs. MiSound is a 32-bit vendor effect in both; the local library is the maintained variant. |
| Reference search | Both historical index caches were ready. Bounded AudioFlinger and BPSNode queries worked, and the consumer check verified 127 bundle parts. |
| Standalone indexer | All 91 tests passed. Existing local documentation edits in the indexer and reference snapshot were preserved. |

The fork checker now distinguishes complete comparisons, verified upstream
lag, and incomplete checks. The complete run reported 15 primary comparisons,
one behind, zero incomplete and two standalone. A missing or mistyped path
exits with status `2`. The focused tests cover both primary failure and optional
older-branch results.

The Parts signer-binding path is a candidate for additional test coverage. Keep
the host tests for display and profile behavior and add a separate assertion for
an installed package whose signer differs from the saved binding.

Current run evidence is source-checked and host-tested. Installed behavior and
artifact identity are recorded separately in the [December 6 ROM check](daybreak-20261205.md#rom-device-check-december-6-rebuild)
and the [validation register](../state/validation.md).
