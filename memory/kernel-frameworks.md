# Platform: device trees, kernel, init and connectivity

![Platform locations](../.github/assets/kernel-platform.svg)

Checked against the source on December 24, 2026; build target, compiler and NFC source on December 25. [Branches and heads](../state/repositories.yaml).

## How the build fits together

| File | Role |
| --- | --- |
| `device/xiaomi/alioth/lineage_alioth.mk` | Product entry, build with `lineage_alioth-cp4a-user` |
| `device/xiaomi/alioth/device.mk` | Inherits the common `kona.mk` and `vendor/xiaomi/alioth`, includes `device/xiaomi/camera/miuicamera.mk` |
| `device/xiaomi/alioth/BoardConfig.mk` | `alioth_defconfig`, then the common `BoardConfigCommon.mk` |
| `device/xiaomi/sm8250-common/kona.mk` | HALs, XiaomiParts, `vendor/xiaomi/sm8250-common` |
| `device/xiaomi/sm8250-common/rootdir`, `sepolicy` | Init scripts and policy |
| `hardware/xiaomi` | Dolby, vibrator, fingerprint and sensor code; our fork of LineageOS' repository |

Alioth-only settings belong in `alioth`, shared init, audio, media and policy in `sm8250-common`. Both camera
repositories are required. Preinstalled apps without a profile are compiled with `speed` (`kona.mk`); do
not change that to `everything` without a measurement.

## Kernel

Linux 4.19.325 "Redline" on LineageOS' `android_kernel_qcom_sm8250`, branch `lineage-20`. The build uses
Clang r596125, ThinLTO and CFI.

- The configuration is made of fragments: `arch/arm64/configs/vendor/xiaomi/sm8250-common.config` and
  `alioth.config`. Edit those, run `scripts/update_defconfig`, and commit the generated `alioth_defconfig`.
  `scripts/update_defconfig --check` must pass.
- `CONFIG_SCHED_TUNE` and WALT are on, so `schedtune` writes in init are used. Generic Android init files
  assume other kernels: check a write against this kernel before adding or removing it.
- Device tree changes are in `dtbo` and `vendor_boot`. Starting only a new `boot.img` does not test them.
- `CONFIG_KPROBES` is off. Use tracepoints, driver logs or a temporary kernel for measurements.
- Panel, brightness and high brightness mode: `techpack/display/msm/dsi/dsi_panel_mi.c`, `dsi_display.c`.
  Touch: `drivers/input/touchscreen`. Charging: `drivers/power/supply`. Vibrator: `drivers/input/misc`.

| Change worth knowing | Record |
| --- | --- |
| Apps read the clock without a kernel entry, `ARM_ARCH_TIMER_VCT_ACCESS` | [Clock reads](../evidence/clock-trap-20270101.md) |
| No logs that nobody can read, app compression skips shared pages, earlier memory cleanup | [Hidden costs](../evidence/hidden-costs-20270101.md) |
| Fewer ACKs make Wi-Fi downloads faster, `net.ipv4.tcp_ack_spacing_us` | [Wi-Fi speed](../evidence/wifi-speed-20261223.md) |
| Stock brightness range, heat dimming, better DC dimming | [Brightness](../evidence/device-recheck-20261224.md) |
| Reported battery temperature has a floor for replacement packs | [Thermistor](../evidence/battery-thermistor-20261031.md) |
| Replacement packs: no fast-charge mode, capacity learning, profile choice at once | [Recheck](../evidence/replacement-battery-20261225.md) |
| Charge limits stay at 4.46 V and 6 A | [Limits and sources](../evidence/charge-limits-20261223.md) |
| Graphics memory accounting and KGSL fixes | [Graphics](gaming-graphics.md#graphics-driver) |
| Correctness fixes and warning checks | [Final review](../evidence/kernel-final-review-20261112.md), [USB](../evidence/kernel-usb-lifetime-20261112.md), [Sparse](../evidence/kernel-sparse-backlog-20261028.md) |

Rebase with the [fork script](../operations/fork-rebase.md); keep the authors of imported commits.

## Services

| Service | Facts |
| --- | --- |
| Thermal | `mi_thermald` decides. Our AIDL HAL only reports one skin value and its severity to Android |
| Radio | `qcrild`, two slots. The modem settings are copied by `init.qcom.sh` after a hash check |
| NFC | Evolution X's `hardware/nxp/nfc`, AIDL service. Our old client-queue patch is gone: upstream now closes the queue correctly, and keeping an old handle would break that. Only variants with NFC enable it, through `libinit` |
| Wi-Fi | CLD3 `qca6390`. Init relabels `/data/vendor/wifi` at start; without it a stale label stops Wi-Fi |
| Miracast | The binary must be named `wfdservice`. [Why](../evidence/reference-review-20261221.md#wi-fi-display-startup) |
| USB | The gadget service can restart without taking Android down. [Fix](../evidence/release-smoke-20261222.md) |
| Power-off alarm | `ATFWD` and the alarm parts are shipped; the switch is off by default |
| Charging control | Writes `input_suspend`. There is no battery bypass |

Removed on purpose, do not restore from a stock dump: `qlogd`, `qseeproxydaemon`, `poweroffhandler`,
`battery_monitor`, the hostapd FST services and the init branches of other platforms.
They were not shipped or never started. `msm_irqbalance`, `ATFWD` and the DRM services are used.

## Lessons

- A `thread_local` in Bionic's early loader stopped both Android and recovery. A phone that fails before user space
  is not automatically a kernel problem.
- An old library may look unused and still be loaded by name. Check ABI, linker namespace and `dlopen`
  strings. [Cleanup record](../evidence/prebuilt-cleanup-20261105.md).
- Many errors in the log also exist on stock. [Known harmless messages](../evidence/components-20261223.md#harmless-messages),
  [more](../evidence/full-recheck-20261224.md#messages-that-look-worse-than-they-are).
- Git ZIP files lose symlinks and file modes. `.clang-format` in the common tree is a symlink.
- Shutdown hangs of October are fixed. [Causes and replacement](../evidence/shutdown-upstream-review-20261025.md).
- The camera app loads `libqti-perfd-client` too, not only the camera service. Everything that library needs must be
  readable by apps, so the power interface is built into it. A plain shared dependency made the app log
  "Failed to load perflock lib" at every start.
- Check a complete start log after larger changes: `dmesg` and `logcat -b all` right after a restart. Many harmless
  denials hide real ones, because the kernel limits how many it logs. The December 25 log had no service that
  crashed; the lines in the init files for files that do not exist are not even logged.
- The battery chip of a replacement battery can have an empty data page. The gauge then uses `K11A_custom`.
  Since December 25 it decides as soon as the chip was read. [Recheck](../evidence/replacement-battery-20261225.md).

## Not proven

A Bluetooth headset, a Miracast receiver, an NFC payment and a position fix were never tested here. Do not
list them as working. Thermal protection stays on; root modules are for diagnosis, not for the ROM.

## BPF loading on Android 17 QPR2

- `netbpfload` stops below Linux 5.15 on this version, and the phone restarts with `reboot,bpfloader-failed` until it
  returns to the old slot. Relaxing the check is not enough: `netd` always attaches the sockops program, which exists
  only for 5.15 and newer.
- `ro.bpf.kver_override` in `device_xiaomi_sm8250-common` therefore reports 5.15.200. Raise it only when the kernel has
  every function the programs of that version use. 5.15 needed `bpf_get_netns_cookie` for sock_ops
  ("Allow bpf_get_netns_cookie in BPF_PROG_TYPE_SOCK_OPS") and socket options
  ("... in BPF_PROG_TYPE_CGROUP_SOCKOPT").
- Test without installing: start the kernel with `fastboot boot`, then run the new loader and programs in a private
  mount namespace with a fresh BPF file system. Use BusyBox `mount --make-rprivate /`; the Toybox one is ignored and
  the mounts leak into the system.
- The arm64 JIT knew only the plain atomic add, although the verifier accepts all of them ("unknown atomic op code").
  "bpf, arm64: Support more atomic operations" adds the rest. 24 operations gave the right result on the phone, with and without LSE instructions.
- All 15 cgroup hooks of `netd` are attached. The wakelock timer program loads since that fix.
- Not added on purpose: `bpf_get_attach_cookie` for uprobestats (statistics that Google configures from its servers; the
  service does not run here), and the `dmabuf` and `wakeupsources` lists (need type data of the whole kernel; the second
  needs program type 31, which is `BPF_PROG_TYPE_FUSE` here). Kernel wakelocks are read from sysfs instead.
- "Failed to load BPF file" for the uprobestats programs is harmless.
