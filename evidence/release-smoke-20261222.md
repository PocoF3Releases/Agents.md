# Release candidate check, 22 December 2026

## Identity

`EvolutionX-17.0-20261222-alioth-12.5-Unofficial.zip`, 3,217,265,809 bytes, SHA-256
`c96a26d62e093ec1850a4dd76eac8277dc14c38bc1a585bfe1c6c5fc8a3b988a`. Incremental `1797983549`, user
build, security patch 2026-12-01, same signing certificate as the December 19 build. Kernel
`4.19.325-Redline-70b2e2c-cip137`, build #1 from removed kernel objects.

It replaces build `1797960466` of the same name and differs only in the USB fix below and the kernel
build time. The older file (SHA-256 starting `a11fd146`) is the one published on December 22.

The pinned manifest of the checkout was saved right after the build, before any sync, for 1,258
projects. All device repositories were clean and published.

## Checked on the phone

Installed over the previous build with `update_engine`, data and Magisk kept. SELinux enforcing.

| Check | Result |
|---|---|
| Boot, services, crashes and kernel errors after the restart | No new entries |
| Photo; 960 fps slow motion (on `1797960466`) | Saved; 10 s clip in about 8 s |
| Camera thermal profile | 12 while open |

**USB gadget service:** with the service kept from starting, build `1797960466` restarted Android after
68 s in `UsbGadgetAidl` (foreground thread watchdog). The flaw is in our tree since November 3. With
`d89f53581e` the same test of about two minutes passes, and USB works again when the service returns.

Portrait, Professional macro, front 1080p60 and the automatic game profile passed earlier the same
day on build `1797954666`, which has the same kernel source. See
[camera, thermal and USB](camera-thermal-usb-20261222.md).

The maintainer set up the phone from scratch on build `1797960466` on December 22; the update to
`1797983549` kept data, apps and root.

## Not checked

Update from the December 11 build, a real game at 120 fps, the calls profile, a computer
that is switched off, fingerprint, headphones, Play Integrity and battery life. Maximum FPS recording was
built but its frame rate was not measured. Webcam mode was tested at 720p 30 fps only.
