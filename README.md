# Talk or Boom

<img src="store/icon-512.png" width="128" alt="">

A game for two phones. One player sees the bomb, the other has the manual. The clock is running and you can only talk.

- The bomb phone shows a 6-digit code. Typing it on the other phone opens the manual for that bomb, so no internet is needed.
- 8 puzzles: wires, keypad, switches, pressure gauge, oscilloscope, button with key, circuit board and selector. On the hard levels the radio also calls.
- The manual changes with every bomb. Both phones need the same version of the app.
- The puzzles are made up. Nothing here describes how a real device works.

<img src="store/screenshots/1.jpg" width="200" alt=""> <img src="store/screenshots/2.jpg" width="200" alt=""> <img src="store/screenshots/3.jpg" width="200" alt=""> <img src="store/screenshots/4.jpg" width="200" alt="">

## Build

`npm ci`, then `./apk.sh` (Android SDK with platform 36 and build-tools 36.0.0). The game is `src.html`. `python3 test.py` checks 6,000 random bombs and plays one to the end.

If any puzzle rule changes, raise `VER` in `src.html`, so that codes from another version are refused.

## Release

1. Raise `versionCode` and `versionName` in `android/AndroidManifest.xml` and edit `notes.md` and `changelog.json`.
2. Actions → Build → Run workflow on `main`, with "Publish this version as a GitHub release" ticked.

The release job also writes `hub/feed.json`. The game reads it at the start and offers the new version, with the text from `changelog.json` (`changes_el`). A version with "beta" in its name becomes a pre-release.

Needs the secrets `ANDROID_KEYSTORE_BASE64` and `ANDROID_KEYSTORE_PASSWORD`.

## Pictures and sounds

Pictures are rendered in Blender with the scripts in `art/` (`dl.py`, `run.py 800 32`, `hero.py`, `cut.py`). Textures and models: [Poly Haven](https://polyhaven.com), CC0. Sounds: [Freesound](https://freesound.org), CC0: 348225, 131599, 800081, 678254, 491111, 778444, 853286, 388329. Fonts: Sofia Sans Condensed, Tinos, Fira Mono.
