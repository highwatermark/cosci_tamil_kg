#!/usr/bin/env python3
"""Assemble the walkthrough video from narration WAVs and captured frames.

    python3 -I build.py timeline WORK     # scene lengths from WORK/tts/*.wav -> WORK/timeline.json
    node capture.js WORK/frames WORK/timeline.json
    python3 -I build.py assemble WORK OUT.mp4

Needs ffmpeg with libx264 and libass (set FFMPEG=/path/to/ffmpeg). Standard library only.
"""
import json, os, subprocess, sys, wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = json.loads((HERE / "script.json").read_text(encoding="utf-8"))
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")
LEAD, GAP, TAIL, END_CARD = 0.6, 0.45, 0.9, 6.0
RATE = 24000


def wav_seconds(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def plan(work):
    """Each scene: its length and where each narration line starts within it."""
    out = []
    for sc in S["scenes"]:
        if sc.get("card") == "end":
            out.append({"id": sc["id"], "length": END_CARD, "lines": []}); continue
        t, lines = LEAD + (0.6 if sc.get("card") == "title" else 0), []
        for i, ln in enumerate(sc["lines"]):
            f = Path(work) / "tts" / f"{sc['id']}_{i}.wav"
            d = wav_seconds(f)
            lines.append({"file": str(f), "start": t, "dur": d, "text": ln.get("caption", ln["text"]), "lang": ln["lang"]})
            t += d + GAP
        out.append({"id": sc["id"], "length": round(t - GAP + TAIL, 2), "lines": lines})
    return out


def write_audio(scenes, path):
    total = sum(s["length"] for s in scenes)
    buf = bytearray(int(total * RATE) * 2)
    off = 0.0
    for s in scenes:
        for ln in s["lines"]:
            with wave.open(ln["file"]) as w:
                assert w.getframerate() == RATE and w.getsampwidth() == 2 and w.getnchannels() == 1, ln["file"]
                data = w.readframes(w.getnframes())
            at = int((off + ln["start"]) * RATE) * 2
            buf[at:at + len(data)] = data
        off += s["length"]
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(bytes(buf))


def ass_time(t):
    h, t = divmod(t, 3600); m, s = divmod(t, 60)
    return "%d:%02d:%05.2f" % (h, m, s)


def chunks(text, words=11):
    """Split a line into caption chunks at sentence and clause ends, about `words` words each."""
    import re
    parts, cur = [], []
    for tok in text.split():
        cur.append(tok)
        if len(cur) >= words or (len(cur) >= 5 and re.search(r"[.:;!?]$", tok)) or (len(cur) >= 8 and tok.endswith(",")):
            parts.append(" ".join(cur)); cur = []
    if cur:
        if parts and len(cur) < 3: parts[-1] += " " + " ".join(cur)
        else: parts.append(" ".join(cur))
    return parts


def write_captions(scenes, path):
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: en,Helvetica Neue,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H9A101010,0,0,0,0,100,100,0,0,3,14,0,2,200,200,64,1
Style: ta,Tamil Sangam MN,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H9A101010,0,0,0,0,100,100,0,0,3,14,0,2,200,200,64,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    rows, off = [], 0.0
    for s in scenes:
        for ln in s["lines"]:
            parts = chunks(ln["text"]) if ln["lang"] != "ta-IN" else [ln["text"]]
            total = sum(len(p) for p in parts); t = off + ln["start"]
            for p in parts:
                d = ln["dur"] * len(p) / total
                rows.append("Dialogue: 0,%s,%s,%s,,0,0,0,,%s" % (ass_time(t), ass_time(t + d - 0.05), "ta" if ln["lang"] == "ta-IN" else "en", p))
                t += d
        off += s["length"]
    Path(path).write_text(head + "\n".join(rows) + "\n", encoding="utf-8")


def run(*args):
    r = subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", *args])
    if r.returncode:
        sys.exit("ffmpeg failed: %s" % " ".join(args[:12]))


def scene_video(work, s, out):
    meta = json.loads((Path(work) / "frames" / s["id"] / "frames.json").read_text())
    fr = meta["frames"]; L = s["length"]
    lst = Path(work) / "frames" / s["id"] / "list.txt"
    with lst.open("w") as f:
        for i, (name, t) in enumerate(fr):
            start = 0 if i == 0 else t
            end = fr[i + 1][1] if i + 1 < len(fr) else L
            f.write("file '%s'\nduration %.4f\n" % (name, max(0.001, end - start)))
        f.write("file '%s'\n" % fr[-1][0])
    run("-f", "concat", "-safe", "0", "-i", str(lst), "-t", "%.3f" % L,
        "-vf", "fps=30,scale=1920:1080:flags=lanczos,fade=t=in:st=0:d=0.35,fade=t=out:st=%.3f:d=0.35,format=yuv420p" % (L - 0.35),
        "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-an", str(out))


def card_video(png, L, out):
    run("-loop", "1", "-i", str(png), "-t", "%.3f" % L, "-vf", "fps=30,fade=t=in:st=0:d=0.5,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "16", str(out))


def main():
    cmd, work = sys.argv[1], Path(sys.argv[2])
    scenes = plan(work)
    if cmd == "timeline":
        (work / "timeline.json").write_text(json.dumps({s["id"]: s["length"] for s in scenes}, indent=1))
        print("total %.1f s" % sum(s["length"] for s in scenes)); return
    out = Path(sys.argv[3]); parts = work / "parts"; parts.mkdir(exist_ok=True)
    for s in scenes:
        v = parts / (s["id"] + ".mp4")
        if s["id"] == "s10_end": card_video(work / "end.png", s["length"], v)
        else: scene_video(work, s, v)
    (parts / "list.txt").write_text("".join("file '%s'\n" % (parts / (s["id"] + ".mp4")) for s in scenes))
    run("-f", "concat", "-safe", "0", "-i", str(parts / "list.txt"), "-c", "copy", str(work / "silent.mp4"))
    write_audio(scenes, work / "voice.wav")
    write_captions(scenes, work / "captions.ass")
    run("-i", str(work / "silent.mp4"), "-i", str(work / "voice.wav"),
        "-vf", "ass=%s:fontsdir=/System/Library/Fonts" % (work / "captions.ass"),
        "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", "-shortest", str(out))
    print("wrote", out)


if __name__ == "__main__":
    main()
