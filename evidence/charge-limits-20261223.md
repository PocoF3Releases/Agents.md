# Alioth charge limits against the schematic — December 23, 2026

**Source-checked and device tree built; not charge-tested, installed or published.** Compared the K11A main-board
schematic, our device tree and HyperOS `V816.0.5.0.TKHMIXM`. Topic owner:
[hardware reference](../memory/hardware-reference.md#open-findings).

| Limit | Before | Stock, now applied |
| --- | --- | --- |
| Voltage, fast charge / normal | 4.46 / 4.45 V | 4.35 / 4.35 V |
| Current | 6 A | 4.92 A |
| QC3 voltage | 4.42 V | 4.35 V |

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
- *Label:* 4.45 V. Our fast-charge limit is 10 mV above it.

## Replacement batteries

- *The ID resistor is on the main board.* `R5404` (100 kOhm, page 52) connects the
  PMIC `BATT_ID` pin to ground and does not reach the battery socket. Every pack
  reads about 100 kOhm. Only the 1-wire chip on GPIO 25 (`S_IO`/`S_IF`) identifies one.
- *Thermistor.* The board adds only 100 Ohm (`R5425`) in the battery thermistor line,
  so the roughly 85 kOhm excess measured in October is in that pack, not the board.
  Keep the [board-sensor temperature floor](battery-thermistor-20261031.md).
- *The observed pack* has a chip with Xiaomi's identifiers, but its vendor byte is
  blank. The driver therefore selects `K11A_custom`.
- *Stock uses its original-battery profile for unidentified packs.* Our replacement
  profile (4.45 V, 6 A) and 5000 mAh profile (4.48 V, 6 A) were more permissive.

## Applied change

The local kernel commit sets the board nodes and all four profiles to stock values.
The merged tree has no remaining charging-limit difference. Remaining differences are
the replacement-pack temperature, capacity and selection properties, plus a repeated
last charge step: the driver reads three, stock has two, and an empty entry would
request 0 V. Gauge data is unchanged. Expect less capacity per charge; the amount
is unmeasured. Test a full charge, the reported percentage, PD and QC3.

Ratings: [TI BQ25968](https://www.ti.com/product/bq25968),
[Hirose BM25](https://www.hirose.com/en/product/series/BM25).
