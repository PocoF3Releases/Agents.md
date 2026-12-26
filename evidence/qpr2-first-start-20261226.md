# Android 17 QPR2, first checks on the phone — 2026-12-26

User build, SELinux enforcing. Installed over QPR1 with data kept. No crash or
restarting service; 17 s from the first process to the lock screen. Wi-Fi, LTE, Bluetooth, NFC and 62 sensors came
up. Every Xiaomi Parts and Dolby page opens, equalizer sliders move the right way, a 120 fps screen recording keeps
its pace, the camera takes a photo and loads the perf client, and silent audio plays without underruns.

Open, by hand: touch while charging, brightness after always-on display, vibration feel, sound by ear, calls,
33 W charging, and the PIN screen of the recovery.

The first start failed in the BPF loader: [cause and fix](../memory/kernel-frameworks.md#bpf-loading-on-android-17-qpr2).
