# Validation register

## V-HAPTICS

**2026-11-05 — installed HAL:** 15 VTS checks and 20 callback sequences pass,
enforcing; eight artifacts match the build. Immediate tick fallback build-tested,
not installed. Scale-zero/calibration/feel and RichTap/PWLE limits remain.
[Record](../evidence/haptics/2026-11-05.md) ·
[Nov 2 temporary tests](../evidence/haptics/2026-11-02.md).

## V-AC4

**2026-09-24 — device-tested and user-confirmed.** Non-root A17 user build;
explicit `OMX.dolby.ac4.decoder`, official 32-second stereo/48 kHz sample:
800 inputs, 800 output buffers, **6144000 PCM bytes**, 5970795 nonzero,
EOS/PASS, `audio/raw`, two channels, pcm-encoding=2. Diagnostic silent; user confirmed sound in an unidentified player.
Opt-in/both-ABI syntax pass; other streams, multichannel/offload, apps and Dolby
processing unverified.
[Diagnostic](../evidence/ac4/README.md) · [ABI history](../memory/dolby-audio.md).

## V-PARTS

**2026-11-12:** [source/host/module and temporary phone review](../evidence/parts-full-review-20261112.md)
passes within its native/profile/MiSound/focus scope; originals restored,
translations separate. [Installed release smoke](../evidence/release-smoke-20261112.md)
adds scoped acceptance, not physical-headset/acoustic certification.

## V-UI

**2026-11-12 — temporarily device checked.** Seven Parts screens and representative
dialogs, RTL, font1.3 and landscape reviewed against current Settings. Title/Info
separation and downward RTL expansion verified. [Source/artifact and limits](../evidence/parts-full-review-20261112.md).
Earlier view-only revisions are historical; [current Compose guidance](../memory/xiaomiparts-device-ux.md).

## V-TOUCH

**September 28 — recorded source/host checks.** Supported touch controls,
translations, hardware-write/lifecycle guards and blob/kernel inspection passed
scoped checks; not full A17 UI acceptance. [Scope](../memory/xiaomiparts-device-ux.md).

## V-PROXIMITY

**Recorded temporary device test; user-confirmed call behavior.** MIUS timeout fix
returned 0/5 cm near/far events. Production uses extraction/blob integration without
root; other call apps/devices are unverified. [Owner](../memory/xiaomiparts-device-ux.md#alioth-ultrasound-proximity).

## V-CAMERA

**2026-09-23 — device tests and host packaging; finalized September 24.**
[Camera](../memory/miuicamera.md) owns accepted APK identity and limitations.
Apktool 3.0.3 and 16 KiB zipalign check passed. Temporary APK mount matched hash;
no ROM build/flash, settings restored, installed CHI hash unchanged.

| Clip suffix | Mode | Output |
| --- | --- | --- |
| 172458 | Main 4K30 | 3840×2160, ~30.03 fps |
| 172540 | Main 4K60 | 3840×2160, ~60.04 fps |
| 172705 | Ultrawide 1080p30 | 1920×1080, ~30.05 fps |
| 173205 | Ultrawide → 4K30 guard | 3840×2160, ~30.03 fps |
| 173302 | Ultrawide UI 1080p60 | 1920×1080, ~30.05 fps; not true 60fps |
| 173400 | Final APK 4K60 | 3840×2160, ~60.04 fps |

Clips are `VID_20260923_*`; decode passed. Final transitions restored 1x;
inspected frames lacked stripes, with no new Java/native or DSX10/MNDS failure.
Earlier CHIEISV3 logging remained. Short clips do not prove long-run thermals
or all features.

## V-NFC

**2026-09-22 — recorded build/device validation.** SNxxx queue fix the recorded candidate
removed the repeated bad-message loop from new boot/camera captures (earlier
capture ~183784 matches). Not all NFC transactions/HALs. [Record](../memory/kernel-frameworks.md).

## V-BOOT

**2026-09-23 — historical read-only boot observation.** Kernel
`4.19.325-cip136-st20-perf-g10f8a106de65`, user build, enforcing, Magisk,
boot complete. Captured WiGig errors 53→0, invalid ASoC routes 4→0,
LHBM reads 2→0, Cirrus PDN 2→2. These are capture counts, not matched-duration
benchmarks. WIL6210/DMABUF_SYSFS_STATS/FUSE_BPF disabled; no captured fatal
crash/ANR/restarting service. Old ultrasound issue is superseded by V-PROXIMITY;
latest haptics kernel identity is in V-HAPTICS. [Full scope](../memory/kernel-frameworks.md).

## V-MEMINFO

**2026-09-24 — user-confirmed symptom resolution.** Optional DMA-BUF iterator
log spam resolved at recorded the recorded candidate. No missing kernel accounting backend
was added. The correction is provided by an upstream dependency; it is not a maintained fork.
[Classification](releases.md).

## V-DOLBY

[Nov 12](../evidence/dolby-voip-reentry-20261112.md): host239/module,
28VoIP/4MIC, media, Off/On/restarts pass; settings/originals restored.
ACK/quiet/mode-query fixes; no general speedup proven.
[Parts/native](../evidence/alioth-audio-features-20261112.md). Headphone/acoustic/DSP/
ROM acceptance unverified; translations separate.

## V-PLATFORM

[Crypto/library acceptance and limits](../evidence/kernel-crypto-lib-recheck-20261026.md):
27 fixes preserved; QRNG repair passes Image/host/phone checks. Nine reviewed sparse
reports remain visible. Original boot restored.

## V-RELEASE

[Ledger](releases.md): publication status.
[November12](../evidence/release-smoke-20261112.md): ZIP hash and scoped installed
checks pass; full source manifest and physical endpoints remain uncertified.

## V-INDEX

**Historical September 2026.** [Build-tree index scope](../operations/repoindex.md#active-build-tree-and-historical-indexes).

## V-REF-INDEX

**2026-10-25 — host/source only.** Both reference bundles passed deep checks;
standalone suite: 81 tests. [Coverage, measurements and limits](https://github.com/PocoF3Releases/references_code/blob/main/docs/VALIDATION.md).
No ROM/device pass or future freshness guarantee.

## V-KNOWLEDGE

[Guidance](../references/openai-guidance.md) and [retrieval fixtures](../references/cold-start-checks.md)
are local documentation checks, not live-model, API-cost or device tests.

## V-RECOVERY

**2026-09-30 — inventory only:** refs/tools inspected. No Windows reinstall,
WSL export/import, credential recovery or ROM build. Backups need restore testing.

## Availability

Only sanitized evidence is bundled; raw diagnostics/private backups are not.
Historical records authorize no work.

## V-PBRP

Recorded October 5/7 build/device acceptance and its remaining limits are in
[historical evidence](../evidence/recovery-system-overlay-20261009.md#historical-acceptance).
Current repairs are V-PBRP-20261009; branch HEAD differs from October 7 assets.

## V-SOURCE-20261009

**2026-10-09 — source-checked.** [Scope](changelog-audit.md); no build/device test.

## V-CHANGELOG

**2026-10-09 — source/host checked.** All 19 organization repositories and 16
custom ROM inputs reviewed; selected heads matched, tracked trees clean at audit.
Product/library gates, companion controls and canonical camera APK hash checked.
Full/short posts fit Telegram limits. [Audit](changelog-audit.md) owns details.
No new device test.

## V-HBM-RECOVERY

**2026-10-09 — host only.** Actual display utility compiled with JDK21/Android stubs;
failure, retry, disable and no-backup cases pass. Baseline reproduced false success.
No APK/device or out access. [Behavior](../memory/xiaomiparts-device-ux.md#hbm-brightness-recovery--october-9-maintenance).

## V-PBRP-20261009

User build and temporary slot-B test: password decryption and bundled Magisk
installation succeed; ADB decrypted=true and shell intact afterward.
[Exact fixes/artifacts/limits](../evidence/recovery-system-overlay-20261009.md).

## V-DEVICE-20261010

[Audit and limits](../evidence/device-20261010.md).

## V-EVOX-NATIVE-RECOVERY-20261014

**2026-10-14.** [Evidence](../evidence/evox-native-recovery-20261014.md): clean-installed user release/kernel #1; Settings/Wi-Fi pass. Heading verified; password/Weaver unverified.

## V-ADRENO-20261024

**2026-10-24 — scoped source/build/host/device tests.** [GPU](../evidence/adreno-audit-20261024.md):
68 app checks/ABI×3; Khronos 633: 556 pass/76 unsupported/1 warning/0 failures.
Counters, 64 teardowns (to zero) and 4 display wakes pass. Temporary enforcing
boot restored; partition unchanged. No full conformance/release.

## V-HARDWARE-20261024

[Device](../evidence/hardware-audit-20261024.md) · [HAL](../evidence/hal-regressions-20261024.md).

## V-DISPLAY-20261025

[Device evidence](../evidence/display-recovery-20261025.md); [resync/build](../evidence/source-refresh-20261025.md).

## V-SUBSYSTEM-INVENTORY-20261025

[Source/build inventory; scoped device observations](../evidence/subsystem-inventory-20261025.md).

## V-TURNIP-20261025

[Bounded build/device tests; cancelled, stock restored; no production acceptance](../evidence/turnip-evaluation-20261025.md).

## V-SHUTDOWN-20261025

[Evidence](../evidence/shutdown-investigation-20261025.md).

## V-KERNEL-WHOLE-20261026

[Scope](../evidence/kernel-whole-warning-audit-20261026.md).

## V-KERNEL-ACTIVE

Dec 5: [`e1066fe` flashed](../evidence/daybreak-20261205.md).
[Identity](../evidence/kernel-redline-20261028.md); [KGSL](../evidence/kgsl-backports-20261028.md); [battery floor](../evidence/battery-thermistor-20261031.md).
[Nov 12 rebase](../evidence/kernel-final-review-20261112.md), [USB](../evidence/kernel-usb-lifetime-20261112.md): strict builds, scoped enforcing checks pass; Dagu hardware/bulk-import limits remain.

## V-KGSL-20261028

[KGSL evidence](../evidence/kgsl-backports-20261028.md).

## V-KERNEL-W123-20261102

[Whole audit and audio follow-up](../evidence/kernel-audio-boundaries-20261102.md).

## V-USB-20261103

[Scope](../evidence/usb-recovery-20261103.md).

## V-SOURCE-20261112

[Refresh/blur](../evidence/source-refresh-20261112.md) ·
[max-FPS](../evidence/max-fps-recording-20261112.md). Source/host only.

## V-SOURCE-20261113

**2026-11-13 — source/Git/host checked.** [Final source refresh](../evidence/source-refresh-20261113.md):
50 repos/105 heads, 41 zero-behind upstream routes, 44 build routes, 47 preserved
checkouts and four exact recovery patch replays. Current EvoX manifest/zstd selected.
No Android build, flash or new runtime acceptance in this refresh.
