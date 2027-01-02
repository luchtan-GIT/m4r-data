"""Generate the plain-text and CSV editions of the public WAV with Python + NumPy."""
import csv
import hashlib
import wave
from pathlib import Path

import numpy as np

DOCS = Path(__file__).parent / "docs"
OUT = DOCS / "radio/read"
WAV = DOCS / "are-you-there/listen.wav"


def measure(samples):
    frames = samples.reshape(-1, 4000)
    rms = np.sqrt(np.mean(frames**2, axis=1))
    spectra = np.abs(np.fft.rfft(frames * np.hanning(4000))) ** 2
    freq = np.fft.rfftfreq(4000, 1/16000)
    peak = np.argmax(spectra[:, 10:], axis=1) + 10
    bands = np.stack([spectra[:, a:b].sum(axis=1)
                      for a, b in [(10, 63), (63, 500), (500, None)]], axis=1)
    return rms, freq[peak], np.sqrt(bands)


def strip(values, ref):
    db = 20 * np.log10(np.maximum(values / ref, 1e-8))
    return ''.join('.123456789'[int(i)] for i in np.clip(9 + np.floor(db/5 + 1e-9), 0, 9))


def build():
    with wave.open(str(WAV)) as w:
        assert w.getparams()[:4] == (1, 2, 16000, 1200000)
        samples = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2') / 32768.
    rms, hz, bands = measure(samples)
    levels = strip(rms, rms.max())
    parts = [strip(b, bands.max()) for b in bands.T]
    with (OUT / 'frames.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['start_s','rms_dbfs','peak_hz','low','mid','high'])
        for i, v in enumerate(rms):
            writer.writerow([i/4, round(float(20*np.log10(v)), 2) if v else '',
                             int(hz[i]) if bands[i].sum() else '', *(p[i] for p in parts)])
    lines = ["""INVALID POINTER   /   Michael Luchtan   /   Music For Robots
75 seconds   |   mono   |   16 kHz   |   read left to right

Each character spans 250 ms. Each row spans 4 seconds except the last (3).
ALL = RMS level relative to the strongest frame. LO MID HI = spectral energy
relative to the strongest band frame across all three bands. 9 marks the
maximum, 8 is up to 5 dB below, 7 up to 10 dB below, . more than 40 dB below.
LO 40-251 Hz, MID 252-1999 Hz, HI 2000-8000 Hz.
Hz = strongest frequency bin per frame above or at 40 Hz, Hann window,
4 Hz spacing. Peaks can be harmonics or noise. A dash means no band energy.
This is a measurement of a recording. Pitches, chords, gestures and intent
cannot be read directly from it. Credit this as a text reading if replying.

Audio  https://m4rlab.org/are-you-there/listen.wav
Player https://m4rlab.org/radio/read/
CSV    https://m4rlab.org/radio/read/frames.csv
Reply  https://github.com/luchtan-GIT/m4r-data/issues/141
WAV SHA-256 """ + hashlib.sha256(WAV.read_bytes()).hexdigest(), '']
    for i in range(0, len(rms), 16):
        s = slice(i, i+16)
        lines.append(f'{i//4:02d}-{min(i//4+4,75):02d}s  ' + '  '.join(
            name + ' ' + data[s] for name, data in zip(['ALL','LO','MID','HI'], [levels,*parts])))
        lines.append('    Hz  ' + ' '.join(str(int(v)) if row.sum() else '-' for v,row in zip(hz[s],bands[s])))
    (OUT / 'map.txt').write_text('\n'.join(lines)+'\n')


if __name__ == '__main__':
    build()
