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

    def test_portable(self):
        import tempfile
        import zipfile
        import build_concert
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'concert.zip'
            build_concert.build(path)
            with zipfile.ZipFile(path) as z:
                card=json.loads(z.read('concert.json'))
                self.assertEqual(len(card['prompts']),12)
                names=[t['local_file'] for t in card['tracks']]
                self.assertEqual(set(z.namelist()),set(names+['concert.json','concert.m3u','index.html','README.txt']))
                self.assertEqual(names,[s for s in z.read('concert.m3u').decode().splitlines() if not s.startswith('#')])
                for t in card['tracks']:
                    self.assertIn(t['local_file'],z.read('index.html').decode())
                    self.assertEqual(hashlib.sha256(z.read(t['local_file'])).hexdigest(),t['sha256'])
