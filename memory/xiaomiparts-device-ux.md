# XiaomiParts, device controls and sensors

**Checked against source and phone on December 24, 2026.** The app is Kotlin and Compose in
`device/xiaomi/sm8250-common/parts`, runs as `org.lineageos.settings` with the system UID and ships as
`/system_ext/priv-app/XiaomiParts`. Dolby is a separate app, see [audio](dolby-audio.md).

![Parts controls](../.github/assets/device-controls.svg)

## Where to change what

Paths are below `parts/src/org/lineageos/settings`.

| Feature | Code | What it writes |
| --- | --- | --- |
| Shared pages, lists, motion, vibration | `compose/` | - |
| Anti-flicker, high brightness, heat dimming, sunlight boost | `display/` | `hbm`, `msm_fb_ea_enable`, `auto_hbm`, `thermal_dimming`, `thermal_hbm_limit` below `/sys/devices/platform/soc/soc:qcom,dsi-display-primary/` |
| Thermal profiles, per-app and automatic choice | `thermal/ThermalProfiles.kt`, `ThermalService.kt`, `AutomaticProfiles.kt`, `AutomaticSelection.kt` | `/sys/class/thermal/thermal_message/sconfig` |
| Touch tuning per app | `thermal/TouchControls.kt`, `AliothTouchProfile.kt` | TouchFeature HAL modes 2 to 7 |
| Refresh rate per app and tile | `refreshrate/` | Android refresh settings |
| MiSound | `misound/` | the MiSound audio effect |
| Speaker cleaning | `speaker/` | plays `res/raw/clear_speaker_sound` |
| Power-off alarm | `alarm/` | the next alarm, sent to Qualcomm's PowerOffAlarm app |

A new sysfs node also needs a label in `sepolicy/vendor/genfs_contexts` and, for writes, an owner in the
init files. Restore user choices in `BootCompletedReceiver.kt`: the kernel starts with its own defaults.

## Rules

- Anything the device does on its own to protect itself needs a switch that works without root, unless it
  prevents damage. [Controls and exceptions](../evidence/user-controls-20261224.md).
- Do not describe an effect that was not measured. A "touch responsiveness" switch was said to raise the touch rate
  for months; [it never did](../evidence/touch-rate-20261224.md) and was removed on December 24.
- Store a choice only after the driver accepted it. If a node is missing, hide the control.
- Per-app choices belong to the package and its signer (`PerAppProfiles.kt`). They never change the global one.
- `dirac/DiracTileService.kt` keeps the old name of the MiSound tile so that tiles users already placed still work.
  It is not a second sound effect.
- Smooth Display belongs to Android Settings and the Alioth overlay, not to this app.

## Thermal profiles

Five choices: Cool, Balanced (default), Performance, Gaming and No limits. Calls and Camera only exist for their
situation. Automatic profiles look at every visible app, the camera and calls;
[order and signals](../evidence/automatic-profiles-20261224.md). Change the order only in `AutomaticSelection.kt`, with a test. [Files, speeds, temperatures and the formula](../evidence/user-controls-20261224.md#thermal-profiles).

All temperatures are one value: `VIRTUAL-SENSOR0` of `mi_thermald`, readable as `board_sensor_temp`. It
estimates the surface, not the processor. `ProfileMigration.kt` moves choices from older builds once. The
India or global set follows `ro.boot.hwversion`. The profile files are encrypted; edit them in
`vendor/xiaomi/alioth` through `device/xiaomi/alioth/thermal_game_fixup.py`, which keeps the encryption.
Warning: `mi_thermald` drops every limit when it cannot decrypt a profile.

## Touch

| HAL mode | Control | Range |
| --- | --- | --- |
| 2, 3 | Response, sensitivity | 1 to 5, firmware default 3 |
| 4, 5 | Aim, stability | 1 to 5 |
| 6 | Firmware preset | 1 to 3 |
| 7 | Edge protection | 0 to 3, 0 turns it off |

- Zero means "reset to the firmware default". Apply mode 6 last: a manual value turns the preset off.
- Storage: `response` and its three neighbours as four comma-separated numbers under the package name; the
  newer modes under `alioth_touch:<package>:<name>`.
- There is no global tuning. The kernel still has `bump_sample_rate`, a shortcut that sets modes 0, 1, 2, 3 and 7;
  nothing uses it. Do not add a switch for it again without a measured benefit. The rate page that remained was
  removed too: it had nothing to change. To measure the rate, count interrupts.
- The chip scans at about 366 Hz, and at about 160 Hz while a PC cable is connected. No setting found changes either rate.
  The kernel drops a scan that finds the finger in the same place, so counting events gives too low a rate.
  Use the usual gap between events instead.

## Display

The kernel follows stock's range of 0 to 8191. Half is 500 nits, the end of the slider; the upper half is high
brightness mode, which automatic brightness uses in sunlight. Anti-flicker (DC dimming) darkens the
picture down to 3/8 before it dims the panel. [Why not further](../evidence/dc-dimming-20261224.md): dark shades vanish.
Check dark greys and colors at the lowest brightness, not only white. For the
refresh rate see [graphics](gaming-graphics.md#refresh-rate-and-colour).

## Alioth ultrasound proximity

The F3 has no proximity chip. Xiaomi's MIUS library plays ultrasound through the speaker amplifiers, and the DSP
answers near or far (0 or 5 cm). TCS3701 is only the light sensor.

- Our copy carries one fix: the eight-second idle timeout is retried instead of reported as an error.
  `device/xiaomi/alioth/mius_poll_fixup.py` accepts only the known stock or patched hash, so check it before
  using a new dump.
- One call was confirmed by the maintainer. With the phone flat on a table a hand
  [never gave near](../evidence/device-recheck-20261224.md#proximity). Do not rely on pocket mode or the check
  on wake for a phone that lies still.

## Texts and translations

English is in `parts/res/values`, translations in `parts/Translations/values-*`. Keep names, placeholders
(`%1$s`, `%d`) and escaping. When the meaning of an English text changes, remove or replace every
translation of it: an old translation keeps the false statement alive. Keep translation-only work in its own
commit. All 88 languages use the current names of "Gaming" and "No limits" since December 25.

## Compose

- Use the Material 3 of the checkout (`1.5.0-alpha25` on QPR2), no Gradle and no newer runtime.
- Match Android Settings: its surface colours, grouped rows with 2 dp gaps, pinned toolbar. The page scaffold
  handles system bars; do not add insets again.
- Dragging a slider gives a 14 ms double pulse at most every 40 ms (`PartsHaptics.kt`) and respects the
  system's touch feedback setting.
- `MediaPlayer` needs its data source before a preferred device or a listener, otherwise it returns `NO_INIT`.

## Build and test

```bash
m XiaomiParts XiaomiPartsUnitTests
```

The unit tests in `parts/tests` compile the real sources with small fakes. To try the app without a new ROM,
[mount it over the installed one](../operations/device-testing.md#try-one-app-or-overlay). An app installed as an
update hides the one in the ROM: check `pm path org.lineageos.settings` first.

Older reviews: [November 12](../evidence/parts-full-review-20261112.md),
[November 1](../evidence/parts-review-20261101.md), [October 31](../evidence/parts-review-20261031.md),
[Compose move](../evidence/device-20261010.md#compose-migration), [checks](../state/validation.md#v-parts).
