# Full device recheck, night of December 24

POCO F3 (alioth), installed build `1798079095`, kernel 9fe168142, SELinux enforcing, USB to a PC. Everything ran
without sound and without hands. It follows the [component check](components-20261223.md) and the
[device recheck](device-recheck-20261224.md) and repeats them on one complete ROM.

| Area | Result |
|---|---|
| Start-up | About 30 s to `boot_completed`. No new kernel error; known messages are in the component check. `checkvintf`: compatible |
| Sleep | Asleep 135 of 150 s with USB off. 31 minutes: 10.9 mAh, about 21 mA, with the cable still attached |
| Wi-Fi asleep | 24 of 24 single pings answered in light and forced deep idle |
| Storage, memory, graphics | 556 MB/s write, 880 MB/s read, a copy is identical. 2.4 GB of extra memory use and no kernel error. No GPU fault with a 3D page |
| Display | 120 to 60 Hz two seconds after a touch, steady 120 when dim. Levels 17 to 4095 by hand. Twelve quick off and on cycles without an error |
| Switches | All in Xiaomi Parts and Dolby change the driver node or the live effect value, and back. Display, touch, per-app, Dolby and MiSound choices survive a restart |
| Automatic profiles | Camera 12, game 20, own choice 10, back to 0 outside |
| Load | Eight cores: Gaming holds 2.42 and 3.19 GHz until the chip limits itself near 85 degrees inside, 34 at the surface |
| Battery | 4513 of 4520 mAh, 32 cycles, verified, 45 mA with the screen off while USB keeps the phone awake |
| Cameras | Main, selfie, ultrawide and macro take full-size photos. 4K 30 and 60, 1080p 60: exact frame rate, no gap |
| Audio | Silent playback without a dropout. Seven recording sources deliver at the same time |
| Radios | Wi-Fi 1200 Mbit/s, 0 of 20 pings lost. Wi-Fi, Bluetooth and NFC switch off and on. LTE attached |
| Sensors | 62 listed. Motion and fused sensors 50 to 53 Hz when asked for 50, no gap |
| Infrared | The HAL sends a 69 ms NEC frame in 70 ms |

## Later build

Build `1798118618` of the same day adds only the [touch rate correction](touch-rate-20261224.md)
(`device_xiaomi_sm8250-common` `3e35b2ae`). `EvolutionX-17.0-20261224-alioth-12.5-Unofficial.zip`, 3,217,390,576 bytes,
SHA-256 `f3cd2ad36671735002534b8851ab435b14383e596e9357102ecd318d42554118`; same kernel image and signing certificate. It has the same
file name as the build above.

Installed over it with `update_engine`, data and root kept; first start 42 s. Checked again, without sound: no crash,
GPU fault or restarting service, 62 sensors, 8 cameras, Wi-Fi 1200 Mbit/s, brightness range and automatic HBM, the
refresh rule, display switches, two thermal profiles, and all Xiaomi Parts and Dolby pages open. The touch page shows the
new text and its switch reaches the driver. A slide that starts on the card stays on the page; one from the screen
edge beside it still goes back, as everywhere. The measured rate was not repeated with a finger on this build.
The rest of the table was not repeated.

## Messages that look worse than they are

- `com.qualcomm.wfd.service requires unavailable native shared library .WfdService`: the app's manifest names its own
  class as a library. The service still starts.
- The camera app cannot load `libqti-perfd-client.so`, because it may not read `android.hardware.power-V7-ndk.so`.
  Apps may not reach the power HAL anyway; the library is for the camera HAL.
- MiSound band 0 returns -4 when read. `persist.vendor.audio.sfx.hd.eq` shows that it was set.
- `vendor.imsrcsservice` not found: the stock `imsrcsd.rc` is empty as well.
- Opening the unlisted camera 4 with a full-size JPEG stream crashes the camera provider. It restarts, and the
  cameras are back within seconds. Apps only see cameras 0 and 1.

## Standby and the cable

61 of 66 wake-ups in 31 minutes came every 30 s from `hvdcp_opti`, Qualcomm's charging daemon, the same file as on
stock. It polls while a charger is present, and USB was only switched off in software. Standby with the cable out
was not measured and should be better.

## Battery statistics on a cable

They look wrong while the phone is plugged in, and are not. Android counts the screen only on battery, but still counts
camera and processor, so one minute of camera was 39 % of the list. On battery (`dumpsys battery unplug`) 34 s of a dim
screen gave 0.99 mAh, our profile predicts 1.06. The power profile equals stock's `FrameworksResTarget.apk`, plus the
3.19 GHz step, Bluetooth and modem values that stock leaves out. `dumpsys battery unplug` at a full battery starts new
statistics; `dumpsys battery reset` ends the simulation. A day on battery was not compared with the real drain.

## Small text leftovers

Translations of the thermal profiles "Gaming" and "No limits" still use the older names ("Sustained gaming",
"Minimal throttling") in languages other than English. They are imprecise, not wrong.

## Not checked

By hand: calls and proximity at the ear, headphones, touch gestures, fingerprint, NFC tags, vibration strength,
photo quality in light, power-off alarm from a phone that is off. Also: fast charging, a position fix, mobile internet
(the operator redirects this SIM), Miracast with a receiver.

## Traps

- Pausing charging with `input_suspend` and resuming it plays the charging sound. Mute first.
- `am start` on a page that already exists only brings its task forward. Add `-f 0x10008000`.
- `sleep` in a script stops while the phone is suspended. A 25 minute test took 50, with no way in over USB.
  Pinging the phone over Wi-Fi keeps it awake; read its address right before, it changes with every reconnect.
