📱 **Evolution X 12.5 · POCO F3 / Redmi K40 / Mi 11X (alioth)**\
**Android 17 · Unofficial · 11.12.2026**\
Changes since the 12.11.2026 release\
\
🔧 **Alioth device changes**\
\
**Redline kernel and touch**\
• Restores FocalTech touch tuning after the screen resumes and reports failed touch-mode writes back to XiaomiParts.\
• Hardens camera buffer lifetime and sensor access, USB-C Power Delivery message handling, cellular data parsing, audio DSP handling and Binder cleanup.\
• Strengthens battery authentication by using a fresh challenge and removing access to sensitive authentication data.\
\
**XiaomiParts and device services**\
• Per-app hardware profiles are tied to the app's signing identity as well as its package name, so a replacement with a different signer cannot inherit those settings.\
• Thermal profile cards show the package name to help identify apps with similar names or icons.\
• Restricts the fingerprint service's access to system-wide input devices and improves recovery when the IFAA payment service restarts.\
\
**Audio, torch and USB**\
• Updates Dolby's media volume when the output device changes, improves transitions out of game audio and prevents non-boot requests from triggering its boot refresh.\
• Recovers torch requests after transient camera HAL failures and reconnects the USB gadget service after its HAL restarts.\
\
**Enhanced recovery**\
• Refines touch navigation and keeps menu selection within bounds when the viewport changes.\
• Reduces redundant redraw work on the credential keypad.\
\
🌐 **Upstream Evolution X changes**\
• Includes the December 2026 Android security patch.\
• Dynamic Island refinements include fluid Penguin card transitions, more flexible sizing and blur behavior.\
• Evolver adds a fluid-motion toggle for the Penguin island and a Create My Widget entry in lock-screen settings. The separate ColorOS Island style switch was removed upstream.\
• Settings keeps individual hotspot-band choices visible, fixes the Bluetooth hands-free contacts toggle and closes Private Space settings when it locks.\
\
#EvolutionX #POCOF3 #Alioth #Android17 #Redline
