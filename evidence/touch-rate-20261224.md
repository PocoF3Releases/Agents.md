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
- The driver sets charger mode (`8B` = 1) when a cable is connected, as Xiaomi does. Writing 0 with the cable still
  connected did not bring 366 Hz back within 3.6 s of a held finger. Whether the register or noise from the cable slows
  the chip is open. The mode stays, because it protects against false touches.
- One bus read takes 0.2 to 0.6 ms, so the phone keeps up with the chip.
- `input.c` drops a report without changes. An app that counts reports sees 285 to 366 Hz from a steady 366 Hz.
  The Touch responsiveness page now uses the median gap: 365 to 367 Hz on the same recording.

The switch keeps its name. Its description now says what it does instead of promising a higher rate.
A wall charger was not tested.
