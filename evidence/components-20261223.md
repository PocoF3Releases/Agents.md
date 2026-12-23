# Component recheck, 23 December 2026

One POCO F3, build `1798033575`, SELinux enforcing. It follows the
[hardware reference](../memory/hardware-reference.md) and lists only what is new.

## Harmless messages

| Message | Cause |
|---|---|
| `nfc_write: failed to write 0`, error -107 | Sleeping chip; the next try worked every time |
| cs35l41 `PDN failed` | Only while the audio HAL starts, once per amplifier |
| `profile for batt_id ... not found..using OTP` | The battery ID chip had not answered yet; the right profile loads seconds later |
| `xo-therm-adc` at -40 C | The schematic wires the crystal sensor to another power chip |
| `Falling back to syfs fallback` | The normal way firmware is loaded here; the files exist |
| pm8009 and qdss probe errors | Parts that are not fitted or not used |

LED nodes such as `flashlight` report a stored current. The flash is on only when a
`led:switch_*` node is above 0.

## Speakers

Voltage and current came from the amplifiers' own monitors during a quiet sweep.

| | Bottom loudspeaker | Earpiece |
|---|---|---|
| Channel, amplifier | right, 0x41 | left, 0x40 |
| Resonance in the phone | about 850 Hz | about 575 Hz |
| Voice coil | about 7.5 ohm | about 6.9 ohm |

The model fits the impedance within 0.6 %. Absolute ohms assume full scales of 12.3 V and 2.1 A.
Nothing below about 130 Hz reaches either speaker. Close to resonance the protection sets the
stroke, so a louder file does not move the cone further.

Raw level while the loudspeaker plays, against silence: MIC1 -23 and -65 dB. MIC4 and MIC5 also
record. MIC1 looked weak through the audio HAL while the phone itself played. Without playback it
records at a normal level in all five recording sources; see the [Android check](android-audit-20261223.md).

## Speaker cleaning sound

Average over the recording, new against old, both at full scale past the HAL:

| | Air speed | Stroke | Acceleration |
|---|---|---|---|
| Bottom loudspeaker | x1.26 | x1.35 | x1.10 |
| Earpiece | x1.13 | x0.92 | x1.21 |

The new one sweeps 560 to 1050 Hz on the right and 850 to 1250 Hz on the left. It was measured for
12 s, the old one for 30 s. The movement comes from the model, not from a sensor on the cone. No
dust or water was tested, and neither was the way through the HAL, volume and Dolby.
In Xiaomi Parts the new file played for its 30 s and stopped, tested at volume 0 only.

## Also working

Storage 491 MB/s write and 854 MB/s read with `dd`; accelerometer, light and proximity values;
Bluetooth, NFC, Wi-Fi and LTE on; battery ID chip verified. The
[Android check](android-audit-20261223.md) of the same evening covers the rest of the system.

## Not checked

A GNSS fix (see [GNSS check](gnss-20261223.md)), infrared, USB-C headset, calls, NFC tag,
fingerprint, neural network backends.

## Traps

- `pkill ws` also matches `hwservicemanager` and restarts Android. Use `pkill -x` or a PID.
- Tests that write amplifier controls must restore them, or restart the phone.
- Speaker tests are loud. Ask first.
