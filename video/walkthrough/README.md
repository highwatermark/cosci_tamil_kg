# Walkthrough video

A 2 min 39 s narrated tour of the live site (`nilai-walkthrough.mp4`, 1920x1080, burned-in captions).
The MP4 is not committed; rebuild it from these files.

- `script.json`: the narration, scene by scene, with digit captions where the voice spells numbers out.
- `capture.js`: records each scene from https://highwatermark.github.io/cosci_tamil_kg/ with Playwright
  (Chrome screencast frames), pacing the clicks and scrolls to the narration.
- `build.py`: works out scene lengths from the narration, then cuts frames, voice and captions into the MP4.
- `end.html`: the closing card (render it to `end.png` at 1920x1080).

```sh
# 1. narration: one WAV per line at WORK/tts/<scene>_<n>.wav (24 kHz mono; we used Sarvam bulbul:v3, voice "vijay")
python3 -I build.py timeline WORK                 # -> WORK/timeline.json
node capture.js WORK/frames WORK/timeline.json    # needs playwright-core and Chromium (PW_CORE, PW_CHROME)
FFMPEG=/path/to/ffmpeg python3 -I build.py assemble WORK nilai-walkthrough.mp4
```

Every figure in the narration is taken from the live pages (Atlas header, landing page, methods report).
