#!/bin/sh
# Restore the build layout the scripts expect (they use absolute paths under /home/claude).
# Run from the root of a checkout of the build-kit branch:  sh setup.sh
set -e
H=/home/claude
mkdir -p $H/kk $H/comic $H/words
cp *.py $H/
cp kk/* $H/kk/
cp comic/* $H/comic/
cp data/master.json data/offsets.json data/doffsets.json data/noffsets.json data/tim.json data/hf.json data/hf-m.json data/spon.json $H/ 2>/dev/null || true
for d in audio2 audio-m words words-m dlg dlg-m pr pr-m; do mkdir -p $H/$d; cp -r audio/$d/. $H/$d/; done
cp data/words-map.json $H/words/map.json
pip install --break-system-packages -q kokoro-onnx==0.6.1 "misaki[ja]==0.7.4" pyopenjtalk-plus onnxruntime onnx numpy
echo "Layout restored. Now fetch the voice model files into $H/kk (see BUILD.md, step 0)."
