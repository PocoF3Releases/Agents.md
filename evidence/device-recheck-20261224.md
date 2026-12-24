# Brightness, HBM, DC dimming and system recheck, 24 December 2026

One POCO F3. Tests ran on ROM build `1798058934` with a temporary kernel and mounted overlays. No sound was
played. Light was measured as frame averages of the front camera at fixed exposure in a dark room, so values
are relative. No picture was kept. The combined ROM is not built yet.

## Brightness range

The stock software uses 0 to 8191. `getRealBrightness` in its display library maps 0 to 4095 to all panel
levels, 1 to 2047, and 4096 to 8191 to high brightness mode (HBM, `53 E8`) with levels 0 to 2047.
Our range ended at 2047 without HBM, while Android had stock's table with 500 nits at half and 900 at full.
So the screen gave about half of the intended light, and sunlight never turned on HBM.

| Panel state | Relative light |
|---|---|
| Level 1023, our old "500 nits" | 46 |
| Level 2047 | 96 |
| HBM, level 0 | 96 |
| HBM, level 2047 | 1.8 times level 2047, as 900 to 500 nits |

The kernel now has stock's range and switches HBM along with it. Across the switch the light went 95.8,
96.8, 97.5 without a step. The slider still ends at 500 nits. Automatic brightness adds HBM in sunlight,
and the switch in Xiaomi Parts gives it at any time. Real sunlight was not tested.

## Heat limit of the screen

`mi_thermald` dims the screen through `brightness0-clone` from 37 degrees. A stock daemon we do not ship
carried that out, so it did nothing. The driver applies it now: 87, 66, 49, 24 and 10 for the limits 0, 2048,
4096, 6143 and 7290. Blocking HBM from 40 degrees worked before and still does.
Both have a [switch](user-controls-20261224.md).

## DC dimming

It holds the panel at level 500 and attenuates the picture in the display processor.

| Fault | Before | Now |
|---|---|---|
| Static picture | Jumped to level 500, twice as bright at 241 | Follows at once |
| Night Light | Each switched the other off | Both work |
| Curve | 17 to 77 % too bright below level 161 | Within 6 % from level 81 to 362 |
| Dark shades | Below 0.8 % of the light were lost | Mostly back; black stays black |

At the lowest level it is about 40 % darker. Very low levels stay less accurate than the panel's own dimming. The `flat` panel command is unrelated.

## Refresh rate

With the [peak rate set](display-refresh-20261224.md): 60 Hz after about 1.5 s of rest, 120 Hz on touch, always
120 Hz below the cutoff, and 60 Hz by choice or with battery saver. It recovered after each change and after
sleep. The cutoff is now 28 of 255, the same light as the old 55.

## Proximity

The F3 has no proximity chip. Xiaomi's MIUS library plays ultrasound through the speaker amplifiers and listens with
one microphone; the DSP decides between 0 and 5 cm. The mixer route equals stock apart from one control our
kernel does not have. The library is stock with the [idle timeout fix](../memory/xiaomiparts-device-ux.md#alioth-ultrasound-proximity).

| Check, screen off | Result |
|---|---|
| Processor load while on | None measurable |
| Power while on | 60 to 180 mW more in three pairs of 9 s |
| First value | 119 to 145 ms alone, 61 to 144 ms with playback or recording |
| Silent playback and recording at the same time | No dropout, all recording sources deliver |
| Flush request | Answered after 8.1 s, as in the stock library; ordinary values are not affected |

It is used in calls, on the lock screen for as long as that is visible, by pocket mode and by the check on wake.
Doze does not use it. 

Near is open. With the phone flat on a table a hand over the earpiece moved the received ultrasound between 32 and
54 dB, against a steady 50, but the DSP never reported near. Its firmware also uses the accelerometer and gyroscope, so it is
probably made for lifting the phone to the ear; that was not confirmed. Until then, do not rely on pocket mode or the check on
wake for a phone that lies still.

## Everything else

| Area | Result |
|---|---|
| Sensors | 62 listed. Motion, compass, light, proximity, rotation, pocket and antenna detectors deliver. Four raw factory channels do not; configuration and libraries equal stock |
| Thermal zones | All used ones plausible. `wireless_therm` and `xo-therm-adc` read -40, exist in stock and are unused |
| Processor | Full load for 48 s: 80 degrees inside, 37 at the surface, no throttling. The limit of 2.25 and 2.75 GHz while cool is stock's |
| Speakers | Silence at 48, 44.1 and 96 kHz: no dropouts, both amplifiers on their protection firmware |
| Microphones | Five sources on three routes deliver |
| Audio files | Remaining differences from stock are deliberate or name controls our kernel lacks |
| Other | Wi-Fi 1200 Mbit/s link, Bluetooth, NFC, LTE, charging; no crash, no GPU fault |
