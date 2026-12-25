# Release candidate check, 22 December 2026

## Which build

The ROM published on December 22 is build `1797960466`, SHA-256 starting `a11fd146`. A later build, which users did
not get, differs only by the USB fix below. The checks ran on both.

## Checked on the phone

Installed over the previous build with `update_engine`, data and Magisk kept. SELinux enforcing.

| Check | Result |
|---|---|
| Boot, services, crashes and kernel errors after the restart | No new entries |
| Photo; 960 fps slow motion (on `1797960466`) | Saved; 10 s clip in about 8 s |
| Camera thermal profile | 12 while open |

**USB gadget service:** with the service kept from starting, build `1797960466` restarted Android after
68 s in `UsbGadgetAidl` (foreground thread watchdog). The flaw is in our tree since November 3. With
the fix the same test of about two minutes passes, and USB works again when the service returns.

Portrait, Professional macro, front 1080p60 and the automatic game profile passed earlier the same
day on build `1797954666`, which has the same kernel source. See
[camera, thermal and USB](camera-thermal-usb-20261222.md).

## Not checked

Update from the December 11 build, a real game at 120 fps, the calls profile, a computer
that is switched off, fingerprint, headphones, Play Integrity and battery life. Maximum FPS recording was
built but its frame rate was not measured. Webcam mode was tested at 720p 30 fps only.
