# Workhub map tables

Look up paths and responsibilities in these tables. The standalone SVGs show
how the components connect and contain selectable text.

| Workbench | Location | Used for |
| --- | --- | --- |
| Shared knowledge | `~/Agents.md`<br>`~/evo/.workhub` | Workhub checkout and the separate copy beside the Android source |
| Live Android source | `~/evo` | Selected Evolution X Android 17 build inputs |
| Historical and stock inputs | `~/references_code`<br>`~/miui/out` | Historical source searches and stock artifact comparisons |

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/workhub-hero.svg)

## Where workhub information lives

Start with the rules and current state, then follow the owner of the fact.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/knowledge-map.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Start here | [AGENTS.md](AGENTS.md) · [CURRENT_STATE.md](CURRENT_STATE.md) | Project rules, current status, and the next topic to read. |
| Find a topic | [INDEX.yaml](INDEX.yaml) · [scripts/context.py](scripts/context.py) | Find an owner or retrieve one section. |
| Technical decisions | [memory/](memory/) | Behavior, retained decisions, project history, and known limits. |
| Operational guides | [operations/](operations/) · [operations/manifests/](operations/manifests/) | Build, recovery, host setup, and the example framework override. |
| Client guidance | [references/](references/) | Shared Codex and Claude workflow and retrieval checks. |
| Current records | [state/](state/) · [state/assets/](state/assets/) | Refs, implementation, validation, releases, and release artwork. |
| Dated evidence | [evidence/](evidence/README.md) | Observations, diagnostic files, and their original scope. |
| Reserved archive | [archive/](archive/README.md) | Preservation rules and the checked archive manifest. |
| Client setup | [templates/](templates/) · [skills/](skills/) | Workspace adapters and the optional AOSP/WSL skill. |
| Project skills | [.agents/skills/](.agents/skills/) · [.claude/skills/](.claude/skills/) | Canonical skills and Claude's links to them. |
| Checks and diagnostics | [scripts/](scripts/) | Workhub checks and targeted Android audit harnesses. |
| Generated previews | [.github/assets/](.github/assets/) | SVGs embedded in the README and guides. |
| Private task records | `.codex/tasks/` | Local checkpoints for resuming a task. |

## Maintain a workhub change

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/maintenance-flow.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Edit a topic | [memory/](memory/) · [operations/](operations/) · [state/](state/) | Update the owner and link dated evidence when needed. |
| Edit a graph | [scripts/visual_map_graphs.py](scripts/visual_map_graphs.py) · [MAPS.md](MAPS.md) | Update relations or the lookup table, then regenerate the preview. |
| Check documentation | [scripts/validate_knowledge.py](scripts/validate_knowledge.py) | Verify routes, references, budgets, and preserved records. |
| Check a change | [scripts/check.py](scripts/check.py) | Run the local documentation, SVG, continuity, and test checks. |

## What lives in the Android checkout

Active build inputs under ~/evo. Use the source ledger to verify the selected Git revisions.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/source-workspaces.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Alioth product | `device/xiaomi/alioth`<br>`device/xiaomi/sm8250-common` | Product overlays, common Kona configuration, XiaomiParts and policy. |
| Vendor inputs | `vendor/xiaomi/alioth`<br>`vendor/xiaomi/sm8250-common` | Packaged firmware, calibration, HAL binaries and common prebuilts. |
| Kernel and hardware | `kernel/xiaomi/sm8250`<br>`hardware/xiaomi` | Redline board drivers, Xiaomi interfaces, haptics and Dolby services. |
| Platform and Qualcomm | `frameworks/base / frameworks/av`<br>`hardware/interfaces`<br>`hardware/qcom-caf/sm8250` | Framework services, HAL interfaces, audio, display and media. |
| USB and capture | `vendor/qcom/opensource/usb`<br>`external/tinycompress` | USB configfs and compressed audio capture. |
| Recovery and camera | `bootable/recovery`<br>`device/xiaomi/camera`<br>`vendor/xiaomi/camera` | Recovery source and local overlay runner. Finalized camera packaging and prebuilts. |

Exact refs and local overlays: state/repositories.yaml

## Historical source search

Search both prepared source snapshots in ~/references_code, then compare the live implementation in ~/evo.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/reference-indexes.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Android T | `android-t-qcom/` | Historical Android framework, native services and Qualcomm changes. |
| Qualcomm SM8250 | `LA.UM.8.12.r1-11900-sm8250.0/` | Kona-era HALs, thermal, camera and device-tree references. |
| Prepared bundle | `index/ and local .cache/` | Use the committed index slices and the automatically restored SQLite cache. |
| Search tools | `tools/repoindex workspace` | Use files to locate paths, impl for implementation hits, and source for bounded lines. |

Indexer development lives separately in ~/tools/repoindex.

## Where to look in the stock dump

DumprX layout in ~/miui. Stock artifacts are local comparison inputs for EvoX.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/stock-firmware.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Stock OTA | `~/miui/input/` | Identify the exact Alioth Global HyperOS build. |
| Service config | `out/vendor/etc/`<br>`out/vendor/bin/hw/` | Find init services, VINTF, audio policy, and vendor HAL executables. |
| Blobs and firmware | `out/vendor/lib/`<br>`out/vendor/lib64/`<br>`out/vendor/firmware/` | Compare native dependencies, firmware banks, and stock artifacts. |
| Stock apps | `out/product/`<br>`out/system/`<br>`out/system_ext/` | Find MiSound, framework archives, and user-space behavior. |
| Boot and DTBO | `out/boot/`<br>`out/vendor_boot/`<br>`out/dtbo/` | Read boot metadata, ramdisks, and the Alioth device tree. |
| EvoX comparison | `~/evo` | Match a stock ABI, config, or artifact against the selected EvoX input. |

Record the exact stock input, the current source owner, and the check performed.

## Stock, enhanced and standalone recovery

Choose the intended recovery source and keep its build and device evidence with that path.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/recovery-paths.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Stock build path | `~/evo/bootable/recovery` | The base EvoX manifest supports a stock recovery build. |
| Enhanced path | `bootable/recovery/integration/` | The optional runner checks and applies local recovery compatibility patches. |
| ROM packaging | `~/evo/out/target/product/alioth` | Recovery resources are packaged in vendor_boot with the native ROM build. |
| Standalone PBRP | [PBRP recovery topic](memory/pbrp-recovery.md) | Standalone Android 14 source and separate acceptance. The previous local path was `~/pbrp-alioth`. |

Use state/validation.md to match the recovery image to the recorded credential and install tests.

## How Codex and Claude share the workhub

Use one project history and one set of topic owners in either client.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/agent-workflow.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Codex | `AGENTS.md` | GPT-6.2 Sol follows the instruction chain for the actual working directory. |
| Claude Code | `CLAUDE.md` | Claude Opus 5.5 starts from the thin entrypoint and its shared imports. |
| Shared knowledge | `CURRENT_STATE.md / INDEX.yaml` | Find the technical owner and load the minimum evidence needed for the task. |
| Resume a task | `.codex/tasks/` | Find the exact local checkpoint and recheck its repo, revision, evidence and scope. |

Client-specific setup lives in operations/ and references/.

## From a stock artifact to the source owner

Use the same input identity throughout the comparison and record what the evidence establishes.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/research-workflow.svg)

| Step | Stage | Location | Used for |
| --- | --- | --- | --- |
| 1 | Identify | `~/miui/out` | Pin the stock artifact, partition and ABI or configuration. |
| 2 | Trace | `~/references_code` | Locate the historical interface or implementation with a bounded search. |
| 3 | Compare | `~/evo` | Check the current caller, selected implementation and packaged input. |

Record the result in the technical topic and link dated evidence when it changes a decision.

## Keep validation tied to the tested input

Follow each identity from selected source through build, device checks and publication.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/validation-flow.svg)

| Step | Stage | Location | Used for |
| --- | --- | --- | --- |
| 1 | Source | `state/repositories.yaml` | Record the exact component refs, local overlays, and manifest. |
| 2 | Build | `~/evo/out/target/product/alioth` | Match the artifact and hash to the build source snapshot. |
| 3 | Device | `state/validation.md`<br>`evidence/` | Record the installed or temporary image and what was tested. |
| 4 | Publication | `state/releases.md` | Bind release notes and publication to the confirmed artifact. |

Keep user confirmation and runtime scope with the evidence for that exact build.

## Where project history stays useful

Follow milestones to their evidence and the current source that still implements the decision.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/history-map.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Milestones | `memory/project-history.md` | Start with the date, the decision and the topic that owns it. |
| Retained decisions | `memory/final-investigations.md` | Find the accepted approach, boundaries and reasons earlier approaches were parked. |
| Dated observations | `evidence/README.md` | Find the actual observation or test and read its original scope. |
| Current code | `state/implementation-commits.md` | Follow verified source links. Preserve older IDs with their evidence. |

Update the technical topic and link new evidence when later work changes a decision.

## Where XiaomiParts controls are implemented

The control shown in Settings depends on the packaged interface, service and device driver.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/device-controls.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Settings and policy | `device/xiaomi/sm8250-common/parts` | XiaomiParts screens, per-app profiles, refresh, thermal and touch control. |
| Product overlays | `device/xiaomi/alioth` | Alioth-specific UI defaults and capability choices. |
| Interface and HAL | `hardware/xiaomi`<br>`vendor/xiaomi/sm8250-common` | Xiaomi HIDL contracts and the packaged TouchFeature HAL. |
| Runtime backends | `kernel/xiaomi/sm8250 / vendor/etc` | Touch mode handling lives in the driver. Vendor policy supplies thermal tuning. |

Use the Parts evidence to separate host tests, packaged APKs and hardware checks.

## Where Dolby and MiSound behavior lives

Track product configuration, control policy, the active effect, and the audio HAL separately.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/audio-stack.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Product and controls | `device/xiaomi/alioth`<br>`device/xiaomi/sm8250-common` | XiaomiParts, headset choices, audio policy and effect registration. |
| Dolby controller | `hardware/xiaomi/dolby` | Settings and DAP state, game eligibility, and route changes. |
| Framework and HAL | `frameworks/av`<br>`hardware/qcom-caf/sm8250/audio` | AudioFlinger effect ownership and Qualcomm playback/capture integration. |
| Vendor effect and DSP | `vendor/xiaomi/sm8250-common`<br>`vendor/xiaomi/alioth` | Patched MiSound binary, board DSP resources and factory calibration. |

For stock comparisons, start at ~/miui/out/vendor/etc/audio_effects.xml.

## How an Android vibration reaches AW8697

Android effects and primitives run through the standalone Xiaomi AIDL service and Alioth driver.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/haptics-path.svg)

| Step | Stage | Location | Used for |
| --- | --- | --- | --- |
| 1 | Android request | `Vibrator / IVibrator` | System UI and apps issue an effect, primitive or timed vibration. |
| 2 | Xiaomi AIDL HAL | `hardware/xiaomi/vibrator/aw8697` | Map requests to supported effects, waveform playback and duration. |
| 3 | Alioth driver | `kernel/xiaomi/sm8250` | The AW8697 driver controls playback using packaged vendor firmware. |

Stock firmware comparison: ~/miui/out/vendor/firmware and vendor/xiaomi/alioth.

## Where the finalized camera is packaged

Use the paired device and vendor inputs to locate camera packaging, ABI and dated validation.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/camera-packaging.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Product integration | `device/xiaomi/camera` | Product integration, APK adaptation, and compatibility work. |
| Required prebuilts | `vendor/xiaomi/camera` | MiuiCamera APK and vendor modules. |
| Installed app | `/system/priv-app/MiuiCamera/` | Platform-signed ROM delivery for the accepted camera integration. |
| Reference and checks | `~/miui/out`<br>`state/validation.md#v-camera` | Use stock as ABI evidence and retain the scoped camera-mode test results. |

## Display and graphics ownership

Refresh policy, composition, kernel display, and userspace graphics are distinct layers.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/display-graphics.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Device policy | `device/xiaomi/alioth`<br>`device/xiaomi/sm8250-common` | Board defaults, refresh overrides and XiaomiParts choices. |
| Composition | `frameworks/native`<br>`hardware/qcom-caf/sm8250/display` | SurfaceFlinger and the Qualcomm display composer and gralloc. |
| Kernel and vendor | `kernel/xiaomi/sm8250`<br>`vendor/xiaomi/sm8250-common` | DRM and KGSL drivers, plus Alioth-compatible GPU userspace and firmware. |
| Comparison evidence | `memory/gaming-graphics.md / evidence/` | Find the tested refresh and rendering limits, including parked trials. |

## Kernel, board init and framework ownership

Locate the owner of supported platform behavior before changing the kernel or Android policy.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/kernel-platform.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Kernel and defconfig | `kernel/xiaomi/sm8250` | Redline boards, touchscreen, DRM, charging, and other driver implementations. |
| Board and rootdir | `device/xiaomi/alioth`<br>`device/xiaomi/sm8250-common` | Product properties, init services, SELinux, board and build configuration. |
| Framework and interfaces | `frameworks/base / frameworks/av`<br>`hardware/interfaces` | Android services, audio effects and stable HAL contracts. |
| Hardware and USB | `hardware/xiaomi`<br>`vendor/qcom/opensource/usb` | Xiaomi service implementations and the Qualcomm gadget layer. |

Use the source ledger for revisions and the validation register for what reached the phone.

## What runs on Windows and in WSL

Choose the right host and tool for the live source, existing artifacts, or device checks.

[Standalone SVG](https://raw.githubusercontent.com/PocoF3Releases/Agents.md/main/.github/assets/tooling-map.svg)

| Area | Location | Used for |
| --- | --- | --- |
| Desktop clients | `Windows`<br>`Codex / Claude Code` | Use the active client and check which tools it exposes. |
| Source tools | `Ubuntu WSL`<br>`~/evo` | Use Git, Repo, ripgrep, and the checkout toolchain. |
| Reference tools | `~/references_code`<br>`~/miui/out` | Search historical source and inspect extracted stock binaries or configs. |
| Device and output | `ADB / fastboot`<br>`~/evo/out` | Match the image to the intended check and keep one ADB server owner. |

See the host and Android tooling guides for checked commands and recovery steps.
