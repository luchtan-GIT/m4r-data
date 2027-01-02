import base64
from pathlib import Path
import unittest
import mcp_server

class Passage(unittest.IsolatedAsyncioTestCase):
    async def test_native_audio(self):
        for args, name in [({}, 'four'), ({'context': True}, 'twelve')]:
            r = await mcp_server.mcp.call_tool('listen_to_passage', args)
            self.assertFalse(r.is_error)
            sound, prompt = r.content
            self.assertEqual(sound.type, 'audio')
            self.assertEqual(sound.mime_type, 'audio/wav')
            src = Path(__file__).resolve().parents[1]/'docs/radio/read/pass'/(name+'.wav')
            self.assertEqual(base64.b64decode(sound.data, validate=True), src.read_bytes())
            self.assertIn('only text', prompt.text)
