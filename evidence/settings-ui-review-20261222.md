# Settings UI review, 2026-12-22

XiaomiParts and Dolby were loaded on a phone with the December 19 ROM through a temporary Magisk
module, driven through `uiautomator`, and compared with sysfs, saved settings and driver logs. The
module and all test settings were removed afterwards.

Result: XiaomiParts `6af6f7fa`, Dolby `d01191b`. The trimmed Dolby logo is built but was not seen on
the phone.

| Checked | Result |
|---|---|
| Anti-flicker, high brightness, touch switch | The kernel nodes follow the page; tiles for the first two work |
| Refresh rate and thermal profile per app | Applied on opening the app, restored on leaving |
| Touch controls | The FTS driver receives the values |
| Dolby switches, sliders, profiles, presets, resets | Saved and accepted by the effect |
| MiSound switch, preset, scene; speaker tone; camera modes | Work |

**Fixed:** the Dolby service copies the bass enhancer into virtual bass, so switching bass on and off
left virtual bass off.

**Not a bug:** indoors Android limits the panel to 1023 of 2047, also in high brightness mode. Above
6001 lux it uses the full range.

**Decision:** the maintainer dropped the black and red Dolby theme. Do not bring it back.

**Not checked:** options that need headphones, the MiSound tile, the touch rate meter with a real
finger. Rewritten Dolby texts exist in English and Russian; other languages keep the older wording.

`cmd statusbar click-tile` queues clicks until the panel opens. Tap the tile instead.
