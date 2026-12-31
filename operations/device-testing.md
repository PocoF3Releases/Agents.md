# Build, install and test on the phone

Tested on December 24, 2026 with Windows platform tools called from WSL. Set the path once:

```bash
A=/mnt/d/platform-tools/adb.exe
```

The [phone tools](../scripts/phone/README.md) cover the daily steps: health check, saving and restoring the
settings, muting, pictures, root scripts and installing a ROM.

Installing, flashing and wiping need the maintainer's OK; a request to build and install is that OK.
Tests run at volume 0, and anything audible is asked first.

## Build

| Goal | Command after `source build/envsetup.sh` and `lunch lineage_alioth-cp4a-user` |
| --- | --- |
| Whole ROM | `m synkaeon` |
| Release | `m installclean`, then `m synkaeon` |
| One app | `m XiaomiParts XiaomiDolby` |
| Unit tests of the app | `m XiaomiPartsUnitTests` |
| Kernel image only | `m bootimage` |

- Commit first: the kernel name contains the commit. If its objects are older, remove
  `out/target/product/alioth/obj/KERNEL_OBJ` before a release build.
- For a quick check of SystemUI code, build `SystemUI-core`. The plain `SystemUI` app does not link here, because
  the ROM uses `SystemUIGoogle`.
- A new hidden method in the public framework needs the `@Hide` annotation. The old `@hide` tag stops the whole
  build, but not a build of SystemUI alone.
- A build of the same day has the same file name. Move the old ZIP away to keep it as a fallback, and tell
  builds apart with `ro.build.version.incremental`.

## Try one app or overlay

Mount the new file over the installed one. It is gone after a restart and changes no partition.

1. Remove an older copy in `/data/local/tmp` as root. A push onto a file that root owns fails almost silently.
2. Push, then as root: `chmod 644`, `chown root:root`, `chcon u:object_r:system_file:s0`.
3. `su -mm -c 'mount --bind <file> <installed path>'`. Without `-mm` only the root shell sees the mount.
4. Compare the hash of the installed path, then stop the app's process.

Android read the app's manifest at start. A new or renamed page is unknown until the ROM contains it, and other
pages can show wrong names in Settings, because resource numbers moved. Restart when you are done.

A vendor service does not start from a `nosuid` data mount; use a small `tmpfs` that allows execution.

## Try a kernel

`fastboot boot boot.img` starts it once. Compare `uname -r` with the commit. The installed kernel is back after
the next restart. Device tree changes live in `dtbo` and `vendor_boot`, so this does not test them.

## Install a ROM without losing data

The phone has two system slots. The update goes into the one that is not running.

1. Read `ro.boot.slot_suffix`. Copy the ZIP to `/data/ota_package/`, compare its hash, set owner
   `system:cache` and run `restorecon`.
2. Start `update_engine_client --update` with the payload's offset and size in the ZIP and the four lines
   of `payload_properties.txt` as headers. A user build does not include the client; push it.
3. Wait for `Update successfully applied` in `logcat -s update_engine`. Without `-s` a search also finds its
   own command in the log and reports success too early.
4. To keep root, patch the new slot's `boot` with Magisk before the restart. Check that the partition's hash equals the
   built image first, and read it back afterwards.
5. Restart, then compare slot, incremental and kernel. When Android has merged the update, the old
   system is gone: the saved ZIP is the only way back.

## What a complete check covers

Start-up, crashes (`/data/tombstones`, `dumpsys dropbox`), denials, GPU faults (`kgsl` in `dmesg`), sleep, refresh
rate, brightness, every switch with its driver value, thermal profiles under load, silent playback, recording,
cameras, radios, sensors. The [December 24 check](../evidence/full-recheck-20261224.md) is an example.

These need hands and must be reported as not tested without them: calls, proximity at the ear, headphones,
fingerprint, NFC tags, touch gestures, vibration strength, daylight photos, GPS outdoors, fast charging.

## Traps

| Trap | Do this |
| --- | --- |
| Resuming charging through `input_suspend` plays the charging sound | Mute first |
| `am start` on an open page only brings it forward | Add `-f 0x10008000` |
| `sleep` stops while the phone is suspended | Use an alarm; expect much longer tests |
| A cable keeps the phone awake and lowers the touch rate | Write `none` to `a600000.ssusb/mode` in a detached script, `peripheral` afterwards |
| The Wi-Fi address changes with each connection | Read it right before a ping |
| `pkill ws` also matches `hwservicemanager` and restarts Android | `pkill -x` or a PID |
| Restarting the sensors HAL restarts Android | Expected |
| An `Android.bp` edited while Soong runs can be missed | Touch it and build again |
| Opening hidden camera 4 with a full-size JPEG stream crashes the camera provider | It restarts; use cameras 0 and 1 |
| Listeners in the `shell` user get no satellites or positions | Run the probe as a system process |
| Reading `/sys/power/wakeup_count` blocks while USB is connected | Do not read it there |
| Ring volume 0 leaves vibrate mode | Restore the ringer mode too |

After a build that did not stop cleanly, delete output files that are empty or end in zeros before building again: the build
system takes them as finished. Check the newest ones.

Save all settings before a test, compare them afterwards, remove your files from `/data/local/tmp`, and keep raw
logs private: they contain network names, serial numbers and locations.
