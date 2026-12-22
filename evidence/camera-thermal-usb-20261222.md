# Camera settings, gaming thermal profile and USB power loop, 2026-12-22

Alioth on the December 22 build `1797917413`. Camera results come from recorded files, HAL state and
memory, not from what the app shows. The room was dark, so image quality was not judged.

## Camera

**Portrait mode used up all memory.** The mod turns on "Portrait mode fix" by default. The HAL rejects
the session it selects (`CreateMultiCameraResource() Failed to alloc memory`), the app retries about
twice a second and the provider keeps 60 to 90 MB each time: 0.2 to 8.6 GB in about a minute, then
OOM kills and an ANR. Stock HAL libraries fail in the same way. device_xiaomi_camera `6033865` turns the
option off. Memory then stays near 0.5 GB and the studio lights work.

| Setting or mode | Result on Alioth |
|---|---|
| 1080p30, 1080p60, 4K30, 4K60 rear | Real |
| 1080p24 | Real with the Lab switch; 4K24 falls back to 30 fps |
| 1080p60 front | Real, 59.7 fps on camera 1; now offered by default |
| 10-bit HEVC (Lab) | 10-bit file, BT.709 |
| HLG, Dolby Vision | 8-bit BT.709 file, no effect; now hidden |
| Force Video HDR, always EIS, 60 fps multi-lens zoom | No visible change in the file |
| 48 MP, 0.6x, 2x, macro, HEIF, documents, night, panorama, supermoon, AI watermark | Files saved |
| Slow motion, time-lapse | Recorded, no audio |
| Avatars, clone, long exposure, vlog, short film | Open; not captured |
| Cinematic effects | Did not open |
| Director mode | Needs other Xiaomi devices |
| Shutter times above 32 s | Filtered by the app, the sensor limit is 35 s |
| Universal settings | **Do not use:** the 0.6x lens disappears |
| Night mode fix 2 | **Do not use:** no photo was saved within the test's wait |

The HAL has no optical stabilization, telephoto lens, 60 fps stabilization or HDR video mode.

### Macro in Professional mode

Requested in [device_xiaomi_camera issue 3](https://github.com/PocoF3Releases/device_xiaomi_camera/issues/3).
The app supports macro there but `ZoomRatioToggleView` drops its button. `alioth-pro-macro.patch`
(`609ba97`) shows it as M. On the ROM's own camera HAL, M, UW and W open cameras 3, 2 and 0 and save
2592x1944, 3280x2464 and 4000x3000 photos. Manual ISO reaches the photo, RAW saves a 10 MB DNG and the
48 MP option hides itself with M; those three ran on the stock HAL. Professional video keeps UW and W.

With macro selected, the lens change must not also set `pref_camera_macro_scene_mode_key_167`. It
persists and hides the whole lens row, also in an unpatched app.

### 960 fps slow motion

The slow motion check above covered 120 and 240 fps only. 960 fps never left recording: with Google
Photos as the gallery the 240 fps source is written slowed down eight times, `MediaRecorder` counts the
2 s limit in that time and stops after 0.25 s, and the app rejects a stop within its first second.
Clips shorter than 1.9 s are also dropped as incomplete, so accepting the stop alone is not enough.

`alioth-slow-motion-960.patch` (`3f89175`) scales the limit. 1080p 960 fps then gives a 300 frame, 10 s
clip in about 8 s, repeatedly and when stopped early, with the same picture as 240 fps. The extra
frames are generated from 240 fps. In a dark room the clip is black; use the light.

## Sustained gaming

`mi_thermald` rules of type `ss` are regulators: above the trigger the limit falls about one frequency
step a second, below it rises again, and the target is the lowest speed they may reach. A profile
switch while the phone is already above the trigger applies the target at once.

Stock `mgame` limits both fast clusters to 1.8 GHz from 15 C. alioth `c3fb3ed` moves that to 46 C and
keeps the stock 48 C step. A synthetic CPU and GPU load paced at 120 fps, threads free to move:
119.5 fps with the new profile, 103 fps with the stock one. After about six minutes of constant load
it settles at 46 C and the stock speed. No game was tested.

Copying the F8 Ultra rule, 46 C without the 1.8 GHz floor, gave 55 fps on average where stock held a
steady 70 in the same warm test. Stock `tgame` needs no change. A minimum CPU speed did not help.
An unencrypted profile makes the daemon remove every limit.

XiaomiParts `dcab9895` picks sustained gaming for games, the camera profile for the default camera
and the calls profile for the call screen, as stock PowerKeeper does. Checked on the phone: camera 12,
a test app marked as a game 20, home and screen off 0. A choice of your own wins, and the switch turns
it off. The call screen was not tested.

## USB power loop

During a power cut of 2 h 17 min the phone stayed connected to the PC. The unpowered USB-C port
presents Rd, so the phone attached as a source, lost the partner after about 0.1 s and tried again
every 0.7 s: about 9,800 wakeups, battery 100% to 91%. No charging or temperature fault was logged.

kernel `70b2e2c8` waits as a sink only after five short source attachments, for 15 to 120 s. A
userspace run of the same functions needs 145 attachments for that power cut. Charging and data were
checked on the phone. The loop itself was not reproduced with the new kernel.

## Test method notes

- A file that a root script gave to root cannot be replaced by `adb push`. The push fails and the old
  test app keeps running. Compare checksums on the phone after every copy.
- `update_engine` leaves the new slot's boot partition read-only. Run `blockdev --setrw` before
  writing the Magisk image, and compare the partition with the image before restarting.
