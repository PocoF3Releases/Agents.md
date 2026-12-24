# Alioth hardware reference and Android 17 configuration check

**2026-12-23, source-checked and device-observed.** Sources: the K11A main-board
schematic (all 65 pages), the device tree running on one POCO F3 (board 9.19.0,
global), the stock device tree merged from HyperOS `V816.0.5.0.TKHMIXM`, sysfs,
and the registered HALs. "In use" means bound and registered, not that every
function passed a test. Pins are SM8250 TLMM GPIOs; addresses are 7-bit I2C.
Start with [open findings](#open-findings). The
[subsystem map](alioth-subsystems.md) covers software ownership.

## Compute, memory and storage

| Part | Hardware | Android side | Status |
| --- | --- | --- | --- |
| SoC | SM8250-AC v2.1 (Snapdragon 870), 1.80 / 2.42 / 3.19 GHz | schedutil, libperfmgr power HAL | In use |
| GPU | Adreno 650, 305-670 MHz | KGSL, stock Vulkan/GLES | In use; see [gaming](gaming-graphics.md) |
| NPU, CDSP | Hexagon and HTA | NN HAL 1.3: `qti-default`, `dsp`, `gpu`, `hta` | In use; each ran a convolution correctly, see the [Android check](../evidence/android-audit-20261223.md) |
| CVP | Video/vision block | `/dev/cvp` | Present; no user checked |
| Secure processor | SPSS, QSEE | Keymaster 4.0, Gatekeeper 1.0, `/dev/spcom` | Keymaster/Gatekeeper in use; no StrongBox instance registered |
| Storage | UFS 3.1, 6 LUNs, supplier varies (Samsung on the schematic, Micron observed) | UFSHCD with ICE and Write Booster | In use; Write Booster on |

## Power and charging

| Part | Connection | Driver | Status |
| --- | --- | --- | --- |
| PM8250, PM8150A, PM8150B, PMX55, PMK8002 | SPMI, RPMh rails | RPMh regulators, SMB5, FG Gen4 | In use; PM8250 is named `pm8150` and PM8150A `pm8150a` in regulators |
| BQ25968 charge pump | I2C 44/45, address 0x66, interrupt 68 | `bq2597x-standalone` | In use, 33 W path |
| Battery BM4Y, 4520 mAh typical, label limit 4.45 V | Two sense wires, 1-wire ID on GPIO 25 | FG Gen4, DS28E16 `batt_verify` | In use; see finding 1 |
| PM8008 camera supplies | I2C 48/49, addresses 0x08/0x09, reset 77, interrupt 84 | `i2c-pmic`, 7 LDOs | In use |
| USB-C | PM8150B Type-C/PD, CC direction 65 | SMB5, PD policy | USB 2.0 only; SuperSpeed and DisplayPort AUX lanes are not connected |

Every regulator limit equals stock. Some differ from the schematic's nominal
label (`L13A` 3.304 V against 3.0 V, `L3A` 0.928 V against 0.9 V, main camera
2.9 V against 2.8 V); stock uses the same values, so do not "correct" them.

## Display, touch and buttons

| Part | Connection | Android side | Status |
| --- | --- | --- | --- |
| E4 AMOLED `k11a_38_08_0a`, DSC command mode | DSI0; reset 12, TE 66, error 51, detect 37 | SDE, 1080x2400 at 60 and 120 Hz, HDR types 2/3/4 | In use; stock also has 90 Hz, removed on purpose. Colours differ between the rates, see [the measurement](../evidence/display-refresh-20261224.md). Level 2047 is 500 nits, HBM 900, see [brightness](../evidence/device-recheck-20261224.md) |
| SM3010B panel supply | From the display connector side of the main board | Panel power, with a separate VCI rail | In use |
| FocalTech touch | SPI 8-11, reset 33, interrupt 39 | `fts_ts`, touchfeature | In use |
| Side fingerprint, FPC or Goodix | SPI 40-43, interrupt 23, reset 24 | AIDL fingerprint HAL selects the vendor | In use; FPC observed, Goodix not tested |
| Volume and power keys | Up: PMIC GPIO 6; down: `PM_RESIN`; power: `PHONE_ON_N` | gpio-keys, qpnp power-on | In use |
| Vibrator AW8697 | I2C 60/61, address 0x5A, reset 130, interrupt 129 | AIDL vibrator, 7 effects, 8 primitives, 174.6 Hz | In use; see [haptics](haptics.md) |

## Sound

| Part | Connection | Android side | Status |
| --- | --- | --- | --- |
| Two CS35L41 amplifiers | I2C 119/120; 0x40 earpiece, 0x41 loudspeaker; reset 114, interrupts 113 and 112; I2S 133-137 | Audio HAL 6.0, speaker protection firmware | In use; the 1.0 uH boost inductor matches the device tree |
| WCD9380 codec | SoundWire 146-151, reset 32 | `wcd938x`, bolero macros | In use |
| Three analog microphones | MIC1 bottom, `ADC0`; MIC4 camera block, `ADC2` `INP4`; MIC5 top, `ADC3` `INP5` | "Built-In Mic" is MIC1, "Built-In Back Mic" is MIC5; no overlay path uses MIC4 | All three record; see [speakers and microphones](../evidence/components-20261223.md). No digital microphone exists |
| FSA4480 analog USB-C audio | I2C 44/45, address 0x42, interrupt 63 | `fsa4480` | Bound; no headset plugged in here |

Our device tree drops only the stock WSA speaker routes. Alioth has no WSA amplifier.

## Cameras and lights

| Part | Reset / clock | Supply | Status |
| --- | --- | --- | --- |
| Main IMX582, Sunny or O-Film | 93 / 94 | PM8008 L7 2.9, L6 1.8, L2 1.1 V; PM8150A L5 1.8, L7 focus | In use, camera 0 |
| Ultra-wide IMX355 | 92 / 95 | PM8008 L3 2.7 V; PM8150A L3 1.2, L5 1.8 V | In use |
| Macro S5K5E9, or HI556 | 78 / 96 | PM8008 L4 2.8 V; PM8150A L2 1.2, L5 1.8 V, L7 focus | In use |
| Front S5K3T2 | 109 / 97 | PM8008 L5 2.8, L1 1.05 V; PM8150A L5 1.8 V | In use, camera 1 |
| Rear flash | PM8150A `FLASH_LED1` | - | In use. One wired output; `flash_0/1` and `torch_0/1` nodes do not mean two LEDs |
| IR transmitter IR12-206C | SPI data 116 | Lineage IR HAL through `ir-spi-led` | In use |

The camera nodes use these same regulators. Focus is set to 2.856 V on a rail the drawing names 2.8 V.

All use CCI buses on GPIO 101-108. Lens and sensor suppliers mix within one
phone, so test by module name. Private camera IDs and limits: [MiuiCamera](miuicamera.md).

## Sensors

The sensor DSP owns these; Linux I2C listings do not show them.

| Part | Connection | Status |
| --- | --- | --- |
| LSM6DSO accelerometer and gyroscope | SPI 164-167, interrupts 122/123 | In use, including uncalibrated streams |
| AK09918 compass | I2C 160/161 | In use, reported as `ak0991x` |
| Front light, colour temperature | I2C 168/169, interrupt 126 | In use, reported as TCS3701. It sits off the main board, so the board schematic does not name it |
| Proximity | No chip: ultrasound from the speaker amplifiers, one microphone, the audio DSP | In use, reported as "Xiaomi Proximity"; [limits](xiaomiparts-device-ux.md#alioth-ultrasound-proximity) |
| Rear light BU27030 | I2C 170/171 (unverified) | Registered as a Xiaomi private sensor |
| SAR SX9325 | I2C 170/171 | Registered as private sensors for radio power |

Android lists 62 sensors from the HAL and adds 8 of its own; most are software. There is no barometer, hall sensor, heart-rate or under-display fingerprint
hardware. Descriptors with such names do not add it.

## Radios

| Part | Connection | Android side | Status |
| --- | --- | --- | --- |
| SDX55M modem, SDR865 | PCIe2, GPIO 0-3, 52-59, 85-89 | QTI RIL, dual SIM | In use |
| QCA6391 Wi-Fi | PCIe0 79-81, enable 20 | CLD3 `qca6390`, AIDL Wi-Fi; Wi-Fi 6, Aware, RTT | In use; 6 GHz is off, as on stock; see finding 6 |
| QCA6391 Bluetooth | UART 16-19, enable 21 | HCI HAL 1.0, offload for SBC, AAC, aptX, aptX HD, LDAC | In use |
| SN100T NFC and eSE | I2C 4/5 address 0x28; enable 83, interrupt 111, download 110, clock 7; eSE SPI 28-31 | NXP AIDL NFC HAL, Secure Element 1.2 `eSE1`, `SIM1` | In use on NFC variants; see finding 3 |
| GNSS | SDR865: L1 on antenna 7 through U2301, L5 on antenna 6 through U2300 | GNSS HAL 2.1, stock blobs and settings | L1 receives five systems; no fix or L5 signal recorded yet, see [GNSS check](../evidence/gnss-20261223.md) |

## Temperature sensors

Thermal zones for CPU, quiet, PA0, PA1, charger and Wi-Fi match the schematic
thermistors. `wireless_therm` is on an open pin: never use it for decisions.
An AIDL Thermal HAL serves one skin reading; `mi_thermald` remains the authority.

## Present in names only

| Node or interface | Reality |
| --- | --- |
| `idtp9415` 0x3b, `ln8282` 0x55, `rx1619` 0x61/0x67 | Wireless-charging chips that are not fitted; no driver binds; stock has the nodes too |
| SMB1390 slave at 0x18 | Reference charge pump; Alioth uses BQ25968 |
| `pm8009`, PM8150B `qcom,haptics` | Reference parts without a driver; AW8697 drives the motor |
| `testing_mode`, GPIO 70 | No driver binds |
| SDC2, second USB, DisplayPort | No card slot, second port or video output is wired |

## Open findings

1. **Charge limits: keep 4.46 V and 6 A.** LineageOS uses the same values, and the
   original label gives 4.45 V. HyperOS `V816.0.5.0` stops at 4.35 V and 4.92 A, which
   is a partial charge; do not copy it. The battery ID resistor is on the main board,
   so it never identifies a pack.
   [Ratings, sources and replacement packs](../evidence/charge-limits-20261223.md).
2. **Leftover nodes.** The unfitted parts above cost no measured power; removing them is only cleanup.
3. **Closed: NFC write errors.** The chip sleeps and the driver's retry wakes it. No write
   failed for good. A tag read and a payment are still untested.
4. **Closed: `PDN failed`.** Once per amplifier while the audio HAL starts, not when playback stops.
5. **Not exercised here:** L5 positioning outdoors, a USB-C analog headset, Goodix
   fingerprint. The Bluetooth controller reports no LE Audio.
6. **6 GHz Wi-Fi is half declared.** One antenna is labelled `WIFI_6E` and the driver
   is built with 6 GHz, but client support (`config_wifi6ghzSupport`) is false while
   the hotspot flag (`config_wifiSoftap6ghzSupported`) is true, as on stock. Enabling the
   client needs a 6 GHz access point, firmware support and a permitted region.

## Repeat the check

1. Dump `/sys/firmware/fdt`; merge stock `kona v2.1` with the Alioth DTBO using
   `fdtoverlay`. Compare by node path and resolve phandles before calling a number
   changed. Exclude `coresight`, other panels and moved `reserved-memory`.
2. List devices without a `driver` link on I2C, SPI, SPMI and platform buses.
3. Compare regulator limits with stock first, schematic labels second.
4. Compare `dumpsys sensorservice`, `media.camera`, `service list` and `lshal` with
   the tables. Raw dumps contain network, fingerprint and camera identifiers: keep
   them private.
