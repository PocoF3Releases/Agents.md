# OEM styles compared with real firmware, January 2, 2027

Sizes, colors and behavior are read from the firmware. The code and drawings are our own.

| Style | Compared with | Changes |
| --- | --- | --- |
| HyperOS network speed | HyperOS 4, POCO F8 Ultra | Counts 1024 bytes as a kilobyte, MB/s above 999 KB/s, no gigabytes, bolder text |
| HyperOS and MIUI clocks | HyperOS 4, POCO F8 Ultra | Date above the figures, thin MIUI figures with a fainter date |
| ColorOS animated icons and light effects | ColorOS 17, OnePlus 16 | Drawn anew with our own code |
| ColorOS sizes, volume panel and charging animation | ColorOS 17, OnePlus 16 | Sizes, strength of icons, drag and timeout of the volume panel, level in the charging ring |
| ColorOS notification pile | ColorOS 17, OnePlus 16 | New option, off by default: one card waits under the last one and slides out; the lock screen has two edges with the number |
| Lock screen clocks | HyperOS 4, ColorOS 17, One UI 9 | 13 new clocks and three styles for the shortcuts |

These pictures are renders from the values and fonts in the layouts, not screenshots. They are not proof that the
code works on a phone.

![HyperOS and MIUI clocks before and after](oem-styles-20270102/hyperos-clocks.webp)
![HyperOS network speed before and after](oem-styles-20270102/hyperos-traffic.webp)
![Own animated icons of the ColorOS style, from off to on](oem-styles-20270102/coloros-icons.webp)
![Own light effects of the ColorOS style](oem-styles-20270102/coloros-lights.webp)
![Mockup: notifications slide out of the pile while the shade scrolls](oem-styles-20270102/coloros-slide.webp)

New lock screen clocks. The rows are without notifications, with notifications, and always-on.

![HyperOS clocks](oem-styles-20270102/lock-hyperos.webp)
![ColorOS clocks](oem-styles-20270102/lock-coloros.webp)
![One UI clocks](oem-styles-20270102/lock-oneui.webp)
