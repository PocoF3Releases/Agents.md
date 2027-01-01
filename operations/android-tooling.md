# Android tools and reverse-engineering recovery

![Windows and WSL tools](../.github/assets/tooling-map.svg)

The tool table was checked on January 2, 2027. `~/tools/env.sh`, sourced by `~/.bashrc`, adds `~/tools/bin` and the LLVM of the checkout at the end of the path, and `romclang` puts that Clang first for one shell. Use [workstation recovery](workstation-recovery.md) for backups and source setup. Set command paths explicitly and inspect existing destinations before replacing files.

[Source/tool verification record](../evidence/source-tools-20261023.json).

## Current verified analysis tools

| Tool | Installed version / location | Check |
| --- | --- | --- |
| cppcheck, Prettier, Ruff, ShellCheck, yamllint | `~/.local/bin` | Source checks |
| JADX 1.5.7, Apktool 3.1.0, baksmali and smali 3.0.10, Vineflower 1.12.0, ripgrep 16.0.0 | `~/tools/bin` | Downloads match the digests on GitHub; each prints its version |
| samloader 3.0.0, payload-dumper-go 2.1.0, `fsck.erofs`, `lpunpack`, `magiskboot` | `~/tools/bin` | Unpacking firmware |
| Ghidra 12.2, detekt 1.23.8 | `ghidra-headless` and `detekt` in `~/tools/bin` | Check that the download in `~/tools/dl` is complete first; detekt has no digest |
| Python: lief, capstone, pyelftools, pycryptodome, protobuf, lz4, Pillow, numpy | `re-python` (`~/tools/venv`) | Import test passes |
| aapt2, apksigner, dexdump | `~/tools/bin`, from the checkout | Version prints |
| TShark, Binwalk | Not installed | Need `sudo apt` |
| LLVM tools | Checkout `llvm-binutils-stable` | `llvm-objdump --version` passes |

Check a downloaded release against the digest on GitHub. Ghidra 12.2 needs JDK 25; the checkout has it at `~/synkaeon/prebuilts/jdk/jdk25/linux-x86`, to be set in Ghidra's `support/launch.properties`. JADX 1.5.7 works with `jdk21` beside it. Do not replace the global Java or compiler.

The [Leanrea skill](../.agents/skills/leanrea/SKILL.md) is available in Codex user skills and this workhub; [license/provenance](../.agents/skills/leanrea/PROVENANCE.md). Use the installed Android QA/performance skills for emulator/device evidence, the kernel skill only for kernel/driver work, and Review for requested reviews. These existing plugins need no duplicate install.

## Context7 and tool selection

Context7 is an on-demand documentation service, not a repository or skill catalogue. Native tools are `mcp__context7__resolve_library_id` and `mcp__context7__query_docs`; connector equivalents may also be present. Resolve once per library, then reuse the ID and a supported major-version scope. This check resolved JADX to `/skylot/jadx`; one query covered the 1.5 runtime/version command. The unversioned result is not a pinned 1.5 documentation snapshot; release metadata and local binary checks establish the installed version. Send no private code, credentials or device logs to documentation services.

Select skills by task and explicitly reread their bodies after compaction. [Resume entrypoint](../.agents/skills/alioth-resume/SKILL.md) restores only the required topic. Tool availability does not establish installation or successful runtime acceptance.

## Build environment

```bash
export ANDROID_ROOT="$HOME/evo"
cd "$ANDROID_ROOT"
source build/envsetup.sh
lunch
```

Choose the product/release/**user** combination offered by that checkout. Do not start a build merely to restore tools.

For this checkout preserve `lineage_alioth-cp4a-user`. Full ROM builds require
current authorization. The maintainer's release workflow is `. build/envsetup.sh
&& lunch lineage_alioth-cp4a-user && m installclean && m synkaeon`; development
and fix rebuilds omit `m installclean`. Do not clean output on every iteration.
Use `repo sync --force-sync -j50` only for authorized sync. Keep build parallelism
separate: the verified full build used `NINJA_ARGS="--local_jobs 8 -k 0"` and
`NINJA_HIGHMEM_NUM_JOBS=2`. Inspect actual graph/resources; module requests can
expand into core dependencies. Pause unauthorized expansion rather than assuming
a dry-run count bounds the real work.

The working tree supplies build JDK/toolchains. Do not change global Java or compiler symlinks to make an analysis tool start. For haptics-only builds, after an appropriate user lunch, the production target is `android.hardware.vibrator-service.xiaomi_aw8697`. The old device-test target was removed; do not request it from the current tree. A target build still needs source/build prerequisites and authorization; it does not validate a complete image.

## Android Clang and LLVM

The HAL and the kernel use Clang r596125. The kernel version is set in `device/xiaomi/sm8250-common/BoardConfigCommon.mk`; check there, not by folder order.

```bash
export ANDROID_ROOT="$HOME/evo"
export CLANG_REV=clang-r596125
export LLVM_BIN="$ANDROID_ROOT/prebuilts/clang/host/linux-x86/$CLANG_REV/bin"
test -x "$LLVM_BIN/llvm-readelf" || exit 1
"$LLVM_BIN/clang" --version
"$LLVM_BIN/llvm-readelf" -h -d -n path/to/library.so
"$LLVM_BIN/llvm-nm" -D --defined-only path/to/library.so
"$LLVM_BIN/llvm-objdump" -d --demangle path/to/library.so
sha256sum path/to/library.so
```

For convenient relinking, keep these exports in a private, reviewable environment file and source it only in analysis shells. Change ANDROID_ROOT/CLANG_REV after reinstall. Prefer explicit tool paths; if creating aliases or symlinks, use a dedicated user-owned bin directory and replace only links you own. Never overwrite `/usr/bin/clang`, Android prebuilt contents or an existing real directory. Ghidra does not require replacing its bundled decompiler with Android LLVM.

## Ghidra and APK analysis

Both are in `~/tools`, outside the source tree. Firmware for comparison is in folders named by codename, such as `~/stallion/out`, which is the Pixel 10a that SettingsGoogle and SystemUIGoogle come from. Official distributions and setup references: [Ghidra releases](https://github.com/NationalSecurityAgency/ghidra/releases), [JADX releases](https://github.com/skylot/jadx/releases), [Ghidra setup](https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GettingStarted.md).

Analyze only copies in a new private directory. Do not publish proprietary APKs, ELF files, credentials or extracted personal data. Copy SQLite WAL companions before opening a database read-only. Decompiler output is a hypothesis: verify ABI, relocations, callers and instruction bytes against the exact binary. Headless startup is not a completed decompilation test. Keep saved projects before version upgrades.

## ADB, fastboot and root boundary

October 14 native-recovery work used Windows `D:/platform-tools/adb.exe` and
`fastboot.exe`; WSL invokes the same Windows owner. A large transfer failure was
recovered with a hash-verified local Windows image and `fastboot -S 32M`.
Preserve the full image/AVB footer; do not truncate padded images. Verify the actual
bootloader, product and slot first. This is not a universal USB-driver/kernel fix.
If Windows sees an ADB interface but no transport, restarting the same Windows
ADB server recovered it. Secure shell authorization is separate.


On this PC Windows owns the USB device: call `/mnt/d/platform-tools/adb.exe` from WSL, as in [device testing](device-testing.md). Linux `/usr/bin/adb` also exists and sees nothing. Choose one owner; competing servers or USB passthrough often explain an empty device list. Set an explicit private path to Windows `adb.exe` when calling it from WSL. After reinstall, accept the on-phone debugging authorization; do not publish its serial.

The temporary haptics test also showed that a bind from a nosuid data mount can prevent a vendor HAL from starting. Its [tested deployment record](../evidence/haptics/2026-09-30.md#temporary-deployment-and-recovery) used an isolated executable tmpfs; do not weaken SELinux or global mount flags to work around it.

For native Linux USB access, follow [Microsoft usbipd guidance](https://learn.microsoft.com/en-us/windows/wsl/connect-usb): identify the bus with `usbipd list`, bind as administrator, then `usbipd attach --wsl --busid <bus-id>`. This removes the device from ordinary Windows ownership until detached. Recheck `adb devices -l`; fastboot is a separate USB mode and may need reattachment. Avoid exposing the ADB server on the network merely to bridge WSL.

Use `adb shell getprop ro.build.fingerprint`, `uname`, hashes and service state to identify the installed build before interpreting logs. Root permits research and temporary deployment; production changes belong in source, DAC/SELinux, init and build integration. Magisk bind mounts are temporary and can mask packaged files. Do not flash a stale `out/` image; verify hash, target device, partition/slot and authorization first.

## Reference data

For source indexing, use the dedicated [repoindex guide](repoindex.md). repoindex is unrelated to Android Repo or Gerrit repopick.

Reference locations: `~/miui/out` (Alioth stock) and `~/myron/out`. Older notes also name `~/munch`, `~/oneplus9r`, `~/alioth-r-oss` and its device tree; they are not on this PC any more. These are optional local conventions, not files hosted by this knowledge repo. Preserve firmware version/hashes with private dump backups. Public reference code is indexed in the source map. Reacquire only a needed artifact from its verified source if a backup is missing; do not silently substitute a newer OEM dump.

## Host utility setup

For missing search, JSON, Python and shell-check tools on Windows/Ubuntu, use
[Host tooling](host-tooling.md). Inventory first and keep Python tools isolated.

## Recorded haptics tools

October 4: Android NDK r30 compiled the renderer; it is not installed now. HAL checks used
exact vendor flags/r596125 and isolated `out/haptics-validation/` outputs;
normal ROM configuration was preserved. [Scope](../evidence/haptics/2026-10-04.md).
