# Gravetoll

A dark 3D hack-and-slash for phones, played in landscape. The village bells have cracked and the dead are walking. Maren Toll fights through the Reedmarsh and can raise the fallen as allies or lay them to rest.

Six weapon types (polearm, sword, scythe, daggers, bow and wand), each with its own attacks and its own skill tree. You learn skills with points from leveling and choose three to carry, next to a finisher.

Two maps with nine places to explore, 26 kinds of enemies, boss fights with spoken lines, an endless night, random gear, chests, levels, talents, and original music.

## Play it on Android

1. On your phone, open [`app/Gravetoll-0.3.0.apk`](app/Gravetoll-0.3.0.apk) in Chrome and tap the download button.
2. Tap the downloaded file. If Android asks, allow installs from this source.
3. Tap **Install**. It needs Android 8 or newer and works without internet.

## Run it in a browser

The game is plain JavaScript with no build step, but it has to come from a web server:

```
cd game
python3 -m http.server 8000
```

Then open http://localhost:8000. It loads three.js and its fonts from the internet.

## What is in here

| Folder | What it holds |
| --- | --- |
| `game/` | The whole game. Start with `game.js` (fighting), `arts.js` (weapon types and skill trees), `world.js` (places, story, gear), `foes.js` (enemies) and `meta.js` (levels, prices) |
| `app/` | The Android app, ready to install |
| `android/` | The source of the Android app. `build.sh` packs `game/` into a new one |
| `blender/` | The Blender scripts and models behind the characters, gear, places, icons and map |
| `sound/` | The scripts that compose the music and make the sounds and voices |

The scripts in `blender/` and `sound/` are kept as the record of how everything was made. They still use the folder names of the computer they ran on, so change those paths before running them.

To release an update of the app, raise `versionCode` in `android/AndroidManifest.xml` and sign it with the same key as before. The key is private and is not in this repository. An app signed with a new key can't be installed over the old one.

## Credits

Story, characters, art, music and sounds were made for Gravetoll. It also uses:

- [three.js](https://threejs.org), MIT license
- Grenze and Grenze Gotisch fonts by Omnibus-Type, SIL Open Font License
- FluidR3 GM SoundFont by Frank Wen, MIT license
- Kokoro speech model, Apache License 2.0

See `game/audio/CREDITS.txt`, `android/vendor/three/LICENSE` and `android/vendor/fonts/` for the full texts.
