# Reference sources against our tree, December 24

`references_code` and the stock dump were read for everything that alioth uses. **Read only, nothing here was tested on
a phone** unless a commit says so.

## Fixed

| Area | Fault |
|---|---|
| Touch | Cable changes during sleep were lost, so charger mode could be wrong. Checked on the phone: corrected on wake |
| GPU | A quick close and reopen could fail, the retry waited for an error that never came |
| Camera | The boost for multi-frame photos was dropped (2.15 GHz instead of "highest") |
| Power hint | The GPU stayed awake for 10 s after a launch, stock 2 s |

## Differences left as they are

| Area | Ours | Stock | Note |
|---|---|---|---|
| Audio latency | `vendor.audio.adm.buffering.ms` 2, period multiplier 2 | 6, 3 | Check for dropouts under load first |
| Bluetooth | No transmit power limits sent to the SAR HAL | Tables per region | Radio power, needs a decision of the maintainer |
| Bluetooth codecs | LHDC V3 basic, no aptX Adaptive | LHDC 4.0, aptX Adaptive | Our encoder has to support it, flags are not enough |
| Wi-Fi | `gEnableModulatedDTIM=3`, no `roam_data_rssi_threshold_triggers` | 0, 0 | May save power and delay multicast |
| Camera | Long preview and recording locks ignored on purpose | Higher minimum clocks | Measure 4K60 and slow motion first |
| Blur | `EXPENSIVE_RENDERING` holds 587 MHz and the highest memory vote | - | Try level 2 against frame times |
| Vibration | 73/73 from the Android 11 source | 38/50 in HyperOS | Two stock sources disagree |

## Do not take

- Qualcomm's ACDB files, camera I2C settings, `fsa4480@43`, NFC antenna supply values and GPU driver: made for its reference boards or older.
- `touchfeature_v2` and its cable commands: ST and Goodix chips. The Focaltech firmware equals stock, and no source has a
  further noise setting for a cable.
- mivifwk, MiGL and `libadreno_app_profiles.so`: need services that alioth's stock does not have or we do not ship.

Touch is built from `focaltech_spi`, not `focaltech_3658u`.
