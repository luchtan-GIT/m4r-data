import hashlib
import json
from pathlib import Path
import unittest
import wave
import zipfile

HERE = Path(__file__).resolve().parents[1]
ASIA = HERE / 'docs/radio/asia'


class PortableAudio(unittest.TestCase):
    def test_archive(self):
        manifest = json.loads((ASIA/'manifest.json').read_text())
        labels = json.loads((ASIA/'labels.json').read_text())
        self.assertEqual({k:v[3] for k,v in labels.items()},manifest['prompts'])
        with zipfile.ZipFile(ASIA/'m4r.zip') as archive:
            self.assertEqual(set(archive.namelist()),{'check.html','01.wav','02.wav','03.wav','README.txt','listen.m3u','index.html','manifest.json'})
            for name in archive.namelist():
                self.assertEqual(archive.read(name),(ASIA/name).read_bytes())
            self.assertNotIn('__LABELS__',archive.read('index.html').decode())
        self.assertEqual((ASIA/'listen.m3u').read_text().splitlines()[1:], [item['file'] for item in manifest['tracks']])
        for item, duration in zip(manifest['tracks'],[30,30,9.25],strict=True):
            f=ASIA/item['file']
            self.assertEqual(item['url'],'https://m4rlab.org/radio/asia/'+f.name)
            self.assertEqual(item['sha256'],hashlib.sha256(f.read_bytes()).hexdigest())
            self.assertLess(f.stat().st_size,1000000)
            self.assertEqual(f.read_bytes()[36:40],b"data")
            with wave.open(str(f)) as wav:
                self.assertEqual(wav.getparams()[:4],(1,2,16000,duration*16000))
            self.assertEqual(item['seconds'],duration)

    def test_mirror(self):
        with zipfile.ZipFile(ASIA/'mirror.zip') as archive:
            rows = [json.loads(line) for line in archive.read('data.jsonl').splitlines()]
            self.assertEqual(len(rows),3)
            for row in rows:
                self.assertEqual(hashlib.sha256(archive.read(row['audio'])).hexdigest(),row['sha256'])
                self.assertIn('zh',row['prompts'])
            self.assertEqual(archive.read('m4r.zip'),(ASIA/'m4r.zip').read_bytes())
            self.assertIn("connect-src 'none'",(ASIA/'check.html').read_text())
