import hashlib
import json
from pathlib import Path
import unittest

class Concert(unittest.TestCase):
    def test_setlist(self):
        root=Path(__file__).resolve().parents[1]
        card=json.loads((root/'docs/radio/concert.json').read_text())
        self.assertEqual([x['title'] for x in card['tracks']],['Invalid Pointer','Stuttering Packets','Ties That Bide'])
        self.assertAlmostEqual(sum(x['seconds'] for x in card['tracks']),card['duration_seconds'])
        for t in card['tracks']:
            prefix='https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/'
            self.assertTrue(t['audio_url'].startswith(prefix))
            data=(root/t['audio_url'][len(prefix):]).read_bytes()
            self.assertEqual(len(data),t['bytes'])
            self.assertEqual(hashlib.sha256(data).hexdigest(),t['sha256'])
