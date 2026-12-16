# Japanese travel phrases

An installable web app (PWA) for learning essential Japanese travel phrases: numbers, bar, restaurant, hotel, getting around, shopping, convenience store and emergencies.

- Course: 17 short lessons (all unlocked), each with an intro, a culture note, a preview of the lesson's dialogue, new words, the phrases, a listening check, a build-the-sentence puzzle, a speaking turn, and the same dialogue again as role-play to finish.
- Daily review: phrases you get wrong in lessons, flashcards and games come back after 1, 3, 7, 14 and 30 days (stored on the phone).
- Tap a phrase to hear it, with Japanese, romaji and English subtitles; Slow mode for a slower recording.
- 語 on each phrase shows it word by word; tap a word to hear it alone.
- Building blocks: the sentence patterns and particles behind the phrases.
- Hands-free: listen-and-repeat sessions (English → Japanese → slow → Japanese → your turn) that keep playing with the screen locked. Audio course, Phrase player, explained tracks and per-section tracks.
- Flashcards for any section, Starred or all sections: Japanese → English, English → Japanese or mixed, with a listening-only option and Got it / Again.
- Games for any section: Word rain (tap the Japanese before the English meaning lands), Listen & pick, and Build the sentence. Best scores are kept on the phone.
- Words: Bar, Restaurant and Convenience store each have a short food & drink word list under the phrases (drinks, dishes, things to buy). Tap a word to hear it, or the card icon to show it to staff. The words are also a Flashcards deck (“Food & drink words”) and appear in Word rain.
- Syllable highlighting (the standard everywhere audio plays — main player, compact bar, dialogue bubbles, comic caption, lesson conversations, flashcards, lesson phrase cards, lesson New words, word-by-word 語 chips and the food & drink word tiles): the Japanese and romaji light up syllable by syllable, timed exactly to the voice (timings read from the voice model's own sound-length predictions, at all three speeds and both voices). Kanji light up as a whole word. Two phrases whose text and audio differ (＿＿ desu, Sanbyaku-en) fall back to the simple sweep.
- Compact player: once the full player scrolls off screen, a slim bar sticks to the top with the playing phrase (highlighting included), Play/Stop and Show staff. It disappears when you scroll back up.
- Show staff: tap the card icon next to any phrase (or "Show staff" in the player) for a full-screen card with the Japanese in very large type to show to a waiter, driver or shop assistant. It says "こちらをご覧ください" (please look at this) at the top, keeps the screen awake, can play the phrase aloud, and has arrows to move through the section. Back or ✕ closes it.
- Dialogues: 17 short conversations, one for every lesson as chat bubbles, with Listen, Play & Repeat and Role-play modes, three speeds and swappable voices. Each line has a comic panel with anime-style characters drawn for the scene (izakaya, hotel, taxi, konbini and so on); the panel turns as the conversation plays, hides your words in Role-play, follows the Woman/Man and Swap voices settings, and can be turned off with "Pictures". The romaji of each line sits in a caption under the picture. Pause stops mid-conversation; Resume carries on from the same line, or play again from the start. The same panels appear in each lesson's preview and refresh. Tap any line to jump the picture to it; if the conversation is playing it carries on from that line, otherwise "Play from here" continues from it. As each line plays, the romaji in its bubble lights up word by word (timed by syllable count; exact measured timings on Spaced where every word has its own gap).
- Price listening: hear a price in Japanese and type it on a keypad (also a step in the Prices & paying lesson).
- What did they say? (Practice → Staff): hear something staff say to you — in the other voice to yours, with no text — choose what it means, then hear a reply you could give, in your voice. 37 staff lines, from “How many people?” to “Eating in?”. Replay and Slower buttons; best score kept.
- Signs: a tab of 40 common signs drawn in CSS (toilet doors, exits, push/pull, open/not open yet, sold out, tax included, train types, the bidet stop button…). Tap a sign to flip it and hear it said; a quiz for any group. Signs are for recognising, not reading.
- Say it and Record (installed app only): Say it uses speech recognition to show whether you were understood (it can't judge pronunciation). Record (tap to start, tap to stop) plays the native recording then yours so you can hear the difference. They are separate because most phones let only one thing use the microphone at a time. Needs microphone permission; recognition needs internet (Chrome on Android sends the audio to Google). Your recordings stay on the phone and are not saved.
- Woman or man voice.
- "Save for offline" keeps every recording for the chosen voice on the phone.

## Install on iPhone
Open the GitHub Pages address in Safari → Share → Add to Home Screen. Open the app once while online and tap "Save for offline".

## Files
- `index.html` — the whole app (HTML, CSS, JS in one file)
- `sw.js` — service worker: caches the app and audio for offline use
- `manifest.webmanifest`, `icon-*.png` — install name and icons
- `phrases.mp3`, `phrases-md.mp3`, `phrases-sp.mp3` (woman) and `phrases-m.mp3`, `phrases-m-md.mp3`, `phrases-m-sp.mp3` (man) — every phrase in one file per voice and speed: normal, medium (0.8×) and spaced (word by word with short gaps, built from the word recordings)
- `words.mp3`, `words-m.mp3` — every single word in one file; start/length offsets for both are in `index.html` (`OFF`)
- `dlg.mp3`, `dlg-md.mp3`, `dlg-sp.mp3` (woman) and `dlg-m*.mp3` (man) — every dialogue line in one file per voice and speed; offsets in `index.html` (`DOFF`)
- `prices.mp3`, `prices-md.mp3` (woman) and `prices-m*.mp3` (man) — 43 common prices; offsets in `index.html` (`NOFF`)
- `learn/`, `learn-m/` — hands-free session tracks and `tracks.json` subtitle timings
- `hfs.mp3`, `hfs-m.mp3` — What staff say blocks for Hands-free; index `HFSU` in `index.html`
- `signs.mp3`, `signs-m.mp3` — the 40 sign readings; offsets `SGOFF` in `index.html`

Audio generated with the Kokoro-82M text-to-speech model (voices jf_alpha, jm_kumo, bf_emma, bm_george).
When changing `index.html`, bump `CORE` in `sw.js` so installed copies update. When any audio changes, also bump `AV` in `index.html` (every audio address carries `?v=AV`, so phones fetch the new file instead of a stale copy) and `MEDIA` in `sw.js` (with the matching name in `index.html`) to clear old saved audio. Audio course lessons are the exception: each has its own version (`v` for the recording, `tl` for the transcript) in `AUC`, so one lesson can change on its own.

## Layout

A bottom bar with six places: Phrases, Course, Dialogues, Practice, Signs and Hands-free. The header shows the screen you're on, and any sub-sections are chips pinned under it in the same style everywhere: Phrases (☆ Starred, Basics … Help), Course (Lessons, Daily review, Grammar notes) and Practice (Flashcards, Word rain, Listen, Build, Prices, Staff) and Signs (All, Must-know, Shops & food, Trains, Toilets & out and about). On Phrases the compact player docks under the pinned chips. The ⚙ button opens Settings: voice (woman/man), Save for offline and About. The app always opens on Phrases → Basics.

## Hands-free phrase player

Every phrase is built as its own short block (chime, English, Japanese, spaced out, Japanese, a gap to repeat) and all blocks for a voice are stored in one file (`hf.mp3`, `hf-m.mp3`) with an index of where each starts. The player jumps between blocks inside that one file, so it keeps going with the screen off. Choose sections (or Starred), Random or In order, 15/30/60 minutes or until stopped, and whether Daily review phrases come first. Random plays every phrase once before reshuffling. Earphone skip moves a phrase at a time. New phrases only need their block added.

The older recorded sessions are still listed underneath for now.

## What staff say (Hands-free)

The phrase player has a second mode, **What staff say**. Each block: chime, a staff line in the other voice, a pause to work out what it means, the English, a reply you could give (your voice), a gap to say it, and the reply again. Lines that need no reply play twice instead. Blocks are in `hfs.mp3` / `hfs-m.mp3` (named by your voice), index `HFSU` in `index.html`. Sections, order, length and Review first all work the same.

## Hands-free note

The hands-free tracks were built before the newest phrases (introductions, “you’re welcome”, itadakimasu, good night, chotto matte and a few others), so those phrases are not in them yet.

## About, privacy and credits

The app is free, with no ads, account or tracking. The **About** button in the header shows this information in the app.

- **Privacy:** progress, stars, scores and settings stay in the phone's local storage. Record keeps audio on the phone only for playback. Say it uses the browser's built-in speech recognition: Chrome sends speech to Google, and Safari sends it to Apple.
- **Voices:** generated with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) by hexgrad, licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- **Japanese readings:** prepared with [misaki](https://github.com/hexgrad/misaki) and [pyopenjtalk](https://github.com/r9y9/pyopenjtalk).
- **Fonts:** Zen Kaku Gothic New and Shippori Mincho B1 ([SIL Open Font License 1.1](https://openfontlicense.org)).
- Phrases, dialogues, lessons and comic illustrations are original to this app.

**iPhone:** built and tested on Android with Chrome; not tested on iPhone. Say it may not work in the Home Screen version on iOS; Safari should work (with Siri switched on).

Made by a learner, not a teacher. Please report mistakes as [GitHub issues](https://github.com/stufish-git/Learn-Japanese/issues).

## Audio course

Hands-free → **Audio course**: six teacher-led story lessons (Arrival, The taxi, The hotel, Konbini and shopping, The restaurant, Izakaya and help), 17–21 minutes each, in `course/lesson1.mp3` … `lesson6.mp3`. An English teacher (Kokoro `bm_george`) sets each scene; the Japanese is the woman's voice (`jf_alpha`). Key words are said syllable by syllable, then the sentence word by word, then at normal speed; the teacher explains how each sentence is put together, then it is built up from the end with pauses to repeat. Every lesson opens with a catch-up of earlier lessons and ends with a role-play and mixed practice.

**Transcript** (all six lessons): while a lesson plays, the Transcript button in the player opens a full-screen script that follows the audio. The teacher's lines are in English; Japanese lines show Japanese, romaji and English, and each syllable lights up as it is spoken. The page glides steadily with the audio and lines never change size. In a recall pause the answer stays hidden, with a countdown, until the voice says it (the Answers button shows it always). Tap a line to jump to it; Repeat line replays the current one, and a second press goes one line further back. The data is one small `course/lessonN.tl.json` per lesson, saved with the app so it works offline; the screen only follows the audio, so locked-screen listening works exactly the same.

Skip/previous (on screen, lock screen or earphones) jump between scenes; the place in each lesson is remembered on the phone. The lessons are included in **Save for offline**. Scripts and the recording code are on the `build-kit` branch in `course/`.

## Adding phrases

The build kit (scripts, phrase sources, individual audio clips and a step-by-step guide) is on the [`build-kit` branch](https://github.com/stufish-git/Learn-Japanese/tree/build-kit) — see `BUILD.md` there. New phrases flow automatically into their section, flashcards, Daily review, games, show-staff mode and the Hands-free phrase player once built.
