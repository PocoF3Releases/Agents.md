# Android check on the phone, 23 December 2026

One POCO F3, build `1798033575`, user build, SELinux enforcing. No sound was played. Tests ran as a
system process or from the shell, so they show the platform, not every app.

## Changed after this check

| Commit, `device_xiaomi_sm8250-common` | Reason |
|---|---|
| Leave speaker protection to the Cirrus amplifiers | Qualcomm's WSA feature was on, stock has it off. It only loaded a library and disabled itself. With it off, both speakers keep their calibration |
| Do not log the sensors HAL's diag attempts | The most frequent denial in the log. All sensors work without the access. With the rule loaded live, a restarted HAL logged none |

## Results

| Area | Result |
|---|---|
| Start, services | Exit codes only from optional scripts; 320 services registered |
| Audio routes | Every control the phone's own routes use exists. 84 names and 4 values in the Qualcomm template do not, and are skipped; stock carries them too. Remaining differences from stock are deliberate or name controls our kernel does not have |
| Headphone route | All controls accepted; digital silence played to the end without a driver error. No headphones attached, so sound is not proven |
| Microphones | All five recording sources deliver sound from both selectable microphones |
| Display, graphics | 60 and 120 Hz, HDR types 2/3/4, P3; no driver load failure |
| Video | Hardware decoders start. H.264, HEVC and VP8 encoders, OMX and Codec2: 30 of 30 frames back, PSNR 41 to 60 dB |
| Cameras | Public cameras 0 and 1 open and take a photo |
| Sensors | All 62 register; motion, compass, light and proximity deliver values |
| Keys, DRM | EC and RSA in the TEE, no StrongBox; Widevine L1 |
| Neural networks | A 3x3 convolution gives the right result on `qti-default` and `qti-gpu` in float and on `qti-default`, `qti-dsp` and `qti-hta` in 8 bit |
| Storage | File encryption, f2fs, 4 GB lz4 zram |
| Mobile | LTE registered. IMS is ready but not registered: the network reports voice over LTE as not supported for this SIM or cell |
| Wi-Fi | Client and 5 GHz Wi-Fi 6 hotspot at the same time; offload HAL present |
| Bluetooth | LE scan finds devices; the controller has no LE Audio |
| Fingerprint, NFC | The FPC service runs; the NFC firmware on the chip matches the one in the ROM |
| Infrared, USB | Transmit call returns; file transfer appears on a PC |
| Sleep | With the USB port off, 134 of 160 s in suspend; only the test's own alarm woke it |
| Idle | About 99 % idle; skin 33 to 35 C |
| Pages | 218 settings pages and 22 system apps opened |

## Crashes seen

- Settings, `ACTION_APP_NOTIFICATION_REDACTION`: the stand-alone page has the wrong theme. Nothing in
  the tree opens it, and the page after setting a lock works.
- Settings, `NETWORK_PROVIDER_SETUP` and `SCREEN_AUTOMATION_SETTINGS`: from the shell only so far.
- Four more need data that the test did not send.
- SystemUI and watchdog reports date from the deliberate USB HAL crash test of the same night.

None was changed. They are in the upstream Settings app.

## Not checked

Calls, wired and Bluetooth headphones, NFC tag and payment, fingerprint (none enrolled), a real GNSS fix, L5, Play Integrity, battery life.

## Traps

- Reading `/sys/power/wakeup_count` blocks while a wakeup source is active, always on USB.
- To test suspend on a cable, write `none` to `a600000.ssusb/mode` in a detached script and
  `peripheral` afterwards.
- An open LE scan returns nothing while the screen is off.
- Setting the ring volume to 0 leaves vibrate mode; restore the ringer mode as well.
- Restarting the sensors HAL restarts Android. That is the framework's design for HAL 1.0.

## Build with the changes

Build `1798058934`, kernel `4.19.325-Redline-a2bb18c-cip137`, 3,217,415,841 bytes, SHA-256
`d4bd5c73d47e3d8567ca992f6a3ab46b553152439edecf5191799ce47f2cd8ef`. Installed over `1798033575`
with `update_engine`, data and Magisk kept, and tested silently. Not published.

| Check | Result |
|---|---|
| Start | Complete within 46 s of the restart command; no crash, no GPU fault |
| Wi-Fi, near servers, ACK spacing off and on | 1 connection 485 and 661 Mbit/s, 4 connections 505 and 611; five pairs each, no overlap |
| Sensors HAL and `/dev/diag` | No denial logged |
| Speaker amplifiers | Both calibrated, both DSPs running, protection feature off |
| Sensors, codecs, cameras, neural networks | 62 register; 8 encoder round trips; photos from 0 and 1; all supported runs correct |
| Xiaomi Parts, Dolby | 1.5 and 1.3 % late frames; options unfold, selected icons change shape |
| Cleaning sound | Starts at volume 0. The full 30 s were tested on the build before |
