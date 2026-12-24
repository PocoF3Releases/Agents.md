# DC dimming at low brightness, December 24

One POCO F3 in a dark room, front camera at fixed exposure, averages only. Every value is the light with DC dimming
divided by the light without it, at the same level. The order off, on, on, off with black before and after removes
the drift of the camera; readings without that order were wrong by up to 15 %.

## Fault

A dark theme was completely black at the lowest brightness. The change of December 23 had removed the old lower limit
of 6 %, and the check of that day looked at white and at levels above 80 only.

| Cause | Detail |
|---|---|
| Gamma table (PGC) after the color matrix (PCC) | The default color mode, `enhanced_p3`, maps its lowest 4 of 1024 steps to black. `standard` does not |
| No limit | The picture went down to 2 % of its light, so dark shades fell into those steps |

The fixed offset of December 23 was a workaround and would have lifted black in `standard`.

## Fix

The picture keeps at least 3/8 of its light and the panel level does the rest. The offset comes from the gamma table in use.

| Picture | Level | Before | Now |
|---|---|---|---|
| Grey 110 of 255 | 8 | 0 | 0.91 |
| Grey 45 | 60 | - | 1.08 |
| Warm tone, red, green, blue | 60 | - | 1.03, 1.00, 0.93 |
| Grey 70 | 125 | 0.79 | - |
| Red, green, blue alone | 125 | 1.06, 1.04, 0.95 | 1.05, 1.08, 1.07 |
| Black | all | equal | equal |

Limits of 1/4 and 1/2 gave 0.54 and 0.84 for grey 45 without the offset. Natural mode and Night Light were checked:
black stays black, greys and colors hold. Below level 188 the panel dims as well, so its flicker is reduced, not gone.
Pingpong dithering did not change the light and is not used. The eye judges banding better than this method; not checked.

## What stock does

From `displayfeature.default.so` and `mdss_dsi_k11a_38_08_0a_dsc_cmd_mi.xml` in the stock dump:

- Brightness 1 to 399 of 4095 always uses panel levels 50 to 199 with the color matrix at 0.138 to 1, also without DC
  dimming. Stock never sends a level below 50. We go down to 1. Whether that shifts colors without DC dimming is open.
- DC dimming uses color registers of the panel: value `0.5764 * level + 1.3889`, 6 to 255, with the level held at 440.
- `support_dc_backlight` is false for alioth, only a hidden option exists.

The `mi,` panel properties are in no binding document of the Qualcomm release; the driver code is the only description.
Our tree lacks `mi,mdss-dsi-panel-dc-type`, so the driver assumes 1 where stock has 0; no effect was found.
