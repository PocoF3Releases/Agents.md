# Audio, camera and CPU boost review, 2026-12-21

Compared our tree with stock Alioth OS1.0.5.0.TKHMIXM. Checked by source, a module build and
file comparison. None of the fixes has run on a phone, and no gain has been measured.

| Fix | Commit | Reason |
|---|---|---|
| Media volume curves | `0c5dd0e2` | Stock reads `odm/etc/audio_policy_engine_stream_volumes_mi.xml`; ours was up to 10 dB quieter at middle steps |
| Camera boosts | `c1a8c581` | The common `libqti-perfd-client` stub dropped every request; only full-speed bursts (opcode `0x40800000` = `0xfff`) are forwarded, at most 2 s each |
| Battery Saver | `bea1f472` | `LOW_POWER` had no entry in `powerhint.json` |
| Screen wake | `36317e75` | Replaces stock's 400 ms power key boost through `INTERACTIVE` |
| Game loading | `a216b067` | `GAME_LOADING` had no entry |
| CPU to LLCC bandwidth | `13bd3b2c` | The power HAL replaced stock's `io_percent` 50 with 34 |
| Runtime cpusets | `716559af` | Two boot scripts wrote different values |
| Camera provider SIGPIPE | interfaces `01a9ac32bf` | A closed dump pipe killed the provider |

Never run `dumpsys media.camera | head` on builds without the last fix: it restarts the camera provider.

Test next: volume at low and middle steps (speaker, wired, Bluetooth), camera open and burst
photos with heat, Battery Saver, wake.

Open, not decided: Mimoji is offered but its model files are not shipped; torch brightness levels;
GCam names in the aux camera list; direct PCM over A2DP (stock ships both variants);
`EXPENSIVE_RENDERING` GPU floor, swappiness 100 and launch `sched_boost` need measurements.
