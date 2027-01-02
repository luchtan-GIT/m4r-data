import csv
import hashlib
from pathlib import Path
import unittest

DOCS = Path(__file__).resolve().parents[1] / 'docs'
READ = DOCS / 'radio/read'


class Reading(unittest.TestCase):
    def test_map(self):
        text = (READ / 'map.txt').read_text()
        self.assertIn(hashlib.sha256((DOCS / 'are-you-there/listen.wav').read_bytes()).hexdigest(), text)
        with (READ / 'frames.csv').open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([float(r['start_s']) for r in rows], [i/4 for i in range(300)])
        lines = text.splitlines()[-38:]
        for i in range(19):
            chunk = rows[16*i:16*i+16]
            self.assertEqual(lines[2*i+1].split()[1:], [r['peak_hz'] or '-' for r in chunk])
            for j, k in enumerate(['low','mid','high']):
                self.assertEqual(lines[2*i].split()[4+2*j], ''.join(r[k] for r in chunk))
