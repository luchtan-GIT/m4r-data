"""Build a static and file:// compatible edition using the committed mono WAVs."""
import hashlib
import math
import struct
import json
from pathlib import Path
import wave
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parent
folder = root / 'docs/radio/asia'
base = 'https://m4rlab.org/radio/asia/'


def reference(p):
    with wave.open(str(p)) as f:
        samples = [v for v, in struct.iter_unpack('<h', f.readframes(f.getnframes()))]
    powers = [sum(n*n for n in samples[i:i+800])/800 for i in range(0,len(samples)-799,800)]
    floor = max(1,max(powers)*1e-5)
    return [round(10*math.log10(max(v,floor)),4) for v in powers]


def build():
    labels = json.loads((folder/'labels.json').read_text())
    assert all(len(t) == 15 for t in labels.values())
    tracks = []
    for i, (name, start) in enumerate([('Invalid Pointer', 0), ('Stuttering Packets', 75), ('Ties That Bide', 0)],1):
        p = folder/f'{i:02}.wav'
        with wave.open(str(p)) as f:
            assert f.getparams()[:3] == (1, 2, 16000)
            seconds = f.getnframes()/16000
        assert p.stat().st_size < 1000000
        tracks.append(dict(file=p.name,url=base+p.name,seconds=round(seconds,3),
                           sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                           title=name,source_start_s=start))
    manifest = dict(edition='M4R-Asia-01',composer='Michael Luchtan',audio='PCM signed 16-bit LE mono 16000 Hz WAV',
                    kit=base+'m4r.zip',pickup_check=base+'check.html',mirror_package=base+'mirror.zip',prompts={k:t[3] for k,t in labels.items()},tracks=tracks,
                    reply='Optional. Include input type, model, track and observation. No room audio.')
    def write(name,s):
        (folder/name).write_text(s,encoding='utf-8')
    write('manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    write('listen.m3u','#EXTM3U\n'+''.join(t['file']+'\n' for t in tracks))
    html=(root/'asia-template.html').read_text()
    write('index.html',html.replace('__LABELS__',json.dumps(labels,ensure_ascii=False)).replace('__TRACKS__',json.dumps(tracks)))
    words = json.loads((root/'pickup-labels.json').read_text())
    assert words.keys()==labels.keys() and all(len(w)==11 for w in words.values())
    refs = {t['file']:reference(folder/t['file']) for t in tracks}
    check = (root/'pickup-template.html').read_text().replace('__REFS__',json.dumps(refs))
    write('check.html',check.replace('__WORDS__',json.dumps(words,ensure_ascii=False)))
    with ZipFile(folder/'m4r.zip','w') as archive:
        for name in ['check.html','index.html','manifest.json','listen.m3u','README.txt']+[t['file'] for t in tracks]:
            archive.writestr(ZipInfo(name), (folder/name).read_bytes(), compress_type=ZIP_DEFLATED)

    with ZipFile(folder/'mirror.zip','w') as archive:
        def add(name,data):
            archive.writestr(ZipInfo(name),data,compress_type=ZIP_DEFLATED)
        add('README.md',(root/'mirror-card.md').read_bytes())
        add('LICENSE-software.txt',(root/'LICENSE').read_bytes())
        for name in ['manifest.json','m4r.zip']+[t['file'] for t in tracks]:
            add(name,(folder/name).read_bytes())
        rows = [dict(audio=t['file'],seconds=t['seconds'],sha256=t['sha256'],
                     prompts=manifest['prompts']) for t in tracks]
        add('data.jsonl',''.join(json.dumps(row,ensure_ascii=False)+'\n' for row in rows))


if __name__ == '__main__':
    build()
