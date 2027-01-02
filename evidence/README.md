# Evidence by topic

![Evidence workflow](../.github/assets/validation-flow.svg)

Use the [project history](../memory/project-history.md) to find the milestone and
the [validation register](../state/validation.md) to find the checks for an exact
source or artifact. These records contain the shareable observations and their
scope. Raw logs, stock dumps, and private device material remain local.
Commit links in old records can point to replaced commits, and some old repositories no longer exist.

## Source, recovery and installed ROM

| Record | Scope |
| --- | --- |
| [December 24 full recheck](full-recheck-20261224.md) | Every area, harmless messages, traps |
| [December 24 user controls](user-controls-20261224.md) | Switches for protections, thermal profiles, temperature formula |
| [December 24 DC dimming](dc-dimming-20261224.md) | Lost dark shades, fix, how stock dims |
| [December 24 reference survey](reference-survey-20261224.md) | `references_code` and stock against ours |
| [December 24 brightness and system](device-recheck-20261224.md) | Brightness range, heat dimming, proximity, sensors |
| [December 24 automatic profiles](automatic-profiles-20261224.md) | Order, signals, tests |
| [December 24 touch rate](touch-rate-20261224.md) | Real scan rate, the removed switch |
| [December 24 refresh colours](display-refresh-20261224.md) | 60 to 120 Hz colour shift, power-off alarm |
| [December 23 Android check](android-audit-20261223.md) | Audio, video, sensors, sleep, known crashes |
| [December 23 components](components-20261223.md) | Speakers, microphones, harmless kernel messages |
| [December 23 GNSS](gnss-20261223.md) | Antenna paths, settings against stock |
| [December 23 Wi-Fi speed](wifi-speed-20261223.md) | Slow downloads and the ACK spacing fix |
| [Hidden costs, January 1](hidden-costs-20270101.md) | Unread driver logs, app compression, memory cleanup, and suspects that cost nothing |
| [Clock reads, January 1](clock-trap-20270101.md) | Why Chrome entered the kernel so often, kernel fix, advice for other 4.19 devices |
| [Glass rework, December 31](glass-20261231.md) | Review, fixes and F3 test of the glass pull requests, with pictures and speed |
| [Fixes of January 1](fixes-20270101.md) | F3 test of the fixes for clocks, Pulse, album art, background work and the app sandbox, with pictures |
| [Fixes of January 2](fixes-20270102.md) | F3 test of charging animations, battery bar, ColorOS sizes, access from other apps and A-GPS, with pictures |
| [OEM styles, January 2](oem-styles-20270102.md) | Our styles compared with real HyperOS firmware, with renders |
| [December 22 release](release-smoke-20261222.md) | Phone checks, USB restart fix |
| [December 22 merged requests](upstream-prs-20261222.md) | What Evolution X took over |
| [December 23 charge limits](charge-limits-20261223.md) | Charger, socket and battery ratings against our limits |
| [December 22 camera, thermal and USB](camera-thermal-usb-20261222.md) | Camera options, portrait memory leak, gaming limits, USB source loop |
| [December 22 frame spikes and checkers](frame-spikes-and-checkers-20261222.md) | Refresh rate switching as the cause of lag, checker results |
| [December 22 settings UI review](settings-ui-review-20261222.md) | XiaomiParts and Dolby pages on a phone, dropped theme |
| [December 22 Android 17 interface audit](android17-interface-audit-20261222.md) | What Android 17 asks of kernel and HALs, fixes, open tests |
| [December 22 thermal screens, overlays and recorder](thermal-ui-overlay-recorder-20261222.md) | Thermal policy facts, overlay and prop check, restored recorder options |
| [December 21 audio, camera and boost review](audio-camera-boost-review-20261221.md) | Volume curves, camera boosts, power hints and cpusets against stock |
| [December 21 reference review](reference-review-20261221.md) | WFD startup trace, touch and speaker calibration contracts |
| [December 21 Alioth source resync](source-refresh-20261221.md) | Torch and Dolby fixes, root installers, game audio, Audio HAL 6.0 |
| [December 19 Alioth source resync and publication](source-refresh-20261219.md) | Fork rebases, attribution normalization, recovery series refresh and replay |
| [December 6 maintained-repository audit](maintained-repos-20261206.md) | Selected refs, fork changes and host checks |
| [December 6 ROM device check](daybreak-20261205.md#rom-device-check-december-6-rebuild) | Targeted Android checks |
| [Recording blur, November 12](source-refresh-20261112.md) | How blur is turned off during a recording, tests |
| [Native A17 recovery/full OTA](evox-native-recovery-20261014.md) | Fresh user build, secure OTA, FBE and restoration |
| [Changelog audit of October 9](changelog-audit-20261009.md) | Which feature came from which repository for the first release |
| [Post-sync sources](post-sync-source-audit-20261011.json) | Maintained fork head verification |

## Audio, device UX and graphics

| Record | Scope |
| --- | --- |
| [Maximum-FPS recording](max-fps-recording-20261112.md) | Codec bounds, legacy/Compose plumbing and independent blur preferences; no new defect found |
| [Parts full-topic review, November 12](parts-full-review-20261112.md) | Dated source, module, host and temporary device review |
| [Dolby VoIP re-entry](dolby-voip-reentry-20261112.md) | Matched native queue-delay reproduction, independent quiet-window guard and verified recovery |
| [Audio features, November 12](alioth-audio-features-20261112.md) | Published MiSound/Dolby controls and native scene preservation, queued-write correction and bounded phone acceptance |
| [Audio Java/native closure](audio-framework-closure-20261025.md) | Exact bytecode recovery, native coverage, phone checks and optional headphone gaps |
| [Permission audit](permissions-audit-20261101.md) | A17 privapp/default-grant cross-check, dead-entry removals, retained limits |
| [Parts Kotlin review](parts-review-20261101.md) | Full Parts source review, single resume-refresh fix, APK bind-mount check |
| [MiSound parameters](misound-params-20261101.md) | Native ID map, stock presets/EQ range, custom EQ device check, coexistence decision |
| [Dolby DAP parameters](dolby-dap-params-20261031.md) | Stock ID map, QDSP keys, new switches and retained limits |
| [Thermal HAL decision](thermal-hal-decision-20261031.md) | Stock Kona table RE, mi_thermald ownership, no-HAL rationale |
| [Battery thermistor](battery-thermistor-20261031.md) | Replacement-pack ~85 kΩ excess, JEITA consequence, fix constraints |
| [Replacement battery recheck](replacement-battery-20261225.md) | Eight fixes: learning, fast-charge mode, cold protection, profile choice |
| [First checks of QPR2 on the phone](qpr2-first-start-20261226.md) | Startup, network, apps, recording, camera; open hand tests |
| [Subsystem inventory](subsystem-inventory-20261025.md) | 105-entry map, source/build counts, SKU and hardware distinctions |
| [Cancelled Turnip evaluation](turnip-evaluation-20261025.md) | Actual driver selection, tests, slowdown, uncertainty and stock restoration |
| [Haptics, 2026-11-05](haptics/2026-11-05.md) | Device overlays, framework interpretation of duration patterns, and native regressions |
| [Haptics, 2026-11-02](haptics/2026-11-02.md) | Scoped package and VTS checks, installed-asset differences, and temporary device checks |
| [Haptics, 2026-11-01](haptics/2026-11-01.md) | Stock service/framework RE, .bin library map, HyperOS palette, new primitives |
| [Haptics, 2026-10-04](haptics/2026-10-04.md) | Temporary final candidate, stock composition, PCM/AAC scope and restoration |
| [Haptics, 2026-09-30](haptics/2026-09-30.md) | Installed baseline, corrected candidate, stock gains and user acceptance |
| [AC-4 diagnostic](ac4/README.md) | Reusable decoder test and recorded PCM result |
| [Sound enhancements screenshot, October 14](assets/evox-sound-enhancements-20261014.png) | Saved appearance of the audio settings |
| [Parts and Dolby UI](device-20261010.md) | Final sizing, icons, phone checks and production history cleanup |
| [MiSound worker and recovery](legacy-hardware-research-20261011.json) | Final source, APK identity, saved settings, tiles and audioserver recovery |
| [Translations](production-final-translations-20261011.json) | Historical resource audit, placeholders and canonical names |

## Repository and platform decisions

| Record | Scope |
| --- | --- |
| [Daybreak security review, December 4–5](daybreak-20261205.md) | 33 findings: 28 Fixed, 5 Won't fix; fixes, approvals, device acceptance and limits |
| [November source history rework](history-rework-20261122.md) | Retained commits, branch cleanup and verification boundaries |
| [Superseded implementation links](implementation-links-superseded-20261206.md) | Historical commit IDs replaced by verified current anchors |
| [Legacy OpenAI attribution variants](attribution-variants-20261114.md) | 69 own credit corrections, unchanged source/ancestry and exact-tree link aliases |
| [VINTF compatibility](vintf-compatibility-20261011.json) | Selected metadata and generated kernel configuration; no full ROM certification |
| [Compatible Gerrit changes](lineage-gerrit-applied-20261011.json) | IWLAN, fingerprint and flashlight component checks |
| [Kernel WBT removal](wbt-removal-20261011.json) | Authorship-preserving import and separate defconfig regeneration |
| [Workhub review](workhub-review-20261011.md) | Standards/spec corrections, official guidance and network limits |
| [Archive skeleton](../archive/README.md) | Empty reserved structure; no hidden evidence files |

## Add an evidence record

File a dated record when reproducible diagnostics, an artifact identity, or a
test result changes a decision. Link it from its topic owner and this index
when it improves discovery. Keep the exact observed bytes of runtime strings
and old identifiers. Use the [implementation index](../state/implementation-commits.md)
for active source links and [workhub maintenance](../operations/maintenance.md)
for fact ownership and privacy.
