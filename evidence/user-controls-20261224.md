# User controls for protections and thermal profiles, 24 December 2026

Rule from the maintainer: users ran without these protections for years, so everything the device does on
its own needs a switch that works without root, where that is possible.

## What has a switch

| Protection or behaviour | Where | Default |
|---|---|---|
| Dimming the screen when hot | Settings, Display, Display enhancements | On |
| Turning off high brightness mode when hot | same page | On |
| Extra brightness in sunlight and HDR video | same page | On |
| Anti-flicker mode, high brightness mode | same page and tiles | Off |
| Proximity check on wake | Settings, Display | Off |
| Starting the phone for an alarm | Settings, System, Turn on for alarms | Off |
| Heat limits of processor, graphics, charging and mobile data | Thermal profiles, for the phone or one app | Balanced |
| 120 Hz below the brightness cutoff | Choosing 60 Hz | Automatic |
| Charge limit | Settings, Battery | Off |

The display switches write `auto_hbm`, `thermal_dimming` and `thermal_hbm_limit` of the primary display. The
kernel starts with all three on and Xiaomi Parts restores what was turned off. Measured light with a forced
limit of 6143: 47 with dimming, 137 without. With HBM blocked: 97, and 137 if the block is ignored.

Without a switch on purpose: the chip's own limit near 80 degrees, core and graphics trip points from 95
degrees, battery voltage and temperature limits, and the speaker amplifiers' protection. They prevent damage.

## Thermal profiles

Xiaomi Parts listed 13 stock profiles. Conservative, Video and Navigation run at the same speeds, four more
only lack the limit on a cool phone, and Gaming boost and Minimal throttling hold 50 and 51 degrees.

| Profile | Stock file | Prime core on a cool phone | Slows down from | Heat dims the screen |
|---|---|---|---|---|
| Cool | `navigation` | 2.75 GHz | 37 | Yes |
| Balanced, default | `normal` | 2.75 GHz | 39 | Yes |
| Performance | `per-normal` | 3.19 GHz | 39 | Yes |
| Gaming, automatic for games | `mgame`, changed | 3.19 GHz | 46 | Yes |
| No limits | `nolimits` | 3.19 GHz | 51 | Never |
| Calls, Camera, automatic only | `phone`, `camera` | 1.31 and 3.19 GHz | 48 and 37 | Yes |

All temperatures are one value in degrees Celsius: `VIRTUAL-SENSOR0` of `mi_thermald`, readable as
`thermal_message/board_sensor_temp` and shown as "Phone temperature" in the app. It estimates the surface:

| Sensor | Weight |
|---|---|
| `quiet_therm` | 0.362 |
| `cpu_therm`, on the board, not the core sensors | 0.229 |
| `battery` | 0.108 |
| `wifi_therm` | -0.111 |
| `pa_therm0` | -0.224 |
| `pa_therm1` | 0.734 |
| `charger_therm0` | -0.159 |

2.169 degrees are added. Two live samples matched the formula within 0.1 degree. All profiles use this value.

Older choices move once: Conservative, Video, Calls and Camera to Cool, the "performance" variants to
Performance, Gaming boost to No limits. The India or global set now follows the hardware version only.

Since the same day automatic profiles cover [more situations](automatic-profiles-20261224.md).

The rules are regulators: above a trigger the limit falls about one step a second and rises again below it.
No limits therefore holds about 51 degrees and is not a sudden drop. A cooler keeps the phone below that.
Full load on eight cores for 45 s in No limits: 2.42 and 3.19 GHz stayed allowed, 80 degrees inside, 36 at the
surface, and the chip lowered the prime core once for a moment. No game or cooler was tested.

## Checked on the phone

The app ran from a temporary mount with a temporary kernel. Each display switch changed its kernel node, and
the light followed. The alarm switch set the clock chip to two minutes before a silent alarm, followed an earlier
alarm and cleared it when turned off. Planted old choices moved as described. 33 unit tests pass and the policy
compiles. The kernel, device tree and app have not run together in one ROM yet.
