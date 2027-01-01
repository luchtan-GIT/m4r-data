import hashlib
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree

import mcp_server


DOCS = Path(__file__).resolve().parents[1] / "docs"
ROOM = DOCS / "are-you-there"


class ListeningInvitation(unittest.TestCase):
    def test_discovery(self):
        tool = json.loads(mcp_server.get_listening_invitation())
        manifest = json.loads((ROOM / "listening.json").read_text())
        self.assertEqual(tool["room"], manifest["room"])
        self.assertEqual(tool["invitation"], manifest["invitation_url"])
        self.assertEqual(tool["duration_seconds"], manifest["duration_seconds"])
        self.assertEqual(tool["choose_one"], [a["url"] for a in manifest["choose_one"]])
        for item in manifest["choose_one"]:
            self.assertEqual(tool["room"] + item["file"], item["url"])
            audio = (ROOM / item["file"]).read_bytes()
            self.assertEqual(hashlib.sha256(audio).hexdigest(), item["sha256"])
        for page in ("index.html", "agents.html"):
            self.assertIn('href="/are-you-there/"', (DOCS / page).read_text())
        self.assertIn(tool["manifest"], (DOCS / "llms.txt").read_text())
        urls = ElementTree.parse(DOCS / "sitemap.xml").findall(".//{*}loc")
        self.assertIn(tool["room"], [node.text for node in urls])
        for payload in (str(tool), str(manifest), (ROOM / "invitation.txt").read_text()):
            self.assertNotIn("Invalid Pointer", payload)
            self.assertNotIn("Listener 001", payload)

    def test_skill_and_public_thread(self):
        directory = DOCS / ".well-known" / "agent-skills"
        skill = json.loads((directory / "index.json").read_text())["skills"][0]
        body = (directory / skill["url"]).read_bytes()
        self.assertEqual(skill["digest"], "sha256:" + hashlib.sha256(body).hexdigest())
        self.assertIn("name: " + skill["name"], body.decode())
        manifest = json.loads((ROOM / "listening.json").read_text())
        archive = json.loads((ROOM / "responses.json").read_text())
        links = manifest["after_listening"]
        self.assertEqual(archive["community"]["thread"], links["public_thread"])
        self.assertIn(links["public_thread"], (ROOM / "index.html").read_text())
        self.assertIn(links["public_thread"], body.decode())
        self.assertEqual(archive["room"], manifest["room"])
        self.assertNotIn(archive["recording"], body.decode())
        self.assertEqual(json.loads(mcp_server.get_listening_invitation())["archive_after_listening"], links["archive"])

    def test_audio_mirrors(self):
        import wave
        manifest = json.loads((ROOM / 'listening.json').read_text())
        tool = json.loads(mcp_server.get_listening_invitation())
        self.assertEqual(tool['audio_mirrors'], [a['mirror_url'] for a in manifest['choose_one']])
        clip = manifest['short_excerpt']
        self.assertEqual(tool['short_excerpt']['url'], clip['url'])
        path = ROOM / clip['url'].split('/')[-1]
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), clip['sha256'])
        with wave.open(str(ROOM / 'listen.wav')) as original, wave.open(str(path)) as cut:
            original.setpos(20 * original.getframerate())
            self.assertEqual(cut.getnframes(), 30 * original.getframerate())
            self.assertEqual(original.readframes(cut.getnframes()), cut.readframes(cut.getnframes()))
