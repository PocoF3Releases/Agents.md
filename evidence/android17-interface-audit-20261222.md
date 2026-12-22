# Android 17 interface audit, 2026-12-22

Compared what Android 17 calls with what the kernel, HALs and configuration of Alioth answer, using
the December 19 ROM on a phone, stock OS1.0.5.0.TKHMIXM and the Qualcomm sources. Everything below
builds. Only the GPU event has run on a phone, on a kernel started once with `fastboot boot`.

## Fixed

| Gap | Fix | Source |
|---|---|---|
| GPU time per app unavailable | KGSL emits `power/gpu_work_period`; within 6% of the GPU busy counter | kernel `fbc267bac` |
| Battery usage without CPU power | `timeInState` uses the classic tracepoint again, CO-RE needs BTF | frameworks_native `7b322312b1`, system_bpfprogs `03e18e2` |
| Cached app compaction freed nothing | Use `/proc/<pid>/reclaim` when `process_madvise` is missing | frameworks_base `8fab1cc0a6` |
| No thermal HAL | Read-only skin sensor from `board_sensor_temp`, 43/45/48/52/55 °C, no shutdown level | sm8250-common `94d746b5` |
| Ghost fingerprints after removing all | One callback with all removed IDs | hardware_xiaomi `76c97b1` |
| Carrier entries that never match | 74 MNCs padded, 52 lists split; restrictive keys and metered APN types left out | sm8250-common `a751ae96` |
| Mobile data power zero | Values of Qualcomm's kona overlay | alioth `847c0b8` |
| "Allow 2G" hidden | Capability granted on radio HAL 1.5 | frameworks_opt_telephony `692ea34404` |
| Webcam service gets no formats | UVC gadget lists formats, then `ro.usb.uvc.enabled` | kernel `e4bf3813a`, sm8250-common `039a0265` |
| Wi-Fi TCP window, DFS hotspot, IWLAN handover check | Stock values | sm8250-common |
| CBR, low latency, thumbnails, HDR threshold | Declarations and thresholds | sm8250-common, alioth |

frameworks_native, frameworks_opt_telephony and system_bpfprogs are new forks and need upstream
syncs. frameworks_native and system_bpfprogs only work together.

## Graphics

Android 17 dropped no driver call that Android 13 used, and the 2021 driver (512.502) answers the EGL
and GL features that the platform looks for. The missing Vulkan features are in the closed driver.
Public Vulkan reports show 512.762, 819 and 837 on this phone model. The POCO F8 Ultra driver
(842.44) loads with a small `libmapperutils` replacement but fails in `vkCreateInstance`, also with
emulated kernel properties; the cause was not found and the attempt was dropped.

## Left alone

- Kernel BTF: the tree lacks `resolve_btfids`. Binder freeze notifications, userfaultfd trylock,
  MGLRU and `process_mrelease` have fallbacks.
- ADPF sessions need uclamp. `bms/soh` is not measured by the kernel.
- `CONFIG_DMABUF_SYSFS_STATS`, STA+STA Wi-Fi and the `EXPENSIVE_RENDERING` floor need measurements.

## Test next

Battery usage shows CPU, apps stay cached, heat during long games, 2G off with calls and data,
webcam on a PC, removing the lock with several fingerprints, Wi-Fi calling handover, 5 GHz hotspot.

`fastboot boot` waits in the background if Windows has no driver, and runs once the phone appears.
Never pipe `dumpsys media.camera` into a reader that can exit early.
