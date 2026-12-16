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
   (`en_voices.npz` always fails this check, because the file records when it was made. The `.bin` files are the ones that matter.)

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
| `disp.py` | What the transcript shows for each spoken string: proper Japanese with readings, romaji and English. |
| `check_readings.py` | Run before recording: finds strings the voice would misread, and syllable counts that don't match. |
| `make_dur_model.py` | One-off per set-up: exposes the voice model's own timings. `lesson.py` needs its output. |
| `transcript.py` | Turns a recorded lesson's timeline into `lessonN.tl.json`. |
| `update_lesson.py` | Puts a re-recorded lesson's length, scene times and version numbers into both pages, `sw.js` and `course.json`. |
| `transcript_patch.py` | The Transcript screen (CSS, HTML, JS), already applied to both pages. |
| `course.json` | Lesson names, lengths and scene start times, as injected into the app. |
| `course_patch.py` | Adds the Audio course to a page that doesn't have it yet (already applied to both `index.html` on `main` and the Claude-artifact page). |

Script rules agreed with Stu:
- Key words syllable by syllable first, then the sentence word by word, then normal speed. (Cutting a natural recording into syllables sounded like a skipping CD — don't.)
- After each phrase, explain how the sentence is put together (topic わ, が, から, か, verb last).
- Every prompt says exactly what to say: either the English to translate, or the situation plus what to say. Never a bare question whose answer is something else.
- Numbers: always the English before the Japanese. Teach in three rounds: learn (English, Japanese, repeat), recall in order, recall mixed up. Never a long count from memory. George says "Number four", not "Four" (single number words came out unclear).
- Each lesson opens with a catch-up of earlier lessons and reuses earlier patterns.

- In slow, split-up lines, write a lone は as ハ, and ひゃ as ヒャ. The voice reads a lone は as the particle "wa" and a split ひゃ as "hiya". (Lessons 1 and 2 were re-recorded on 16 Dec 2026 to fix お・は・よう, は・ら・え・ま・す and ひゃ・く.)

### Re-recording a lesson, or adding one

The lessons live in two places that must be kept the same: `index.html` and `course/` on `main`, and the version inside Claude (an artifact). `japan-phrases.html` on this branch is a copy of the Claude version's page.

1. Once per set-up: `python3 course/make_dur_model.py`.
2. Edit `lessonN.py` (and `phr.py` for new Japanese). Add any new spoken string to `disp.py`, then run `python3 check_readings.py` in `course/` until nothing is left to look at.
3. `mkdir -p /home/claude/course`, then in `course/`: `nohup python3 lessonN.py &`. Allow 10 to 15 minutes on two cores; that is longer than one shell call, so poll. Run lessons one after another, not side by side. It writes the mp3, its scene list and its timeline to `/home/claude/course/`.
4. `python3 transcript.py N` makes `lessonN.tl.json`. If it stops over a missing string or a syllable count, fix `disp.py` and run it again; no new recording is needed.
5. `python3 update_lesson.py N <audio version> <main>/index.html japan-phrases.html <main>/sw.js`. Use the next number up for the audio version (lessons 1 and 2 are on 22, lesson 3 on 21, 4 to 6 on the page's `AV`). Phones then fetch only that lesson.
6. Copy the mp3 to `course/lessonN.mp3` and the timing file to `course/lessonN.tl.json`.
7. Bump `CORE` in `sw.js`, test, and push `main`.
8. Publish the same page, mp3 and timing file to the Claude version, then commit this branch.

Recording is deterministic: with the same script and model files the mp3 comes out byte for byte the same (checked on all six lessons), so `cmp` shows whether the audio really changed. If only `disp.py` changed, skip the mp3 and just raise that lesson's `tl` in both pages and its `?v=` in `sw.js`.

A brand-new lesson also needs an entry in `AUC` in both pages and its `tl.json` in `CORE_FILES` in `sw.js`.

### How the Transcript screen works

- It only reads the audio's position, so the lesson plays the same whether or not it is open, and with the screen locked.
- **The glide:** `txPath` joins each line's start time to its place on the page, then smooths that path over time, looking ahead as well as back, so the next line is arriving before it is spoken. Lines must keep a fixed height whatever their state, or the path goes wrong. Change only colour and opacity. (An earlier version enlarged the current line and felt jumpy.)
- **Recall and repeat:** `y` after a question hides its answer until it is spoken. `y` straight after the same phrase, or after "Again." or "Once more.", shows it as "Repeat it". `txLeaks` finds other copies of a hidden answer nearby and fades them out during the pause.
- `transcript.py` describes the timing file's format at the top.
- To change the screen, edit it in `index.html` and make the same change in the Claude version. `transcript_patch.py` records the version first applied on 16 Dec 2026 and only works on a page without a transcript.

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
