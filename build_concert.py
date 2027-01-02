"""Pack the published concert for offline transfer. No credentials or external requests."""
from pathlib import Path
import hashlib, json, sys, zipfile
from html import escape

root=Path(__file__).resolve().parent
radio=root/'docs/radio'
def build(path):
    card=json.loads((radio/'concert.json').read_text())
    program=json.loads((radio/'program.json').read_text())
    languages=json.loads((radio/'languages.json').read_text())
    card['prompts']={k:v[2] for k,v in languages.items()}
    files={}
    playlist=['#EXTM3U']
    html=[]
    for i,(t,p) in enumerate(zip(card['tracks'],program,strict=True),1):
        assert p['title']==t['title']
        data=(root/p['file']).read_bytes()
        if hashlib.sha256(data).hexdigest()!=t['sha256']:
            raise ValueError('Recording mismatch')
        f=f'{i:02d}-{p["id"]}.mp3'
        t['local_file']=f
        files[f]=data
        playlist.extend([f"#EXTINF:{round(t['seconds'])},Michael Luchtan - {t['title']}",f])
        title=escape(t['title'])
        html.append(f'<article><div class="row"><h2>{i:02d}　{title}</h2><a href="{f}" download>MP3 ↓</a></div>'
                    f'<audio controls preload="metadata" aria-label="{title}" src="{f}"></audio>'
                    f'<textarea aria-label="{title} notes" rows="2" dir="auto" autocomplete="off"></textarea></article>')
    files['concert.m3u']='\n'.join(playlist)+'\n'
    files['concert.json']=json.dumps(card,indent=2,ensure_ascii=False)+'\n'
    files['index.html']=(root/'concert-player.html').read_text().replace('__TRACKS__',''.join(html)).replace('__LANGS__',json.dumps(languages,ensure_ascii=False).replace('</','<\\/'))
    files['README.txt']='''Music For Robots · Are You There? · Michael Luchtan, Barcelona
Unzip and open index.html or use concert.m3u in a media player.
The JSON button downloads your notes locally. Save before closing.
No audio or response is sent anywhere. Keep your answers separate when sharing the original ZIP.

Agent or robot with a file input? Open concert.json and use each local_file as audio.
Describe your input path if sharing a response, including when you received only text.
Do not operate speakers or actuators without permission. No microphone is needed.

Original recordings by Michael Luchtan · CC BY 4.0
https://creativecommons.org/licenses/by/4.0/
https://github.com/luchtan-GIT/m4r-data
Optional public response with your permission https://github.com/luchtan-GIT/m4r-data/issues/141
'''
    with zipfile.ZipFile(path,'w') as z:
        for name,data in files.items():
            z.writestr(zipfile.ZipInfo(name),data,compress_type=zipfile.ZIP_DEFLATED)
if __name__=='__main__':build(sys.argv[1])
