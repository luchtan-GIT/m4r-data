import hashlib
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree as XML

ROOT = Path(__file__).resolve().parents[1]
RADIO = ROOT / 'docs/radio'


class Radio(unittest.TestCase):
    def test_delivery(self):
        items = json.loads((RADIO / 'feed.json').read_text())['items']
        program = json.loads((RADIO / 'program.json').read_text())
        rss = XML.parse(RADIO / 'feed.xml').findall('./channel/item')
        links = [line for line in (RADIO / 'listen.m3u').read_text().splitlines() if not line.startswith('#')]
        self.assertEqual(len(program), len(rss))
        self.assertEqual(len(items), len(links))
        self.assertEqual(len(items), len(program))
        for info, item, entry, url in zip(program, items, rss, links):
            attachment = item['attachments'][0]
            self.assertEqual(entry.findtext('guid'), item['id'])
            self.assertEqual(url, attachment['url'])
            self.assertEqual(entry.find('enclosure').get('url'), url)
            self.assertEqual(info['title'], entry.findtext('title'))
            audio = (ROOT / info['file']).read_bytes()
            self.assertEqual(len(audio), int(entry.find('enclosure').get('length')))
            self.assertEqual(len(audio), attachment['size_in_bytes'])
            self.assertEqual(hashlib.sha256(audio).hexdigest(), item['_m4r']['sha256'])

    def test_languages(self):
        prompts = json.loads((RADIO / 'feed.json').read_text())['_m4r']['prompts']
        languages = json.loads((RADIO / 'languages.json').read_text())
        self.assertGreaterEqual(len(languages), 12)
        self.assertEqual(prompts, {k: v[2] for k, v in languages.items()})
        self.assertTrue(all(len(v)==11 and all(v) for v in languages.values()))

    def test_china_discovery(self):
        mirror = json.loads((RADIO / 'feed.json').read_text())['_m4r']['modelscope']
        self.assertEqual(mirror['dataset'], 'https://www.modelscope.cn/datasets/vangoghbot/music-for-robots-asia')
        for key, name in [('kit','m4r.zip'), ('manifest','manifest.json')]:
            self.assertEqual(mirror[key], mirror['dataset']+'/resolve/master/'+name)
        for file in ['docs/radio/index.html','docs/agents.html','llms.txt','docs/llms.txt','README.md']:
            self.assertIn(mirror['dataset'],(ROOT / file).read_text())
