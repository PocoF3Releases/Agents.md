# Refresh rate colour shift and Evolution X features, 24 December 2026

One POCO F3, build `1798058934`, user build. The four changes were tested as built overlays mounted over
the installed ones. They are not in a ROM build yet.

## Why colours change between 60 and 120 Hz

The panel's 60 and 120 Hz commands equal stock. Only our dimming speed differs (16 frames, stock 32).
The two rates differ in the panel itself. The front camera, at fixed settings in a dark room, measured the
glow of a plain grey screen. Only frame averages were kept.

| Setting, native level | Grey level | 120 Hz compared with 60 Hz |
|---|---|---|
| 100, 803 | 1.0 and 0.5 | 0.6 and 0.9 % brighter, slightly redder |
| 180, 1445 | 1.0 | 0.2 % brighter |
| 100, 803 | 0.2 | 0.8 % darker, slightly bluer |
| 40, 321 | 0.2 | 2.5 % darker |
| 40, 321 | 0.12 | about 5 % brighter, less red; near the noise |

Grey 0.3 was too unstable to use. The sign changes with the level, so contrast changes too. One brightness factor cannot correct it, and a
table measured on one panel is not proven for others. The flat command was already
[rejected by eye](displayfeature-evaluation-20261028.md#rejected-flat-mode-experiment).

## The rule that prevents it was never active

The [anti-flicker rule](displayfeature-evaluation-20261028.md#published-anti-flicker-policy) holds 120 Hz
below stock's cutoff. Android only applies it if the default or the peak refresh rate is set. Both were 0,
so `mRefreshRateChangeable` was false. The October test set the values by hand and missed this.

| Brightness setting | Changes in 24 samples before | After |
|---|---|---|
| 25 | 3 | 0 |
| 50 | not measured | 0 |
| 140, above the cutoff | 5 | 5, as intended |

With the [new brightness range](device-recheck-20261224.md#brightness-range) the cutoff is 28 instead of 55.
Above the cutoff the panel still changes its rate, as on stock. 90 Hz stays removed: stock has the timing
but offers only 60 and 120 Hz.

## Evolution X features

| Change | Result |
|---|---|
| Power-off alarm | All parts were shipped, but the framework switch was off. It is now a [switch in Settings](user-controls-20261224.md), off by default. The phone, shut down with the cable connected, started for a silent alarm; last reason `reboot,rtc`. Not tested without the cable |
| Proximity check on wake | Offered in the display settings, off by default. First sensor value after 126 to 140 ms. Normal wake works; a covered sensor was not tested |
| CPU info temperature | Showed 28800 degrees: zone 0 is the always-on subsystem, in millidegrees. Now the prime core, 65 degrees during the test |

Left alone: Smart 5G, because its option also turns it on by default and 5G could not be tested. Screen-off
letter gestures need a touch HAL and a finger to test.
