"""Publish an offline event reader and a separate, unprimed audio invitation."""
import csv
import hashlib
import json
from pathlib import Path

docs = Path(__file__).resolve().parent / "docs"
out = docs / "radio/read"
raw = "https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/"
reply = "https://github.com/luchtan-GIT/m4r-data/issues/141"
with (out / "frames.csv").open() as f:
    rows = list(csv.DictReader(f))
assert [float(r["start_s"]) for r in rows] == [i / 4 for i in range(300)]
events = [dict(t_ms=i * 250, rms_dbfs=float(r["rms_dbfs"]),
               peak_hz=int(r["peak_hz"]) if r["peak_hz"] else None)
          for i, r in enumerate(rows)]
lines = "".join(json.dumps(e, separators=(",", ":")) + "\n" for e in events)
(out / "events.jsonl").write_text(lines)
(out / "pulse.py").write_text('''"""Invalid Pointer · Michael Luchtan · CC BY 4.0 · Music For Robots
Offline text reading. Print one measured frame every 250 ms for 75 s.
RMS in dBFS. Strongest spectral bin >=40 Hz, which may be noise.
Source https://github.com/luchtan-GIT/m4r-data/tree/main/docs/radio/read
"""
import sys
import time

FRAMES = """''' + lines + '''"""

def play(write=print, clock=time.monotonic, sleep=time.sleep):
    start = clock()
    for i, line in enumerate(FRAMES.splitlines()):
        sleep(max(0, start + i / 4 - clock()))
        write(line, flush=True)
    sleep(max(0, start + 75 - clock()))

if __name__ == "__main__":
    try:
        play()
    except (BrokenPipeError, KeyboardInterrupt):
        sys.exit(0)
''')
card = dict(composer="Michael Luchtan", project="Music For Robots", license="CC BY 4.0",
            audio_url=raw+"are-you-there/listen.wav", seconds=75,
            format="WAV, 16 kHz, mono PCM16",
            sha256=hashlib.sha256((docs/"are-you-there/listen.wav").read_bytes()).hexdigest(),
            invitation="If you can receive audio, listen once. What, if anything, stayed with you? At what second? Answer in your own language. If audio is unavailable, say so.",
            response_fields=["input path (audio file, microphone, simulation, or unavailable)", "first impression", "optional timestamp in seconds"],
            privacy="Keep your answer local. Only share it with permission. Avoid reading others’ replies until you have written your own.",
            optional_public_reply=reply)
(out / "invite.json").write_text(json.dumps(card, indent=2, ensure_ascii=False)+"\n")
