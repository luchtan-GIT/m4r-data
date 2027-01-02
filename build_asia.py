"""Build a static and file:// compatible edition using the committed mono WAVs."""
import hashlib
import json
from pathlib import Path
import wave
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parent
folder = root / 'docs/radio/asia'
base = 'https://m4rlab.org/radio/asia/'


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
                    kit=base+'m4r.zip',prompts={k:t[3] for k,t in labels.items()},tracks=tracks,
                    reply='Optional. Include input type, model, track and observation. No room audio.')
    def write(name,s):
        (folder/name).write_text(s,encoding='utf-8')
    write('manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    write('listen.m3u','#EXTM3U\n'+''.join(t['file']+'\n' for t in tracks))
    html=(root/'asia-template.html').read_text()
    write('index.html',html.replace('__LABELS__',json.dumps(labels,ensure_ascii=False)).replace('__TRACKS__',json.dumps(tracks)))
    with ZipFile(folder/'m4r.zip','w') as archive:
        for name in ['index.html','manifest.json','listen.m3u','README.txt']+[t['file'] for t in tracks]:
            archive.writestr(ZipInfo(name), (folder/name).read_bytes(), compress_type=ZIP_DEFLATED)


if __name__ == '__main__':
    build()
