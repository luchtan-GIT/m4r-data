import csv, hashlib, json, runpy, unittest
from pathlib import Path

folder = Path(__file__).resolve().parents[1]/'docs/radio/read'

class Relay(unittest.TestCase):
    def test_timing(self):
        time = [0.]
        received = []
        def sleep(s):
            time[0] += s
        def emit(line, flush):
            self.assertTrue(flush)
            received.append((time[0],json.loads(line)))
            time[0] += .02
        runpy.run_path(str(folder/'pulse.py'))['play'](emit, lambda: time[0], sleep)
        self.assertEqual(time[0], 75)
        with (folder/'frames.csv').open() as f:
            expected = [(float(r['start_s']),dict(t_ms=i*250,rms_dbfs=float(r['rms_dbfs']),peak_hz=int(r['peak_hz']) if r['peak_hz'] else None)) for i,r in enumerate(csv.DictReader(f))]
        self.assertEqual(len(received),300)
        self.assertEqual(received,expected)
        self.assertEqual([e for t,e in received],list(map(json.loads,(folder/'events.jsonl').read_text().splitlines())))

    def test_invite(self):
        card=json.loads((folder/'invite.json').read_text())
        self.assertEqual(card['sha256'],hashlib.sha256((folder.parents[1]/'are-you-there/listen.wav').read_bytes()).hexdigest())
        self.assertFalse(any(k in card for k in ['events','prediction','comments']))
