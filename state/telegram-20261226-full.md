📱 **Evolution X 12.6 · POCO F3 / Redmi K40 / Mi 11X (alioth)**\
**Android 17 QPR2 · Unofficial · 26.12.2026**\
Changes since the 22.12.2026 release\
\
🔧 **Alioth device changes**\
\
🆕 **System**\
• Now based on Android 17 QPR2 with the December 5, 2026 security patch.\
\
⚙️ **Redline kernel (4.19)**\
• New BPF support for QPR2: the kernel now has the Linux 5.15 functions that Android's new network programs need. Without them QPR2 does not start on this kernel.\
• ⚠️ **Custom kernels need this update too.** Older kernels without it will not start this ROM. Wait for a QPR2 version of your kernel, or stay on the included one.\
• Kernel developers: pick 67fe5f59de60 and a69cb0ca6312 from github.com/PocoF3Releases/kernel_xiaomi_sm8250\
• Full support for BPF atomic instructions. Android's wakelock timer program needs them and could not load before.\
• Built with Clang 22, the compiler of Android 17 QPR2.\
• The touch controller gets its charger mode back after sleep and resets, which filters charger noise.\
• The GPU goes to sleep 2 seconds after an app launch instead of 10, like stock.\
• Fixed a case where an app could fail to open the GPU again right after closing it.\
\
☀️ **Display**\
• Full brightness range of stock HyperOS: automatic brightness can now use the high brightness mode in sunlight.\
• The screen really dims when the phone gets hot. Sunlight brightness, heat dimming and the heat limit each have a switch in Display enhancements.\
• Anti-flicker mode follows the brightness correctly, no longer jumps on still pictures and works together with Night Light.\
• The display stays at 120 Hz at low brightness, so colors no longer shift between refresh rates there.\
• New option: check the proximity sensor before waking the screen.\
\
🌡 **Thermal profiles**\
• Automatic profiles now also cover calls and video calls in other apps, split screen, games behind the lock screen and the home screen.\
• Choose which apps count as games, camera or calls, and see which profiles were applied last.\
• Five clear profiles to choose from instead of 13: Cool, Balanced, Performance, Gaming and No limits. Your old choices are moved over.\
\
🔋 **Battery**\
• Replacement batteries: recognized seconds after the start, charged with safer settings, better capacity learning and careful charging in the cold.\
\
📶 **Network and USB**\
• Faster Wi-Fi downloads from nearby servers, about 500 to 650 Mbit/s in our test.\
• Android no longer restarts when its USB service fails.\
\
🎛 **Features**\
• Turn on for alarms: a phone that is off starts 2 minutes before your next alarm.\
• Maximum FPS screen recording now keeps 120 fps. Blur is turned off while recording, with a switch to keep it.\
• Clear speaker has a stronger tone and cleans both speakers.\
• Fixed a crash of the system interface when the screen rotates while Quick Settings is open.\
• Xiaomi Parts and Dolby move with Material 3 Expressive motion.\
• Updater: "Install local update" no longer fails when the screen turns off or you leave the app, and its 3.4 GB copy is deleted after the restart.\
• Removed the "Increase touch responsiveness" switch: the touch screen already runs at its full rate without it. Touch tuning per app stays.\
\
🛠 **Enhanced recovery**\
• The APatch installer can update an APatch you already have. You set a new SuperKey afterwards.\
\
🌐 **Upstream Evolution X changes**\
• App lock is now Android's own, under Settings, Apps.\
• Separate notification and Quick Settings panels use Android's own Shade layout page.\
• NothingOS and Motorola volume panels, and the Origin look for Remix Quick Settings.\
• Calculator and Calendar shortcuts for the lock screen.\
• Volume and mute per app are kept after a restart.\
• The USB mode picker can be turned off in The Evolver.\
• Many fixes for the lock screen, Quick Settings, themes and Bluetooth.\
\
#EvolutionX #POCOF3 #Alioth #Android17 #QPR2 #Redline
