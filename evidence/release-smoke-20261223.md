# Release candidate check, 23 December 2026

## Identity

`EvolutionX-17.0-20261223-alioth-12.5-Unofficial.zip`, 3,217,288,621 bytes, SHA-256
`c5e6d065f7737f386a26bf1894bbb15499a04e73a0a57cdfbb446f0f68939c7e`. Incremental `1798033575`, user
build, security patch 2026-12-01, same signing certificate as the builds before it. Kernel
`4.19.325-Redline-70b2e2c-cip137`, build #1 from removed kernel objects.

It follows build `1797983549` and adds: the APatch installer that can update an existing APatch
(`02858748`), Material 3 Expressive motion in Xiaomi Parts and Dolby, and Evolution X and LineageOS
sources of December 23. Our own copies of the six merged requests are gone; see
[changes merged by Evolution X](upstream-prs-20261222.md). The source heads were saved with the file.

## Checked on the phone

Installed over `1797983549` with `update_engine`, data and Magisk kept. SELinux enforcing.

| Check | Result |
|---|---|
| Start, services, crashes | About 87 s to start; no crash and no new tombstone |
| Wi-Fi, LTE, NFC, sensors, cameras | On or connected; 62 sensors, 8 cameras |
| Xiaomi Parts and Dolby | 520 and 431 frames, 1.5 and 0.9 % late |
| Photo and 1080p video | Saved |
| USB gadget service crashed three times, then kept from starting | Android kept running; USB returned |
| 3D page in Chrome, twice | 60 fps, no GPU fault |

The recovery in this build contains the corrected APatch script. The menu entry itself was tested
earlier in a recovery started over USB, not from this build.

## Not checked

Calls, games, headphones, fingerprint, Bluetooth audio, Play Integrity, battery life, and an update
from the December 11 build.

## After this build: app motion

Pushed, but not in this build: `device_xiaomi_sm8250-common` `dd623886` (four commits) and
`hardware_xiaomi` `4de58ab` (three). Pages slide and follow the back gesture, pressed buttons change
shape, speaker cleaning has a wavy progress bar, app lists show loading and move their rows, and the
equalizer view buttons are joined.

Both apps were built together and tested over the installed ones on build `1798033575`. No crash;
cancelling the back gesture returned the page and the lists kept their scroll position. Late frames:
speaker cleaning 0.2 %, Dolby 1.8 %; from the build before the last background fix, Thermal pages
3.2 % and app search 4.3 %. The wave uses about half a core while the tone plays. The loading
indicator was never seen, because the list loaded too fast. The commits were not built one by one.

Pushed later the same day: `device_xiaomi_sm8250-common` `9fbcda2f` and `hardware_xiaomi` `c5405ee`
(three commits each). Switch icons blend, options unfold with their switch, and the selected icon has
its own shape. Tested the same way, no crash. Late frames: touch controls 5.8 %, Dolby 1.6 %.

Kernel `a2bb18c10` makes Wi-Fi downloads faster; see [Wi-Fi speed](wifi-speed-20261223.md).
