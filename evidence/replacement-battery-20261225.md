# Replacement battery recheck — 2026-12-25

**Partly tested on the phone (December 26).** The pack is identified as `K11A_custom` 3.7 s after the kernel starts and
fast-charge mode stays 0 on USB. Charging with a PD charger and a full learning cycle are still open.

The maintainer's phone has a replacement pack. Read on the December 22 build: ID resistor 98.9 kΩ, chip
authentic, data page 0 all `ff`, profile `K11A_custom`, learned capacity 4513 of 4520 mAh, 32 cycles,
full at 4.435 V (limit 4.45 V), reported temperature equal to the board sensors.

## What was wrong

| Problem | Effect | Fix in `kernel_xiaomi_sm8250` |
| --- | --- | --- |
| Capacity learning used the pack's own thermistor, which reads about 13 °C at 25 °C. Learning stops below 15 °C | Learning hardly ever finished | `5902187a3dc9` |
| An authenticated charger switched on fast-charge mode (FFC). Voltage stayed 4.45 V, but charging ended at 755 mA, or 888 mA when warm, instead of 220 mA | Pack left several percent short, learning misled | `780d95273317` |
| Reported temperature was the hottest board sensor. The charger heats within a minute | A cold phone was charged at full current | `4a99609be628` |
| The profile was chosen after four retries, 8 s after start, although the chip had been read after 3.7 s. A late answer of the chip was ignored | Slow start of the gauge; a genuine pack could count as a replacement for one boot | `beffb94f56f5` |
| Retry counter and chip data were kept after the pack was disconnected | A new pack was judged by the old one | `303a64e88b15` |
| If the gauge never named a profile, loading the charge rules gave up after 100 s | No temperature limits for charging | `00fdde28f435` |
| Nothing reset the cycle counter for a new pack | Wrong cycle count after a swap | `d885db6ab7f1` |
| Before the profile was known, the charge pump code sent a request to the charger twice a second | Needless PD traffic at start | `3366fb4f02d0` |

## Rules that follow

- A replacement pack never uses fast-charge mode. Outside that mode the charger allows 4.8 A, not 6 A.
- Below 15 °C the coldest of `quiet_therm` and `charger_therm0` is reported, above it the hottest.
- The gauge runs on the profile already in its memory while it waits; the custom profile has the same data as FMT,
  so no reload happens at start. Keep those bytes identical.
- `capacity_learning` in the gauge's sysfs folder counts updates since the start only. `last_error=-34` means that
  the last charge was too short to learn from.

## Checked and correct

No path charges the pack above 4.45 V once the fallback is chosen: the float voltage is a minimum vote, the charge
pump limit is the lower of its own and the profile's, and failed reads disable the pump.

## Left to the maintainer

- `charger_therm0` reaches 48 °C during 33 W charging before the cell does, which reduces the current early.
- Learned capacity may fall 10 % per charge but rise only 2 %, and has no lower limit.
- The pack authenticates, so it is not limited by the 2 A rule for packs that fail authentication.

## To test on the phone

`fastcharge_mode` 0 on a PD charger;
charging ends near 220 mA; `successful_updates` rises after a charge from below 50 %.
