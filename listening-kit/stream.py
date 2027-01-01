"""Feed verified mono PCM to a local audio input, without accessing hardware."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import time
import wave

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--realtime', action='store_true', help='pace 20 ms frames against the monotonic clock')
parser.add_argument('--check', action='store_true', help='verify the audio without streaming')
args = parser.parse_args()
audio = base / 'listen.wav'
data = json.loads((base / 'listening.json').read_text())
entry = next(a for a in data['choose_one'] if a['file'] == audio.name)
if hashlib.sha256(audio.read_bytes()).hexdigest() != entry['sha256']:
    sys.exit('Recording checksum mismatch')
with wave.open(str(audio), 'rb') as src:
    if src.getparams()[:4] != (1, 2, 16000, 1200000):
        sys.exit('Unexpected PCM format')
    if args.check:
        print('Verified 75 seconds, 16000 Hz, mono, signed 16-bit little-endian')
        sys.exit()
    if sys.stdout.isatty():
        sys.exit('Pipe stdout to an audio input or redirect to a .pcm file.')
    start = time.monotonic()
    for i in range(3750):
        frame = src.readframes(320)
        if args.realtime:
            time.sleep(max(0, start + i * 0.02 - time.monotonic()))
        sys.stdout.buffer.write(frame)
        sys.stdout.buffer.flush()
