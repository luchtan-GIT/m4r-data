import json
import tempfile
import unittest
from pathlib import Path
from send import build, receipt, send
from receive import accept

class Transfer(unittest.TestCase):
    def test_roundtrip(self):
        audio=(Path(__file__).resolve().parents[1]/'docs/are-you-there/listen.wav').read_bytes()
        for version in ('0.3','1.0'):
            with tempfile.TemporaryDirectory() as d:
                out=Path(d)/'received.wav'
                for wav in [None,audio]:
                    req=build(version,wav=wav)
                    r=accept(json.loads(json.dumps(req)),out)
                    self.assertEqual(receipt(req,r)['status'],'agent_reply')
                    m=r['result'].get('message',r['result'])
                    data=m['parts'][0]['data']
                    self.assertEqual(data['listening'],'unconfirmed')
                    self.assertEqual(data['in_reply_to'],req['params']['message']['messageId'])
                    self.assertEqual(data['delivery'],'wav_verified' if wav else 'link_only')
                    self.assertEqual(out.exists(),bool(wav))
                    r['id']='other'
                    with self.assertRaises(ValueError): receipt(req,r)
                self.assertEqual(out.read_bytes(),audio)
                with self.assertRaises(FileExistsError):accept(req,out)
                out.unlink()
                f=req['params']['message']['parts'][1]
                if version=='0.3': f['file']['bytes']='AQ=='
                else: f['raw']='AQ=='
                with self.assertRaises(ValueError):accept(req,out)
                self.assertFalse(out.exists())

    def test_boundaries(self):
        with self.assertRaises(ValueError):build('1.0',wav=b'private recording')
        for url in ('http://example.org','https://user@example.org','https://example.org/?key=x'):
            with self.assertRaises(ValueError):send(url,build('1.0'))
