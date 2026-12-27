# Changes offered to Evolution X, 2026-12-22

Every fork-only commit in shared Evolution X code was read again for older kernels, 4.19 and newer
ones. "Compatible" here means: no new requirement, no behavior change on devices that do not have the
problem, and a normal ROM update without a wipe. Only alioth was tested.

## Merged into `cnb`

joeyhuab merged all six on 2026-12-23. Upstream now has the same code that build `1797983549` runs: with
our remaining commits on top, the merged files show no difference.

| Request | Affects | Kernel | Arrives with |
|---|---|---|---|
| [bionic 6](https://github.com/Evolution-X/bionic/pull/6): cheap property serial checks | All devices | Any | `com.android.runtime` APEX in the ROM |
| [frameworks_base 126](https://github.com/Evolution-X/frameworks_base/pull/126): compaction through procfs | Only without `process_madvise` and with `/proc/<pid>/reclaim` | Mostly up to 4.19 | system |
| [frameworks_base 127](https://github.com/Evolution-X/frameworks_base/pull/127): headroom listeners without a HAL | Devices without a Thermal HAL | Any | system |
| [frameworks_base 128](https://github.com/Evolution-X/frameworks_base/pull/128): reconnect to the USB gadget HAL | AIDL gadget HAL | Any | system |
| [hardware_interfaces 7](https://github.com/Evolution-X/hardware_interfaces/pull/7): SIGPIPE in the 2.4 camera provider | HIDL 2.4 provider built from source | Any | vendor |
| [hardware_interfaces 8](https://github.com/Evolution-X/hardware_interfaces/pull/8): bounded effect replies | HIDL audio effect HAL built from source | Any | vendor |

The first five changes equal the files in ROM `1797960466`. New phone checks: `am compact full` freed 40 MB
in Settings and 88 MB in Chrome; the camera provider kept its pid over five interrupted dumps. The
`process_madvise` check stays off on a 6.18 kernel. The adjusted thermal unit test was not run.

The USB request came later, after our first version had caused a watchdog in a test. It runs in build
`1797983549`. A [comment](https://github.com/Evolution-X/frameworks_base/pull/126#issuecomment-7973670394)
lists all six.

The December 23 resync dropped our copies: five commits in `frameworks/base`, one in `bionic` and two in
`hardware/interfaces`. The old branch tips are kept as `cnb-pre-rebase-20261223`, and the `pr/*` branches
are gone. Nothing of ours is left in `bionic`, so builds use the Evolution X repository.

## Offered on December 27, `cnb-q2`

| Request | Fault |
|---|---|
| [packages_apps_Updater 5](https://github.com/Evolution-X/packages_apps_Updater/pull/5) | "Install local update" failed when the screen turned off or the app was left; a failed import kept an "Install" button without a file |
| [packages_apps_Updater 6](https://github.com/Evolution-X/packages_apps_Updater/pull/6) | The package of an installed update was never deleted (3.4 GB for a local one) |
| [frameworks_base 137](https://github.com/Evolution-X/frameworks_base/pull/137) | SystemUI crashed when the display rotated with Quick Settings open. Seen once, not reproduced |
| [frameworks_native 7](https://github.com/Evolution-X/frameworks_native/pull/7) | `releaseSlot` used a slot number without a check. Found by reading |
| [hardware_interfaces 9](https://github.com/Evolution-X/hardware_interfaces/pull/9) | The audio callback guard of request 6 was missing in `cnb-q2` |

Until they are merged, `packages/apps/Updater` comes from our fork. A complete installation through the app to the other
slot worked. Evolution X has no server entry for alioth, so the app cannot find our releases by itself.

## Not offered

| Change | Reason |
|---|---|
| `timeInState` classic tracepoint (native and bpfprogs) | Upstream moved newer kernels to the raw tracepoint on purpose |
| "Allow 2G" on radio HAL 1.5 | CDMA capable modems lack some network modes; only a GSM modem was tested |
| Audio stream callbacks guard | Could hide working callbacks of vendor HALs that report a version below 3.2 |
| Stricter `AudioEffect` replies | Vendor effects with unusual replies would start to fail |
| Task listener permission | Removes an exception that other GMS packages use |
| E-AC-3 box bounds | Correct by reading, never run with a real file |
| Recording size limit, recorder options | Matter of taste; upstream has its own option for longer recordings |
| Torch recovery and its lock fix | The base change belongs to another author |
| Xiaomi camera metadata, DAP and MiSound, recovery series | Device specific |
| Dolby DAP control | Nothing in Evolution X uses it without our `hardware/xiaomi`. The AC-4 tables are in `cnb-q2` already |
| MediaCodec surface generation | Already in `cnb-q2` |
