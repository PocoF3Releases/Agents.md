# Frame time spikes and code checkers, 2026-12-22

## Spikes in every app

Perfetto traces on the December 19 ROM showed that apps drew in time while SurfaceFlinger was
blocked. `ro.surface_flinger.set_idle_timer_ms=80` sent the panel to 60 Hz 80 ms after the last
update, and the next key or touch brought it back to 120 Hz. Every switch waits in
`DisplayBuiltIn::Commit::RegisterVsync` of the composer HAL.

Seven seconds of typing and one search in the launcher, with touches injected through the
touchscreen's event node:

| Idle and touch timer | Mode switches | Slowest composition | Vsync waits |
|---|---|---|---|
| 80 / 200 ms, typing | 16 to 20 | 38 to 41 ms | 89 to 112 ms in total |
| 1500 / 1500 ms, typing, warm | 2 | 12 ms | none |
| 80 / 200 ms, launcher search | 12 to 19 | 37 to 44 ms | 90 to 95 ms in total |
| 1500 / 1500 ms, launcher search | 0 to 2 | 10 ms | 0 to 9 ms in total |

Stock OS1.0.5.0.TKHMIXM sets no idle timer. alioth `17ae792d` uses 1500 ms for both. The cost is
120 Hz for 1.5 seconds longer after each update; battery use was not measured. Scrolling a page in
Chrome was smooth before and after. Play Store was not measured, it was not signed in.

**Not the cause:** a kernel input boost for the big cores changed late frames in the app drawer only
from 2.5% to 2.3%, binder calls on UI threads stayed below 5 ms without mode switches, and the apps
were compiled.

`input swipe` does not reach kernel input handlers such as `cpu_boost`. Write to the event node
instead. The first run after restarting the framework is slower, so repeat it.

## News feed and launcher swipes

Traced with 1500 ms timers, touches through the event node, 120 Hz. simpleperf ran on the launcher
during swipes between the home screen and the feed.

| Cause | Share | Result |
|---|---|---|
| `debug.hwui.profile=visual_bars` (Profile HWUI rendering) | 26% of the launcher RenderThread | Turn it off except when reading the bars |
| The covered launcher is in the `foreground` schedtune group without boost | RenderThread 35 to 40% on little cores | sm8250-common `d391fbf5`: boost 10 while INTERACTION is held |
| ROM hiding in `__system_property_serial()`: three `getuid()` calls and all tables per ATRACE check | 16% of the launcher main thread, 10% of RenderThread | bionic `3c5f2185`: 458 to 15 ns per call in apps |

Milliseconds per app frame. "After" has the bars off and the boost loaded, without the bionic fix:

| Case | Median before | Median after | 90th percentile before | 90th percentile after |
|---|---|---|---|---|
| Swipe between feed and launcher | 5.8 | 3.5 | 9.6 | 7.5 |
| Feed scrolling | 5.6 | 4.5 | 8.8 | 6.6 |
| Pull to refresh, one run each | 5.4 | 4.9 | 8.0 | 7.7 |

Feed frames that the app delivered late went from 1.6% to 0.9%. Locking the big cores at full speed
did not remove them: they are view inflation and video preview start and stop in the Google app.

The bionic fix was checked on the phone by loading the new library into test programs only: name,
value, serial and visibility of about 1,680 properties match the old library for root, system, app and
secondary user uids, with and without the DroidGuard process name. It has not run in a full ROM.

**Launcher:** each swipe frame moves and fades the whole DragLayer and also redraws the `Taskbar`
window, which holds the gesture handle. `enable_taskbar_on_phones` is on in the Android 17 release
configuration and compiled into the prebuilt Pixel Launcher. It has no switch for this. Do not turn
the flag off in SystemUI alone, or no process may draw the handle.

## Checkers

ruff, ShellCheck, cppcheck, clang-tidy (with the real compile flags), detekt and an XML, JSON and
resource check ran over the device, vendor, `hardware/xiaomi`, USB and Agents.md repositories, and
partly over recovery, the Qualcomm forks and references_code.

All fixes build. 26 XiaomiParts and 7 Dolby unit tests pass. The USB and sensor fixes have not run
on a phone.

| Real defect | Repository |
|---|---|
| USB HAL reported uninitialized "data disabled" and "power limited" states | vendor_qcom_opensource_usb `f0ec936` |
| USB HAL started its event thread before it knew whether to ignore wakeups | vendor_qcom_opensource_usb `f0ec936` |
| Missing bracket in `init.qcom.usb.sh`, only for other boards | vendor_qcom_opensource_usb `f0ec936` |
| Sensor sub-HAL dump wrote to a null stream without free file descriptors | hardware_xiaomi `76110dd` |
| XiaomiParts unit tests no longer compiled after the settings redesign | device_xiaomi_sm8250-common `d381bc74` |

**False alarms worth knowing:** `init.qcom.post_boot.sh` runs in mksh, so its bash features are fine.
`MinuiBackendDrmQti` is zeroed by `make_unique`. Prebuilt JSON files with comments or trailing commas
are read by their own parsers.

Run `XiaomiPartsUnitTests` and `XiaomiDolbyUnitTests` after changing these apps.
