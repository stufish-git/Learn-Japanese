# Build kit — adding phrases to Learn Japanese

This branch holds everything needed to add phrases, words or dialogue lines to the app
at https://stufish-git.github.io/Learn-Japanese/ (the app itself is on `main`).
It was used for every content update since the first release.

## What's here

| Path | What it is |
|---|---|
| `breakdown.py`, `new_sections.py`, `extra.py` | Phrase sources: English, Japanese, romaji, tips and word-by-word breakdowns. **New phrases go at the end of `extra.py`.** |
| `dialogues.py`, `lessons.py`, `prices.py`, `vocab.py`, `react_phrases.py` | Dialogues, lessons, price drills, food & drink words, end-screen reactions |
| `kk/` | Voice generation (Kokoro), syllable timing extraction, Hands-free phrase-player blocks |
| `sprites.py`, `spaced2.py` | Build the combined sound files and the Spaced versions |
| `comic/` | Comic drawing code (`comic.js`) and dialogue poses (`cmx.py`) |
| `tools/` | The patch scripts used for the last updates — templates for injecting new data into the app |
| `data/` | Current build state: phrase list and order (`master.json`), sound-file offsets, syllable timings, phrase-player index, word map |
| `audio/` | Every individual clip (per phrase, word and dialogue line, both voices). Needed to rebuild the combined files without regenerating everything. |

## 0. Set up a session

1. Check out this branch and run `sh setup.sh` (restores `/home/claude/...` layout, installs packages).
2. Download the voice model into `/home/claude/kk/` from Hugging Face `onnx-community/Kokoro-82M-v1.0-ONNX`
   (the Hugging Face domains must be allowed in the session's network settings):
   - `onnx/model_quantized.onnx` → save as `model.onnx`
   - `voices/jf_alpha.bin`, `voices/jm_kumo.bin` (Japanese woman / man)
   - `voices/bf_emma.bin`, `voices/bm_george.bin`, `voices/bf_isabella.bin`, `voices/bm_lewis.bin` (English prompts),
     then build `en_voices.npz` from the four English `.bin` files
     (`np.savez('en_voices.npz', **{n: np.fromfile(n+'.bin', np.float32).reshape(-1,1,256) for n in [...]})`).
3. Check the files against `data/model-sha256.txt`. **Use exactly these files**: the syllable timings depend on them.

## 1. Add a phrase (the recipe used for introductions, itadakimasu, otsumami…)

1. **Write it** at the end of `extra.py`, in its section's list:
   `(english, japanese, romaji, 'h' if staff say it else '', tip, kana_reading_or_None, [word chunks])`.
   Each chunk is `(japanese, romaji, meaning, kana_reading_or_None)`. Use a kana reading wherever the voice might misread kanji.
2. **Register it** in `master.json` (insert after the last phrase of its section, bump that section's count) —
   see the top of `tools/add_intros.py`.
3. **Check the reading**: `cd kk && python3 -c "from synth import ph; print(ph('…'))"` and compare with the romaji.
4. **Generate audio** (both voices; only missing clips are made):
   `cd kk && python3 gen_stage2.py jf_alpha /home/claude/audio2 /home/claude/dlg /home/claude/words`
   then the same with `jm_kumo /home/claude/audio-m /home/claude/dlg-m /home/claude/words-m`.
5. **Rebuild sound files**: `python3 spaced2.py && python3 sprites.py` (from `/home/claude`).
6. **Syllable timings**: `cd kk && python3 timings.py && python3 build_tim.py && python3 build_wtim.py`.
   (`timings.py` needs `/tmp/model_duronly.onnx` — the duration-only cut of the model; see the comment at the top of `kk/timings.py`.)
7. **Hands-free block**: `cd kk && python3 build_units.py` (rebuilds `hf.mp3`, `hf-m.mp3` and their index).
8. **Inject into the app**: adapt `tools/add_intros.py` (phrase rows, BD, OFF, READ, LESSONS) and refresh `SYL`/`HFU`
   in both `japan-phrases.html` (Claude version) and `index.html` (`main` branch).
9. **Version bumps** so phones fetch new files: `AV` in `index.html`; `MEDIA` cache name in `sw.js` and `index.html`; `CORE` in `sw.js`.
10. **Check** every clip against its slice of the combined files (alignment check in the conversation history: all must match), test, publish, push.

Then tap **Save for offline** on the phone.

Adding several phrases in one batch costs about the same as adding one.

## 2. The audio course (Hands-free → Audio course)

Six teacher-led lessons, one mp3 each, in `course/` on `main`. Everything to change or re-record them is in `course/` here:

| File | What it is |
|---|---|
| `lesson.py` | The recording engine: George (`bm_george`) narrates; any `{かな}` inside his line is spoken by the Japanese voice (`jf_alpha`), so Japanese words are never read by the English voice. Helpers: `g` teacher line, `j` Japanese, `y` pause then answer, `teach` (syllables → word by word → normal speed), `chain` (build from the end), `m` scene marker. Pause = 1.3 s + 1.8 × phrase length. |
| `phr.py` | Every Japanese line used, written in kana for reading accuracy (は written わ and を written お where the voice needs it; kanji only where kana misreads, e.g. 拝見, 免税). |
| `lesson1.py` … `lesson6.py` | The scripts. Edit the English or Japanese here. |
| `course.json` | Lesson names, lengths and scene start times, as injected into the app. |
| `course_patch.py` | Adds the Audio course to a page that doesn't have it yet (already applied to both `index.html` on `main` and the Claude-artifact page). |

Script rules agreed with Stu:
- Key words syllable by syllable first, then the sentence word by word, then normal speed. (Cutting a natural recording into syllables sounded like a skipping CD — don't.)
- After each phrase, explain how the sentence is put together (topic わ, が, から, か, verb last).
- Every prompt says exactly what to say: either the English to translate, or the situation plus what to say. Never a bare question whose answer is something else.
- Numbers: always the English before the Japanese. Teach in three rounds: learn (English, Japanese, repeat), recall in order, recall mixed up. Never a long count from memory. George says "Number four", not "Four" (single number words came out unclear).
- Each lesson opens with a catch-up of earlier lessons and reuses earlier patterns.

To re-record lesson N: `cd course && nohup python3 lessonN.py &` and poll (about 10 minutes on two cores — longer than one shell call allows). It writes `Lesson N - ….mp3` and its scene list. Copy the mp3 to `course/lessonN.mp3` on `main`, update that lesson's `dur` and `ch` in `AUC` in `index.html`, raise its own `v` there (so phones fetch just that file, not all the audio) and `CORE` in `sw.js`, then push.

### Lesson transcripts (`lessonN.tl.json`)

The app's Transcript screen reads one small timing file per lesson. `lesson.py` now logs a timeline while it records, and the recording is deterministic: re-running all six lessons gave files byte-identical to the live mp3s, so a transcript can be made for an existing lesson without changing its audio.

1. Once per set-up: `python3 course/make_dur_model.py` (exposes the voice model's own durations beside the audio; needs `model.onnx` in `kk/`).
2. In `course/`: `nohup python3 lessonN.py &` (10 to 15 minutes). Then `cmp` the new mp3 with `course/lessonN.mp3` on `main`. Identical: leave the live mp3 alone. Different: publish the new mp3 too (raise that lesson's `v`).
3. `python3 transcript.py N`. It lists any spoken string missing from `disp.py` (proper Japanese with readings, romaji, English) and any whose syllables don't add up. Fix those and run it again; it does not need a new recording.
4. Copy `lessonN.tl.json` to `course/` on `main`, add `"tl": 1` to that lesson in `AUC` in `index.html`, add `'course/lessonN.tl.json?v=1'` to `CORE_FILES` in `sw.js`, and bump `CORE`.

`transcript_patch.py` holds the screen itself (CSS, HTML, JS), already applied to `index.html` on `main`.
Known slips in the recordings (Dec 2026): in the slow lines `お、は、よう` (lesson 1) and `は、ら、え、ま、す` (lesson 2) the voice reads a lone は as the particle "wa". Writing that syllable in katakana (ハ) in the script avoids it when the lesson is next re-recorded.

The glide: `txPath` joins each line's start time to its position, then smooths that path over time, looking ahead as well as back. Lines must keep a fixed height whatever their state, or the path goes wrong.

A recall line (`y` after a question) hides its answer; a repeat (`y` straight after the same phrase, or after "Again." / "Once more.") shows it.

## 3. Staff lines, What staff say and Signs (Dec 2026)

| File | What it is |
|---|---|
| `staff.py` | Every staff line (`'h'` phrases) used by Practice → Staff and Hands-free → What staff say, with the reply phrase ids. Add a new `'h'` phrase here to include it. |
| `signs.py` | The Signs tab: sign, kana for the voice, romaji, meaning, tip, look (`st-…` CSS class) and group. |
| `kk/build_staff.py` | Builds `hfs.mp3` / `hfs-m.mp3` (staff line in the OTHER voice → pause → English → your reply → gap → reply again) and `signs.mp3` / `signs-m.mp3` with `sgoff.json`. Needs `/tmp/S.json` (copy `data/S.json`). |
| `tools/patch_app.py`, `tools/feat*.js`, `tools/feat.css` | The patch that added all of this to the page (already applied). For a later update, refresh the data the same way: `STAFF`, `HFSU`, `SGN`, `SGOFF` constants in `index.html`. |

After adding phrases, also re-run `kk/build_staff.py` if any staff line or reply changed, and bump `AV`.
`data/S.json` is the app's phrase rows (English etc.) that `kk/build_units.py` reads as `/tmp/S.json`.
The duration-only model for `timings.py`: extract `/encoder/Round_output_0` from `model.onnx` with `onnx.utils.Extractor` (add a value_info for that name first) and save as `/tmp/model_duronly.onnx`.

## Notes

- Readings: misaki (Japanese → phonemes) occasionally misreads kanji (e.g. 何時, 日本). Kana overrides live in `kk/fix.json` and in the chunk readings.
- Exact timings come from the voice model's own duration predictions (`/encoder/Round` output), so the timing pass must use the same model and the same input text as the audio. `timings.py` checks every clip's length against the real file.
- The older recorded Hands-free sessions (`learn/`, `learn-m/` on `main`) are not rebuilt by this kit; the phrase player replaces them.
