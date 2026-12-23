# Alioth charge limits against the schematic — December 23, 2026

**Decision: keep 4.46 V and 6 A. Do not lower Alioth to 4.35 V.** Source-checked
against the K11A main-board schematic, HyperOS `V816.0.5.0.TKHMIXM` and other public
Alioth kernels. No limit was changed on a phone. Topic owner:
[hardware reference](../memory/hardware-reference.md#open-findings).

| Source | Voltage | Current |
| --- | --- | --- |
| Our kernel and LineageOS 21, 22.2, 23.0 | 4.46 V, normal charging 4.45 V | 6 A |
| Nine more public Alioth kernels and two device-tree repositories | 4.44 to 4.46 V | 4.6 to 6 A |
| Original BM4Y label | 4.45 V charge limit | - |
| HyperOS `V816.0.5.0` | 4.35 V | 4.92 A |

4.35 V is a deliberate partial charge, not this battery's full charge. A local commit
that copied it was dropped before publication, at the maintainer's direction.

## Hardware

- *The board is not the reason.* One BQ25968 feeds the battery (schematic page
  51); TI recommends at most 6 A, so 6 A has no spare margin. The BM25 battery
  socket (page 52) is rated 10 A by Hirose. Stock kept the same charge-pump
  protection: 4.525 V battery and 3.75 A input.
- *Battery current protection is software only.* The pump's `SRP`/`SRN` sense pins
  are grounded, so its battery over-current check stays disabled, as on stock.
  The fuel gauge measures current through the 2 mOhm `R5405`.
- *Only Alioth was lowered.* The other Xiaomi overlays in that firmware that set
  board limits keep 4.45 V or more and 6 A or more. This points to the BM4Y
  battery, but Xiaomi's reason is not documented.
- *Label:* 4.45 V. The fast-charge limit is 10 mV above it, as Xiaomi's source and
  LineageOS have it.

## Replacement batteries

- *The ID resistor is on the main board.* `R5404` (100 kOhm, page 52) connects the
  PMIC `BATT_ID` pin to ground and does not reach the battery socket. Every pack
  reads about 100 kOhm. Only the 1-wire chip on GPIO 25 (`S_IO`/`S_IF`) identifies one.
- *Thermistor.* The board adds only 100 Ohm (`R5425`) in the battery thermistor line,
  so the roughly 85 kOhm excess measured in October is in that pack, not the board.
  Keep the [board-sensor temperature floor](battery-thermistor-20261031.md).
- *The observed pack* has a chip with Xiaomi's identifiers, but its vendor byte is
  blank. The driver therefore selects `K11A_custom`.
- *Limits stay as they were:* 4.45 V and 6 A for `K11A_custom`. The 5000 mAh profile
  names 4.48 V, but the board node caps every pack at 4.46 V. An unidentified pack's
  own rating is unknown; check its label. A lower printed limit takes priority.

Ratings: [TI BQ25968](https://www.ti.com/product/bq25968),
[Hirose BM25](https://www.hirose.com/en/product/series/BM25).
[LineageOS Alioth limits](https://github.com/LineageOS/android_kernel_xiaomi_sm8250/blob/lineage-23.0/arch/arm64/boot/dts/vendor/qcom/alioth-sm8250.dtsi).
