---
name: alioth-device-test
description: Build, install or test Alioth (POCO F3) code on the connected phone. Use when a kernel, HAL, app, overlay or ROM change needs proof on the F3, or when asked to install or test something there.
license: CC0-1.0
---

# Build and test on the F3

Commands, the ROM install that keeps data, and known traps: `~/Agents.md/operations/device-testing.md`.
Look up the section you need. `~/Agents.md/scripts/phone/f3.py` does the routine: `health`, `save` and
`restore` for the settings, `mute`, `shot`, `run`; run it without arguments for help.

A result counts when:

- the phone really runs the change: compare the file hash, `uname -r` or `ro.build.version.incremental`;
- the fault was seen before the fix and is gone after it, where it can be reproduced;
- nothing new broke: `/data/tombstones`, denials, GPU faults, crash dialogs;
- the settings are as before and no test files are left in `/data/local/tmp`.

Prefer the smallest build that contains the change. Bind mounts, `fastboot boot` and restarts are free to
use. Keep the volume at 0, and stop load tests at 45 °C or below 30 % battery to protect the phone.
Calls, fingerprint, fast charging and other things that need hands are reported as not tested.
