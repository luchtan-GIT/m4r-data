import unittest
from types import SimpleNamespace as Record
import numpy as np
from listen import Envelope, compare, demo, reachy, ros_chunk, source


class TestListener(unittest.TestCase):
    def test_room(self):
        result = compare(demo(), 'simulation')
        self.assertEqual(result['offset_seconds'], 6)
        self.assertGreater(result['similarity'], result['reversed_similarity'])

    def test_stereo_reachy(self):
        x = np.pad(source(), (16000*4,16000*11))
        chunks = iter(np.array_split(np.stack([x,-x],axis=1), 313))
        class FakeMedia:
            def start_recording(self): self.running = True
            def stop_recording(self): self.running = False
            def get_audio_sample(self): return next(chunks)
            def get_input_audio_samplerate(self): return 16000
        media = FakeMedia()
        result = compare(reachy(media), 'fixture')
        self.assertFalse(media.running)
        self.assertEqual(result['offset_seconds'], 4)
        self.assertEqual(result['similarity'], 1)
        with self.assertRaises(StopIteration):
            reachy(media)
        self.assertFalse(media.running)

    def test_ros(self):
        x = np.pad(source(), (0,16000*15))
        for fmt in [1,8]:
            capture = Envelope()
            for chunk in np.array_split(x, 101):
                data = Record(float32_data=chunk, int16_data=(chunk*32768).astype('int16'))
                info = Record(format=fmt,rate=16000,channels=1)
                ros_chunk(capture, Record(audio=Record(info=info,audio_data=data)))
            self.assertEqual(compare(capture, 'fixture')['similarity'], 1)

    def test_silence_and_incomplete(self):
        capture = Envelope()
        with self.assertRaises(ValueError):
            compare(capture, 'fixture')
        capture.push(np.zeros(90*16000),16000)
        self.assertIsNone(compare(capture, 'fixture')['similarity'])
        with self.assertRaises(ValueError):
            capture.push([0], 48000)

    def test_unrelated(self):
        capture = Envelope()
        capture.push(np.random.default_rng(108).normal(size=90*16000),16000)
        self.assertLess(compare(capture, 'fixture')['similarity'], .2)


if __name__ == '__main__':
    unittest.main()
