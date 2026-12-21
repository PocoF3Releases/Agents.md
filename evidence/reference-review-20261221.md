# December 21 reference review and organization check

Labels: `source-checked` against `~/evo` at the published December 19 heads and
against the December 19 image output. No device was connected and no ROM source
changed. Reference checkout: references_code `fc4405966190`.

## Organization and build state

- PocoF3Releases has 19 repositories. All are in the
  [ledger](../state/repositories.yaml). Every selected head matches its remote,
  except that the ledger still held the earlier references_code `main`. The
  local ROM checkouts match their recorded heads and have no tracked edits.
- `aosp-16` branches remain as previous-version history. Current work uses
  `aosp-17`, `cnb` or `lineage-24.0` as listed in the ledger.
- `EvolutionX-17.0-20261219-alioth-12.5-Unofficial.zip` was built after the
  resync: `user/release-keys`, security patch 2026-12-01, build timestamp
  2026-12-19 22:27:21 UTC, SHA-256
  `d9055c485463dcf35768b1e14a80a8ceabdcf7d13ad192e1c5d4032d79d5651f`.
  The checkouts had reached their final heads by 20:38 UTC, so the build should
  contain them. No resolved manifest was captured. Installation, device
  behavior and publication are `unverified`.

## Wi-Fi Display startup

**The December 19 rename fixes a startup path that could not work on Alioth.**

`SessionManagerService` in the shipped `WfdService.apk` (SHA-1
`7d7e4ce1ec07338f1d2abf39035a8f44714a4a40`) chooses the daemon from a fixed
target list, checked against `ro.board.platform`, `ro.build.product` and
`ro.product.device`. It does not check the ABI list. The list is taro, parrot,
kalama, bengal_515, bengal_612, pineapple, crow, blair, sun, pitti, volcano,
tuna, kera, canoe, chora, art, lahaina and malabar. `kona` and `alioth` are
absent, so the app sets `vendor.wfdservice=enable`. The log text "Enable 32-bit
wfd service" names that branch, not the ABI of the binary.

| Vendor source state | Binary | Init service for `vendor.wfdservice` | Result |
| --- | --- | --- | --- |
| `c48b43a`, marvel_g blobs | `wfdservice64` | `/system_ext/bin/wfdservice`, file absent | Cannot start |
| October 9 fixup, before the resync | `wfdservice64` | Removed | Cannot start |
| `2d73e05` and `de9e7e7`, current | `wfdservice` (64-bit) | `/system_ext/bin/wfdservice` | Path resolves |

The October cleanup treated `wfdservice` as an absent 32-bit service. That
premise was wrong. Builds made from either earlier source state are expected to
have no working WFD daemon; their installed images were not inspected.

Static checks on the December 19 output:

- The binary is AArch64 and matches the vendor blob. Its full `NEEDED` closure
  of 287 libraries resolves inside the built images.
- SELinux labels both binary names `vendor_wfdservice_exec`, has the init
  transition, lets `vendor_wfd_app` set the property and lets the daemon
  register `wfdservice`.
- The binary opens `wfdservice64.policy`, which is packaged under that name.
  Do not rename the policy with the binary.
- The `wfdservice64` init entry is now unused on Alioth and harmless.

The older reference implementation,
`LA.UM.8.12.r1-11900-sm8250.0/commonsys/wfd/wdsm/service/src/com/qualcomm/wfd/service/SessionManagerService.java`
lines 33–67, has only the `vendor.wfdservice` key. The target list is a later
addition, so the reference alone does not show this branch.

**Still open:** daemon start, the seccomp policy at runtime, session setup and
picture on a real sink. First device check: open Cast settings, then read
`getprop init.svc.wfdservice` and the `SessionManagerService` log tag.

## Touch HAL contract

The reference `touchfeature_v2` HAL is not a source for the shipped Alioth
prebuilt. Do not build or port it for Alioth.

| Item | Reference v2 | Shipped Alioth HAL and Redline |
| --- | --- | --- |
| Set call | `setModeValue(touchId, mode, value)` | `setModeValue(mode, value)` |
| ioctl words | `[touchId, mode, value]` | `[mode, value]` |
| Namespace | `vendor.xiaomi.hw.touchfeature` | `vendor.xiaomi.hardware.touchfeature` |

Disassembly of `vendor.xiaomi.hardware.touchfeature@1.0-impl.so` (SHA-256
`776114afe632aaa32c8cf028693e7ed427865ed53c49aa9ceb74c39cea87007d`) stores mode
then value before ioctl `0x5400`. `xiaomi_touch.c` reads the mode from word 0
and the value from word 1. With the v2 layout, touch ID 0 would select
`Touch_Game_Mode` and pass the intended mode number as its value.

The reference test header
`android-t-qcom/vendor/xiaomi/proprietary/touch/touchtest/touchevent/XiaomiTouch.h`
matches Redline mode numbers 0–19 under Alioth's
`CONFIG_TOUCHSCREEN_SUPPORT_NEW_GAME_MODE`. Redline adds only
`Touch_Pen_ENABLE` as 20. The six-entry enum inside the reference HAL is
obsolete; do not take mode numbers from it.

## Speaker calibration

`android-t-qcom/vendor/xiaomi/proprietary/spkcal/spkcal_alioth/` is the factory
calibration client for the two CS35L41 amplifiers. Its source is byte-identical
to the `thyme` copy; product macros select the behavior.

- Impedance is `cal_r * 5.85714 / 8192` ohms. Redline's `CAL_R_DEFAULT` 8392
  therefore means 6.00 ohms.
- Bottom speaker: `cs35l41_cal.bin`. Top speaker: `cs35l41_cal_right.bin`. Each
  holds one 32-bit `cal_r`. Non-factory builds write `/data/vendor/cit/`;
  factory builds write `/mnt/vendor/persist/audio/`.
- The shipped `audio.primary.kona.so` reads the persist files and sets
  `DSP Set CAL_Z` and `RCV DSP Set CAL_Z`. It contains a default-impedance path
  for missing calibration. The controls exist in Redline.
- The client and `cs35l41_cal.wav` are not shipped in the December 19 image.
  The active audio source's `cirrus_playback.c` uses another file and ioctl
  contract and does not describe this HAL.

For a quiet or distorted speaker, first read the two persist files and convert
their values. Calibration needs its own request: it changes per-unit data that
protects the speakers. Never copy another phone's files.

## Reference provenance

- Git tree `2b3f6c7e077ac4c7f9f7e75e815e03efefbd287b` is identical in
  `android-t-qcom/` on `main` and in `outCpp_t/android-t-qcom/` on legacy branch
  `android13-miui14-cn_beta`, commit `d301665e` of 2022-12-14, "upload cpp code".
  The snapshot is therefore tied to an Android 13 MIUI 14 China beta label.
  The exact build and device remain unknown.
- `vendor_xiaomi_frameworks` is identical to
  `android-t-qcom/vendor/xiaomi/frameworks`; searching it adds nothing.
- The `art`, `bionic`, `external_dng_sdk`, `frameworks_*` and `clo_frameworks_*`
  branches hold Xiaomi changes imported onto AOSP 13 or CLO 13. They show a
  Xiaomi change as a diff and are not covered by the ready index.
- The Xiaomi snapshot holds mainly C/C++ and headers. It has no matching
  Android.bp, init or SEPolicy files for these components, so packaging facts
  must come from the active tree or stock firmware.

Other Alioth-specific leads, located but not investigated: Bluetooth SAR tables
in `commonsys/system/bt/bta/dm/bta_dm_act.cc` and codec allowlists in
`a2dp_vendor_aptx_adaptive.cc` and `a2dp_vendor_lhdcv3.cc`. They are not approval
to change RF power or enable codecs.
