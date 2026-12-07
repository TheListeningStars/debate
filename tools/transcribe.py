#!/usr/bin/env python3
"""Transcribe a round with mlx-whisper (large-v3-turbo) and clean its YouTube auto-captions.

Usage: .venv/bin/python tools/transcribe.py rounds/<slug> [--clip SECONDS]
Writes  rounds/<slug>/transcript_whisper.txt   lines: [h:mm:ss] text
        rounds/<slug>/transcript_captions.txt  same format, from audio.en.srt
Runs up to 7 transcriptions at once (mkdir-based lock slots).
"""
import os, re, sys, time, glob

MODEL = "mlx-community/whisper-large-v3-turbo"


def ts(sec):
    sec = int(sec)
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


def captions(d):
    srt = glob.glob(os.path.join(d, "*.srt"))
    if not srt:
        return
    out, seen = [], []
    for block in open(srt[0], encoding="utf-8", errors="replace").read().split("\n\n"):
        lines = block.strip().splitlines()
        if len(lines) < 3:
            continue
        m = re.match(r"(\d+):(\d+):(\d+)", lines[1])
        if not m:
            continue
        h, mi, s = map(int, m.groups())
        # auto-captions roll: each caption line shows up in 2+ consecutive blocks
        for line in lines[2:]:
            text = re.sub(r"<[^>]+>|\[\\h_+\\h\]", "", line).strip()
            if not text or text in seen[-3:]:
                continue
            seen.append(text)
            out.append(f"[{ts(h * 3600 + mi * 60 + s)}] {text}")
    open(os.path.join(d, "transcript_captions.txt"), "w").write("\n".join(out) + "\n")


def acquire(slots=7):
    lockdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".whisper_locks")
    os.makedirs(lockdir, exist_ok=True)
    while True:
        for i in range(slots):
            p = os.path.join(lockdir, f"slot{i}")
            try:
                os.mkdir(p)
                return p
            except FileExistsError:
                pass
        time.sleep(20)


def main():
    d = sys.argv[1]
    clip = float(sys.argv[sys.argv.index("--clip") + 1]) if "--clip" in sys.argv else None
    captions(d)
    audio = next(f for f in glob.glob(os.path.join(d, "audio.*")) if f.endswith((".m4a", ".webm", ".mp3", ".opus")))
    import mlx_whisper
    slot = acquire() if clip is None else None
    try:
        kw = dict(path_or_hf_repo=MODEL, language="en", condition_on_previous_text=False,
                  initial_prompt="College policy debate round. 1AC, 1NC, 2AC, 2NC, 1NR, 1AR, 2NR, 2AR, cross-ex, topicality, framework, kritik, counterplan, disad, permutation, condo.")
        if clip:
            kw["clip_timestamps"] = [0, clip]
        r = mlx_whisper.transcribe(audio, **kw)
    finally:
        if slot:
            os.rmdir(slot)
    lines, prev = [], None
    for s in r["segments"]:
        t = s["text"].strip()
        if not t or t == prev:  # drop hallucinated repeats
            continue
        prev = t
        lines.append(f"[{ts(s['start'])}] {t}")
    name = "transcript_whisper_test.txt" if clip else "transcript_whisper.txt"
    open(os.path.join(d, name), "w").write("\n".join(lines) + "\n")
    print("done", d, len(lines), "segments")


if __name__ == "__main__":
    main()
