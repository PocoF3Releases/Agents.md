# Graphics, refresh rate and games

![Display stack](../.github/assets/display-graphics.svg)

Checked against source and phone on December 24, 2026.

| Fact | Value |
| --- | --- |
| Graphics chip | Adreno 650, 305 to 670 MHz |
| Driver | Stock V@0502.0 (2021-10-04) with KGSL, Vulkan 1.1, no sparse support |
| Panel | E4 AMOLED, 1080 x 2400, 60 and 120 Hz |
| Refresh policy | `device/xiaomi/alioth/rro_overlays/FrameworkResOverlayDevice`, `ro.surface_flinger.*` in `vendor.prop` |
| Composer | `hardware/qcom-caf/sm8250-xiaomi/display` |

## Refresh rate and colour

- The panel shows slightly different colours and light at 60 and 120 Hz. That is the panel, not a setting: our
  mode commands equal stock. The difference changes sign with brightness, so one factor cannot correct it.
  [Measurement](../evidence/display-refresh-20261224.md).
- Therefore 120 Hz is held below brightness 28 of 255 (stock's cutoff, 876 of 8191). Above it the rate falls to
  60 Hz about 1.5 to 2 s after a touch. 60 Hz by choice and Battery Saver still work.
- The rule is only used if `config_defaultPeakRefreshRate` or the default rate is set. With both at 0 Android
  ignores it without a message, as it did until December 24. Check `mRefreshRateChangeable` and
  `mLowDisplayBrightnessThresholds` in `dumpsys display`.
- 90 Hz is removed on purpose. Stock has the timing but does not offer it.
- The `flat` panel command and stock calibration files do not fix the difference.
  [Rejected attempts](../evidence/displayfeature-evaluation-20261028.md).

## Smoothness

- Switching between 60 and 120 Hz was the main cause of visible stutter, not the processor.
  [Frame measurements](../evidence/frame-spikes-and-checkers-20261222.md).
- 120 Hz uses a shorter latency budget; 60 Hz keeps the original one, because a shorter budget failed under
  load. [Timing](../evidence/display-timing-20261024.md).
- A queue that stayed late after 120 to 60 Hz is handled by Android's multi-step recovery, enabled in the
  release configuration. [Test](../evidence/display-recovery-20261025.md).

## Graphics driver

Stock firmware and libraries stay. Our kernel adds correct memory accounting, the `gpu_mem_total` trace events for
Perfetto, and KGSL fixes from Qualcomm.
[Audit](../evidence/adreno-audit-20261024.md) · [kernel part](../evidence/kernel-gpu-audit-20261026.md) ·
[KGSL](../evidence/kgsl-backports-20261028.md) · [test tools](../scripts/adreno-audit/README.md).
A GPU fault shows as a `kgsl` page fault in `dmesg`.

## Tried and stopped

Do not start these again without a new request.

| Idea | Result |
| --- | --- |
| Turnip (Mesa) in Endfield | Loaded, but clearly slower than stock. No proof that it cures page faults. [Tests](../evidence/turnip-evaluation-20261025.md) |
| OnePlus 9R driver V@0502.46 | Same generation, other build. Matching dependencies do not prove that it works with our KGSL; no controlled gain |
| Myron "Smart Frame Rate" | Needs a Novatek display chip (`support_dual_dpu=NT`) that Alioth does not have |
| Sources for IQ-8275 | Other GPU firmware and a Linux user space; [comparison only](../evidence/iq8275-research-20261028.md) |
| Raising the panel above 120 Hz | Not accepted |

No setting that gives every game more frames, unlocks 120 FPS or creates frames is known. Two things do change games:
the [thermal profile](xiaomiparts-device-ux.md#thermal-profiles) decides how long full speed lasts, and touch
tuning changes the response. Measure with the same scene, brightness, temperature and
shader cache, and compare in turns.
