# Automatic thermal profiles, 24 December 2026

One POCO F3, first on build `1798118618` with the new XiaomiParts mounted over the installed one, then in a
[ROM](#in-a-rom). No sound was played.

## What was wrong

| Case | Before |
|---|---|
| Camera | Only the default camera app |
| Calls | Only the phone app; a dark screen at the ear went back to the system profile |
| Home screen | Not known |
| Two windows | Only the focused one counted: a tap on a chat beside a game ended the game's profile |
| Lock screen over a game | The game's profile stayed |

Stock PowerKeeper also watches calls, camera, video chat, split screen and floating windows, but from lists of
app names that Xiaomi updates online.

## How it decides now

`AutomaticSelection.kt` holds the order and no Android code, so unit tests cover it. The first match wins:

| Order | Situation | Default |
|---|---|---|
| 1 | Dark screen during a call | Calls |
| 2 | A profile that the user gave a visible app, the focused one first | That one |
| 3 | Camera app | Camera |
| 4 | Game, also beside another app, during any call, or with its own voice chat or camera | Gaming |
| 5 | An app of the camera list that has the camera open, such as a video call, also in a small window | Camera |
| 6 | An app of the calls list that holds the call | Calls; Cool if it is not the phone app and not at the ear |
| 7 | Home screen or recent apps | Performance |
| 8 | Everything else | System profile |

Small picture-in-picture windows only count for the camera. A system profile other than Balanced pauses all of
this, and the page says so. The user can choose the profile of each situation.

## Which apps take part

The button beside each situation opens its app list. A choice is kept as `thermal_automatic_<situation>:<package>` and
removed when it equals what Android says, or when the app is uninstalled.

| List | Apps | A switch means |
|---|---|---|
| Games | All except launchers | Counts as a game, or not |
| Camera and video calls | Apps that ask for the camera | On for apps with a camera action or a call service |
| Calls | Apps that ask for the microphone, and phone apps | On for phone apps and apps with a call service (`ConnectionService`) |
| Home screen | Launchers | Gets the profile, or not |

"Recently applied" shows the last five apps with their profile. It is kept in memory only, because the profile changes
as soon as this page is opened.

`AutomaticProfiles.kt` asks Android instead of keeping lists:

- Visible apps: `getTasks` with `isVisible`; it is false behind the lock screen.
- Game: the store category or the old game flag. Only apps without a category are searched for a game engine.
  All 40 or so games on the phone, all from the store, had the category.
- Camera: `onCameraOpened` names the package. It needs `CAMERA_OPEN_CLOSE_LISTENER`.
- Caller: Android does not say who set the audio mode. While it is `IN_COMMUNICATION`, the app that plays
  `USAGE_VOICE_COMMUNICATION` or records is the caller.

Leaving a situation waits up to a second for animations, lens changes and gaps in call audio. The kernel node is only
written when the profile changes.

## Checked

A small test app held real calls with silent audio, opened the camera and entered picture-in-picture. The audio
mode was read at each step.

| Step | Profile |
|---|---|
| Home; ordinary app; game | 30; 0; 20 |
| Game while another app holds a call, and after it | 20 |
| Home and an ordinary app during that call | 30; 0 |
| Dark screen during a call; after unlocking into the game | 8; 20 |
| Dark screen without a call | 0 |
| Calling app on speaker; at the ear | 19; 8 |
| Video call; after its camera closed | 12; 19 |
| Game with the call in a small window | 20 |
| MiuiCamera; the camera in another app; after closing it | 12; 12; 0 |
| Game in split screen beside another app | 20 |
| Cool chosen for the home screen; Performance as system profile | 19; 30 everywhere |

A game, the camera app and the launcher lost their profile when switched off and got it back; Settings switched on as
a game got Gaming. 48 unit tests pass, 17 of them for these rules.

## In a ROM

Build `1798133264`, 3,217,472,090 bytes, SHA-256
`6806e828887c1b50ca1e94d88cd150558dd52828a62bc9c0bc171d82d7b5fb0e`, `device_xiaomi_sm8250-common` `fbfe5a56`.
It has the same file name as two earlier builds of December 24. Installed with `update_engine`, data and root kept,
first start 39 s. All situations above gave the same profiles again. The app lists, recent profiles, the touch page
without its switch and all other XiaomiParts and Dolby pages open. No crash, GPU fault or denial of our app. The saved
state of the removed touch switch was deleted at the first start. Brightness range and automatic HBM work.

## Which apps are switched on

The first version switched on every app that may use the microphone or camera, also music players and banking apps.
A permission says what an app may do, not what it is for. A second test app without a call service now stays on the
system profile, also with call audio or an open camera.

## Not checked

A real phone call, real calling apps (WhatsApp, Telegram, Discord), a headset, another launcher, a sideloaded game,
battery use, and the effect of Performance on the home screen. The calls came from a test app.

## Traps

- `isVisible` of a task is false during animations. Do not drop a profile right away.
- Unlocking reports no task change. `ACTION_USER_PRESENT` is needed.
- `am start` does not count as use: the screen times out during a long test.
- `uiautomator` also finds the text typed into the search field. Search for a part of the name.
- Check that a simulated call exists (`Actual mode` in `dumpsys audio`) before trusting a result.
