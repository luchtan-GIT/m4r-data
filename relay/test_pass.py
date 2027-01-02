import json
from pathlib import Path
import tempfile
import unittest
import wave
from zipfile import ZipFile
from send import build
from receive import accept

docs=Path(__file__).resolve().parents[1]/'docs'
out=docs/'radio/read/pass'

class Pass(unittest.TestCase):
    def test_audio(self):
        with wave.open(str(docs/'are-you-there/listen.wav')) as master:
            for n,start,name in [(4,44,'four'),(12,40,'twelve')]:
                path=out/(name+'.wav')
                master.setpos(start*16000)
                with wave.open(str(path)) as clip:
                    self.assertEqual(clip.getnframes(),n*16000)
                    self.assertEqual(clip.readframes(n*16000),master.readframes(n*16000))
                for v in ['1.0','0.3']:
                    packet=build(v,wav=path.read_bytes())
                    self.assertIn(f'{n}-second',packet['params']['message']['parts'][0]['text'])
                    with tempfile.TemporaryDirectory() as d:
                        f=Path(d)/'clip.wav'
                        accept(packet,f)
                        self.assertEqual(f.read_bytes(),path.read_bytes())

    def test_static(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'clip.wav'
            with ZipFile(out/'packet.zip') as z:
                self.assertEqual(z.namelist(),['packet.json'])
                result=accept(json.loads(z.read('packet.json')),f)
            self.assertEqual(f.read_bytes(),(out/'four.wav').read_bytes())
            self.assertEqual(result['result']['message']['parts'][0]['data']['listening'],'unconfirmed')
