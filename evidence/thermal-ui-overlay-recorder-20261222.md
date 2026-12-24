# Thermal screens, overlay and prop review, recorder options — 2026-12-22

## Thermal profiles

XiaomiParts screens and text were rebuilt from the profile table
([b8b7f14](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/b8b7f144),
translations [18473fb](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/18473fb7)).
Module build and 26 unit tests pass; not run on a phone.

- `mi_thermald` equals stock Alioth. Profiles are AES-128-CBC and were decrypted; all 26 match
  the table in `ThermalProfiles.kt`. The key is readable in the daemon, so the
  [October HAL decision](thermal-hal-decision-20261031.md) no longer holds on "encrypted" alone.
- The list was [cut to five choices](user-controls-20261224.md#thermal-profiles) on December 24.
- Balanced always caps the prime core at 2.75 GHz and the big cores at 2.25 GHz. Conservative,
  Video and Navigation share CPU and GPU limits and differ only in charging.
- Battery targets are `screen on * 100 + screen off`, chosen by `thermal_message/screen_state`,
  which the kernel updates.
- The daemon prefers `/data/vendor/thermal/config/<profile>` over `/vendor/etc` and reloads on
  `IN_MODIFY` in that folder. Editable limits are possible, need a vendor helper, and are parked.
- 88 languages are machine translated. Least certain: ast, fur, fy, lb, cy, ga, gd, my, km, lo,
  as, or, si, ug, ckb, am, zu.
- POCO F8 Ultra thermal policies use white-box encryption and need its own daemon and kernel nodes.

## Overlays, props and cutout

- Every value in the installed overlays was matched with its target package. Stale:
  `config_rounded_mask`. The auto-brightness tables equal stock.
- The camera protection ring was 41 px and 1 px off centre because the arc was wider than its
  radius. It now matches stock: 35 px, centred on 540,52.
- All 301 props are set. `persist.vendor.audio.delta.refresh` and `persist.vendor.radio.custom_ecc`
  change at runtime. About 45 have no reader found by a string search, which cannot see names
  built at runtime such as `debug.sf.*.duration.120`.
- Reported corner radius is 126 px, stock 106. Left unchanged.

## Recorder options

Maximum FPS and recording blur suppression were present on November 22 (`a1bd3e6e70`) and absent
after the December 6 refresh. The organization's build guide then said that the ROM uses the stock
Evolution X recorder, so the removal was most likely intended, although the Alioth overlay still
enabled both. The maintainer asked for them back on December 22. They were restored on the current
base with one conflict, in `BlurUtils.kt`, and the guide was updated.

Test next: 120 Hz recording with Maximum FPS, blur during and after recording, the camera ring.
