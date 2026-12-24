# Touch rate and the touch switch, December 24

POCO F3 (alioth), Focaltech 3658U, kernel 9fe168142. The chip raises one interrupt per scan, so its interrupts
were timed with `irq_handler_entry` while a finger slid in circles. No positions were recorded.

| State | Scans | Finger |
|---|---|---|
| No cable, every mode | 366 Hz, steady (9118 interrupts in 24 s) | never lost |
| PC cable, every mode | about 160 Hz, a third of the scans missing | lost once for 3.9 s |

- `bump_sample_rate` does not change the scan rate, despite its name. It sends `C1 01 1E 14 14 0A 0A` (game mode,
  30 s active, highest tolerance and tap level) and turns the edge filter off (`9C` = 0). Tested on its own, no part
  of it changed the rate.
- Register `88` reads 36 in every state, also at 160 Hz. It is not a measurement.
- The driver sets charger mode (`8B` = 1) when a cable is connected, as Xiaomi does. It is not what slows the chip:
  eight phases of 4 s with a PC cable, the finger lifted often, gave 161 to 163 Hz with the mode on and off and
  with the switch on and off. The cable itself is the likely cause; no setting found here changes it. The mode stays,
  because it protects against false touches.
- One bus read takes 0.2 to 0.6 ms, so the phone keeps up with the chip.
- `input.c` drops a report without changes. An app that counts reports sees 285 to 366 Hz from a steady 366 Hz.
  The median gap gives the real rate: 365 to 367 Hz on the same recording.

The switch reaches the chip: `C1` and `C2` go to 1, `9C` to 0, and `90` and `91` change. This survives screen off, a
game and the home screen. Sliding feels the same: rate, steadiness and share of reported scans do not differ. Taps at
the edges and light taps were not measured, so no benefit is proven. XiaomiParts sets the same values per app.

The maintainer had the switch removed on the same day, then the page that only showed the rate. Per-app touch tuning
stays and no longer waits for a global option. What was saved for the switch is deleted at the next start.
A wall charger was not tested. The driver now checks the cable after every wake, it could miss a change during sleep.
