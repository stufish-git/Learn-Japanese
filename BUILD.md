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

## Notes

- Readings: misaki (Japanese → phonemes) occasionally misreads kanji (e.g. 何時, 日本). Kana overrides live in `kk/fix.json` and in the chunk readings.
- Exact timings come from the voice model's own duration predictions (`/encoder/Round` output), so the timing pass must use the same model and the same input text as the audio. `timings.py` checks every clip's length against the real file.
- The older recorded Hands-free sessions (`learn/`, `learn-m/` on `main`) are not rebuilt by this kit; the phrase player replaces them.
