# Alioth charge limits against the schematic — December 23, 2026

**Source-checked; nothing changed or charge-tested.** Compared the K11A main-board
schematic, our device tree and HyperOS `V816.0.5.0.TKHMIXM`. Topic owner:
[hardware reference](../memory/hardware-reference.md#open-findings).

| Limit, original battery | Ours | Stock |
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
- *Recommendation, not applied:* use stock limits for the two `K11A_GY`/`K11A_FMT`
  profiles. Board limits in `qcom,qpnp-smb5`, `usbpd_pm` and `cp_qc30` are shared
  with `K11A_custom`, so check that every charging mode, including QC3, obeys the
  profile limit. A phone with an original battery must validate it.

Ratings: [TI BQ25968](https://www.ti.com/product/bq25968),
[Hirose BM25](https://www.hirose.com/en/product/series/BM25).
