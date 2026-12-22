# Release candidate check, 22 December 2026

## Identity

`EvolutionX-17.0-20261222-alioth-12.5-Unofficial.zip`, 3,217,242,453 bytes, SHA-256
`a11fd146344611afb574b9000366d650819e10633c58a72b9ba18bb886ed86ba`. Incremental `1797960466`, user
build, security patch 2026-12-01, same signing certificate as the December 19 build. Kernel
`4.19.325-Redline-70b2e2c-cip137`, build #1 from removed kernel objects.

The pinned manifest of the checkout was saved right after the build, before any sync, for 1,258
projects. All device repositories were clean and published.

## Checked on the phone

Installed over the previous build with `update_engine`, data and Magisk kept. SELinux enforcing.

| Check | Result |
|---|---|
| Boot, services, crashes and kernel errors after the restart | No new entries |
| Photo; 960 fps slow motion | Saved; 10 s clip in about 8 s |
| Camera thermal profile | 12 while open |

Portrait, Professional macro, front 1080p60 and the automatic game profile passed earlier the same
day on build `1797954666`, which has the same kernel source. See
[camera, thermal and USB](camera-thermal-usb-20261222.md).

## Not checked

Clean install, update from the December 11 build, a real game at 120 fps, the calls profile, a computer
that is switched off, fingerprint, headphones, Play Integrity and battery life. Maximum FPS recording was
built but its frame rate was not measured. Webcam mode was tested at 720p 30 fps only.
