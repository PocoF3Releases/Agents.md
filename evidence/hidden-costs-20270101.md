# Hidden costs in the running system, January 1, 2027

Searched for work that costs time without failing, like the [clock reads](clock-trap-20270101.md). Measured on the POCO F3 with `simpleperf`, small test programs and live settings.

## Fixed

| Problem | Before | After | Change |
|---|---|---|---|
| Compressing a background app through `/proc/<pid>/reclaim` also swapped out pages shared with other apps, which frees nothing | 16 to 17 MB per app each time | 0 MB | kernel [160afbb](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/160afbbe7caa) |
| The display driver logged every register write | 1.6% of processor time while scrolling | gone | kernel [691ac96](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/691ac96a94ea) |
| Drivers wrote the IPC log, readable only through debugfs, which we do not build | 0.36% of the kernel's time while scrolling | gone, kernel 2 MB smaller | kernel [84093e9](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/84093e9963ea) |
| `watermark_scale_factor` 1 woke the memory cleanup too late | apps freed memory themselves in most runs, up to 4.7 ms per page | none in 11 runs with 30 | common [000c64d](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/000c64dbbd406a26606188b21f20d3e71f892f65) |

With the value 30 about 45 MB more stay free. A harder test with ten apps still had 2 such waits.

Time to compress an app fell from 95 to 318 ms to 69 to 242 ms. Returning to an app needed fewer page faults in Settings and Clock, and more in Play Store and Photos, so no general gain is claimed there.

**Trap:** `cnss2` returned an error without the IPC log, and Wi-Fi would not have started. The commit that turns the log off fixes this. Other drivers only print "unable to create IPC Logging" once.

## Measured and left alone

- `AUDITSYSCALL`: no difference in any system call. Android never turns auditing on.
- `rpmh_rsc_send_data` waits in a 10 us loop: about 0.1%. Sleeping there is a risk in the display path.
- `force_no_nap=1` for the GPU: set by Qualcomm's device tree.
- High values for `_raw_spin_unlock_irq` in a profile are task switches. The profiler cannot look into code with interrupts off.
- `spss` shows `OFFLINING`: the default text of a part that was never started. The ROM does not use it.

## Tested with the new kernel

Wi-Fi including off and on, LTE registration, camera preview, playback of silence, memory stress with ten apps, and deep sleep: 6 sleeps, 201 of 238 seconds unplugged. No crash. Not tested: calls, photos, audible sound.
