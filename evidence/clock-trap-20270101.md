# Clock reads trapped into the kernel, January 1, 2027

Question: why can Chrome lag on other 4.19 devices? Measured on the POCO F3 with Chrome 159, a local test page and touches through the event node.

**Finding:** the kernel carries the old Android patch `ecf58d041b82`, which blocks direct clock reads unless `CONFIG_ARM_ARCH_TIMER_VCT_ACCESS` is on. It was off, so every read of `CNTVCT_EL0` from an app traps into the kernel, also those of the vDSO. While Chrome scrolled, 85% of its kernel entries were only such reads. Kernel commit [faa60d8](https://github.com/PocoF3Releases/kernel_xiaomi_sm8250/commit/faa60d8927f8de7ef5ae87c340ecf883513b254d) turns the option on.

| | Before | After |
|---|---|---|
| Clock call from an app | 186 ns big core, 247 ns little core | 47 ns |
| `performance.now()`, one million times | 867 ms | 296 ms |
| Chrome's kernel entries, 10 flings | 420,000 to 466,000 | 60,000 |
| Chrome's processor time, 10 flings | 4.75 s | 4.52 s |
| Messages between page and worker | 361 ms | 291 ms |

Scrolling was smooth on the F3 before as well, with one late frame in 831. A weaker device has less reserve, but none was measured.

**Checked:** time never ran backwards and matched the kernel's clock for 64-bit and 32-bit programs while changing cores, after seven cores went off and on five times, and after six deep sleeps.

**Small effect here:** no `schedtune` boost for the app in front (one to three late frames instead of none), lower maximum clock speeds. **Not tested:** older graphics drivers, low memory.

## For other 4.19 devices

- Plain `android-4.19-stable` does not have this patch and already reads directly. Look for `VCT_ACCESS` in `drivers/clocksource/Kconfig` first: without it there is nothing to turn on.
- Check with `zcat /proc/config.gz | grep VCT_ACCESS`.
- Cortex-A76 up to r3p1 has erratum 1188873 / 1418040 for 32-bit reads. The list in `cpu_errata.c` ends at r2p0, so extend it before turning the option on.
- On affected cores the kernel also turns the vDSO off for 64-bit apps. Mainline limits the workaround to AArch32.
- Cortex-A73 has its own timer erratum and keeps the trap.

**Trap in the test:** the 32-bit `clock_gettime64` call is missing in this kernel. Use the old call, or the comparison is wrong.
