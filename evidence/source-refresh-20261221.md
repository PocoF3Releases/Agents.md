# December 21 Alioth source resync

Synced the Evolution X Repo tree at manifest `201768f` and compared every
PocoF3Releases fork with its upstream base. Eleven of fifteen were current. The
four below were replayed with `scripts/rebase_fork.py` without conflicts, and
its commit count, metadata and patch checks passed. Old tips are on GitHub as
`cnb-pre-rebase-20261221` and in local `refs/backup/20261221/pre-sync` refs.
The pushed branches were deleted on December 22 at the maintainer's request; local
`refs/backup/20261221/published-pre-rebase` refs keep them.
Labels: `source-checked`, plus the builds and phone checks listed below. No ROM
was built from these tips.

## Rebased forks

| Fork `cnb` | New upstream base | Replayed | Published tip |
| --- | --- | --- | --- |
| hardware_xiaomi | LineageOS `lineage-24.0` `43bf3e425e6d` (+2) | 61 | [54cdabb](https://github.com/PocoF3Releases/hardware_xiaomi/commit/54cdabbd99f14b035803b9b445ab264aca759a29), three fixes on top |
| android_hardware_interfaces | Evolution X `8741e932243a` (+1) | 2 | [cde487d](https://github.com/PocoF3Releases/android_hardware_interfaces/commit/cde487d346c96c908565feb4dcaa850c9e2fc4c9) |
| frameworks_av | Evolution X `72b194fa30cf` (+25) | 4 | [d950d8b](https://github.com/PocoF3Releases/frameworks_av/commit/d950d8b0c0be3af74bf9270d76fb8361073ed914) |
| frameworks_base | Evolution X `a1ab658e4661` (+59) | 6 | [c0b582d](https://github.com/PocoF3Releases/frameworks_base/commit/c0b582da0d80b0d8f95f4d0a5a627e6eeead1ddb), one fix on top |

## Defects found in review and fixed

- **Torch lock order** ([c0b582d](https://github.com/PocoF3Releases/frameworks_base/commit/c0b582da0d80b0d8f95f4d0a5a627e6eeead1ddb)): the recovery path dispatched
  errors to `mListeners` while holding the controller lock. `addCallback()` takes
  those locks in the opposite order, so a camera HAL failure during listener
  registration could deadlock SystemUI. Errors are now posted to the executor.
- **Dolby reset target** ([d47927f](https://github.com/PocoF3Releases/hardware_xiaomi/commit/d47927f76d91910669c7966050751fe0302e2021)): Reset profile compared
  with the native readback. When that differed from the saved selection, it
  cleared a built-in profile and left the active custom profile unchanged.
- **Dolby in other users** ([b6e9931](https://github.com/PocoF3Releases/hardware_xiaomi/commit/b6e99316eec57ebb5d5445c78d98f9a8fa52391c)): BOOT_COMPLETED started
  Dolby in work profiles and secondary users. Equal effect priority lets the
  newest handle take control in `EffectBase::addHandle`. Only the main user now
  starts it unattended, and new profiles do not get the app. Full secondary
  users keep the screen, and opening it there still affects the whole device.

## Review coverage

Read: all fork commits in frameworks_av, frameworks_base and
android_hardware_interfaces; the hardware_xiaomi delta except some Dolby UI files
and tests; the Alioth and sm8250-common device deltas with part of the vendor
text files. No further defect was found. The 369 kernel commits had no upstream
change and were not reviewed again.

The camera depends on the Evolution X `system/libhwbinder` revert `3a07e34`. The
shipped postproc blob calls `configureRpcThreadpool(4, true)` after the pool has
started. If a sync drops that revert, restore the blob fixup from device Alioth
`47ff122`.

## Recovery overlay and builds

All 32 recovery patches applied across 31 projects. The final preflight reports
zero pending.

`lineage_alioth-cp2a-user` builds, all `build-tested`:

- `m -j8 nothing`: 6:43.
- SystemUI, services, framework, XiaomiDolby, audioflinger, audio policy, audio
  client, camera service, MP4 extractor and the HIDL 6.0 audio HALs: 31:32.
- XiaomiDolby with the game change, and `XiaomiDolbyUnitTests` (7 passed): 3:44.
- Recovery with both root packages, whose installed hashes match upstream: 8:22.

An `Android.bp` edited while Soong is running can be missed. Touch it and rebuild.

## Bundled root installers

[5ad0a1d](https://github.com/PocoF3Releases/android_bootable_recovery/commit/5ad0a1d93945740952dfaf13eada0e54de94f28e) updates the recovery menu to Magisk v31.1 and APatch 11307
(KernelPatch 0.14.0). Both APKs match the GitHub release digests and the signing
certificates of the previous versions.

- The adapted APatch script ran as shell on Alioth against a file copy of an
  unpatched boot image. It patched, wrote and read back the copy. It refused an
  already patched image and an image containing Magisk.
- Magisk's `boot_patch.sh` patched another copy, and `magiskboot cpio test`
  recognized the result. The full Magisk recovery script was not run.
- No partition was written. Booting an image rooted by either version, and the
  recovery menu itself, are `unverified`.
- Magisk v31.1 needs Android 7.0, no longer installs its own app and has no root
  prompts. The installer now tells the user to install the app after reboot.

The kernel already carries 4.19.325-cip137, the newest CIP 4.19 tag found.

## Static checks

shellcheck, XML parsing, ruff and cppcheck found no defect in the device, vendor
and hardware_xiaomi sources. The remaining shell warnings concern `mksh` features.

Android lint ran on XiaomiParts, XiaomiDolby, XiaomiEsimSwitcher,
DSPVolumeSynchronizer and IFAAService with every AOSP `--disable_check` entry
removed. It found no functional defect. Remaining reports: protected
permissions held by platform-signed apps, `sharedUserId`, the intentionally
exported IFAA service, and unused strings (12 Dolby, about 18 Parts). Those
strings were left in place. `MiSoundConfig` is a false positive.

## December 19 ROM on Alioth

Read-only check shortly after boot, Magisk 31.0 installed: build time
2026-12-19 22:27:21 UTC, kernel `dfe9fd0`, SELinux enforcing, empty crash log. The
Dolby DAP controller reported an acknowledged attachment and no failures. This
is not a feature test, and Wi-Fi Display was not started.

## Reference completeness check

Labels: `source-checked` against references_code `fc4405966190`, plus read-only
phone state on the December 19 ROM. Paths are under `android-t-qcom/`.

| Reference behavior | Alioth state |
| --- | --- |
| `EffectDapController`: capture, offload routing, pregain, skip-hard-bypass on move | Present in `DolbyDapController`; the phone reports an acknowledged attachment |
| DAP on the output mix is never suspended by another app's effect | Present: Evolution X exempts type `46d279d9`, which our DAP uses |
| `MISOUND_PARAM_BYPASS_NEXT_OFF` (22) before an effect-chain move | Replaced by `preserve_on_move`; [November 12 reason and test](alioth-audio-features-20261112.md#published-native-scene-preservation) |
| Global `misoundfx` and `dap` owners in audio policy | DAP: `initGlobalDolbyEffect`. MiSound: persistent XiaomiParts owner |
| Stereo downmix for 5.1.2, 7.1 and 7.1.4 playback capture | Not needed: Android 17 falls back to an index channel mask |
| Private DAP parameters `0x14` and `0x15` | Suppressed; the shipped QDSP effect rejects them |
| VQE track notifications | Reference switch is `dax.support`, true here too; the [stock image scan](audio-subsystem-followup-20261025.md) found no callback owner, so a bridge would do nothing |
| Software game-DAP mixer | The reference's own `dolbyCreateEffect` and `dolbyDapInit` are commented out; Alioth uses the QDSP game switch |
| Voice changer, magic voice, 4D vibration, multi-route, OZO, notification filter | MIUI app features without a caller here; not ported |

The fingerprint HAL's empty `onUiReady` does not affect Alioth, whose sensor is
side-mounted. Every sysfs node named in XiaomiParts, Dolby, DSP volume and the
AW8697 vibrator exists on the phone with the expected owner and label. The DMS
and touchfeature HIDL services and the fingerprint, vibrator and light AIDL
services were registered. No service was in a restart loop.

The boot log had no missing library, unresolved symbol, VINTF rejection or
native crash from the Alioth prebuilts. Its 61 `BR_FAILED_REPLY` entries were
traced to Play services and the Google app. Keymaster `-10003` came from two
apps' key requests, one of them Play services. Opening Cast settings did not start
`wfdservice`; daemon start and a sink remain untested.

The maintainer identifies the reference as Alioth stock code. Effect UUIDs and
Dolby parameters agree with the shipped blobs, but `touchfeature_v2` does
[not match the shipped HAL](reference-review-20261221.md#touch-hal-contract). Check
each component against its blob before porting. The maintainer restored the
extracted stock firmware in `~/miui/out` later that day.

No missing required part was found. This does not cover audible processing,
headphone, USB or Bluetooth routes, or the camera post-processing sources in
`vendor/xiaomi/proprietary/mivifwk`.

## Game audio path and Audio HAL 6.0

Labels: `source-checked` by disassembling the shipped ARM32
`audio.primary.kona.so` (ARM mode; its `.gnu_debugdata` holds extra symbols).
No game or listening test was made.

- With `audio_game_sound_effect_switch` or `audio_game_sound_mode_switch` on,
  `platform_get_output_snd_device` returns `GAME_SPEAKER`, `GAME_HEADPHONES` or
  `GAME_USB_HEADSET` for ordinary playback. It needs no special stream type.
  ACDB IDs 10024 and 10022 occur in the shipped speaker and headset calibration.
- MMAP is off (`aaudio.mmap_policy=1`), so AAudio games use the mixed
  low-latency output, which this routing covers. The HAL's "don't update device
  for lowlatency" rules concern voice devices. Rotation only swaps channels.
- **Defect:** on `audio_game_package_name` the HAL calls `select_devices` for
  running playback, except for `com.tencent.tmgp.pubgmhd`, `com.tencent.ig`,
  `com.tencent.tmgp.pubgm` and `com.tencent.tmgp.sgame`. Our app enables the mode
  about two seconds after launch, so their running streams stayed on the
  ordinary device. For these names the HAL only stores a volume mode, and
  `platform_adjust_game_audio_volume` has no caller in the shipped libraries.
  [54cdabb](https://github.com/PocoF3Releases/hardware_xiaomi/commit/54cdabbd99f14b035803b9b445ab264aca759a29) always sends a neutral package. This also removes the 31-character
  limit on game names.
- The reference `gameEffectAudioTrackChangeStreamType` and
  `gameEffectAudioRecordChangeInputSource` hooks change voice-chat streams for
  eight named games. They do not enable game processing and were not ported.
- **Voice chat now follows stock.** Stock Global `OS1.0.5.0.TKHMIXM` Game Turbo
  (`MIUISecurityCenterGlobal.apk`, `i6/d.java`) sends only
  `audio_game_sound_effect_switch` with the package at game start, and off at
  exit. Its game code has no call, recording or voice-chat check. The HAL keeps
  the game devices while a voice-communication input is open and excludes only
  `MODE_IN_CALL`. [54cdabb](https://github.com/PocoF3Releases/hardware_xiaomi/commit/54cdabbd99f14b035803b9b445ab264aca759a29) removes our October 25 bypass for `qcom-qdsp` and
  the unused `mode_switch`; the FPSOP backend keeps its bypass. Voice-chat level
  and tone need a real match test, because earlier builds had thin voice chat.
- The primary HAL `.text` equals stock byte for byte. ACDB files and
  `audio_platform_info_intcodec.xml` are identical to stock. Stock sets
  `vendor.audio.feature.spkr_prot.enable=false` and ours is `true`; it has no
  effect while `persist.vendor.audio.speaker.prot.enable` is unset.

HIDL Audio 6.0 is the oldest version Android 17 still loads
(`FactoryHal.cpp`), and compatibility matrix level 7, our target level, allows
it. Raising the target level to 202404 or later would remove it. Unavailable
through it: HAL sound dose, Bluetooth latency modes and the platform spatializer.
The primary HAL is closed 32-bit code, so moving to AIDL needs a wrapper HAL;
changing the declared version alone would break audio.

## Implementation anchors

The [implementation index](../state/implementation-commits.md) links the replayed
commits. Earlier IDs remain reachable through the backup branches above.
