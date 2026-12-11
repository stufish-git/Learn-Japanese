# Japanese travel phrases

An installable web app (PWA) for learning essential Japanese travel phrases: bar, restaurant, hotel, getting around, shopping and emergencies.

- Tap a phrase to hear it, with Japanese, romaji and English subtitles; Slow mode for a slower recording.
- 語 on each phrase shows it word by word; tap a word to hear it alone.
- Building blocks: the sentence patterns and particles behind the phrases.
- Hands-free: listen-and-repeat sessions (English → Japanese → slow → Japanese → your turn) that keep playing with the screen locked. Workout mixes, explained tracks and per-section tracks.
- Woman or man voice.
- "Save for offline" keeps every recording for the chosen voice on the phone.

## Install on iPhone
Open the GitHub Pages address in Safari → Share → Add to Home Screen. Open the app once while online and tap "Save for offline".

## Files
- `index.html` — the whole app (HTML, CSS, JS in one file)
- `sw.js` — service worker: caches the app and audio for offline use
- `manifest.webmanifest`, `icon-*.png` — install name and icons
- `audio/`, `audio-m/` — phrase recordings (normal and `-s` slow), woman and man
- `words.mp3`, `words-m.mp3` — every single word in one file; offsets are in `index.html`
- `learn/`, `learn-m/` — hands-free session tracks and `tracks.json` subtitle timings

Audio generated with the Kokoro-82M text-to-speech model (voices jf_alpha, jm_kumo, bf_emma, bm_george).
When changing `index.html` or audio, bump `CORE` in `sw.js` (e.g. `jp-core-v2`) so installed copies update.
