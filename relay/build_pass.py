"""Generate two exact excerpts and an offline packet from the released master."""
import hashlib
import json
from pathlib import Path
import wave
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from send import build, DURATIONS, SHA, WAV

docs = Path(__file__).resolve().parents[1]/'docs'
out = docs/'radio/read/pass'
source = docs/'are-you-there/listen.wav'
if hashlib.sha256(source.read_bytes()).hexdigest() != SHA:
    raise ValueError('Unexpected master')
out.mkdir(exist_ok=True)
root = WAV.split('are-you-there')[0]+'radio/read/pass/'
card = dict(composer='Michael Luchtan', title='Invalid Pointer', license='CC BY 4.0',
            question='Listen once to the short clip. What did you notice? Does the longer passage change your answer?',
            reply='Label the input route and the clip length. Keep notes private unless authorized to share.',
            clips=[], independent_first_listen=WAV, optional_reply='https://github.com/luchtan-GIT/m4r-data/issues/141')
with wave.open(str(source)) as src:
    for label, start, duration in [('four',44,4),('twelve',40,12)]:
        path=out/(label+'.wav')
        src.setpos(16000*start)
        with wave.open(str(path),'wb') as dest:
            dest.setparams(src.getparams())
            dest.writeframes(src.readframes(16000*duration))
        b=path.read_bytes()
        digest=hashlib.sha256(b).hexdigest()
        if DURATIONS.get(digest)!=duration:
            raise ValueError('Unexpected excerpt')
        card['clips'].append(dict(seconds=duration,audio_url=root+path.name,sha256=digest))
        if duration==4:
            packet=build('1.0',wav=b)
            # Static file IDs identify this edition only. Use send.py for unique per-peer IDs.
            packet['id']='m4r-four-1'
            packet['params']['message']['messageId']='m4r-four-1-offline'
            with ZipFile(out/'packet.zip','w') as archive:
                archive.writestr(ZipInfo('packet.json'),json.dumps(packet)+'\n',compress_type=ZIP_DEFLATED)
(out/'listen.json').write_text(json.dumps(card,indent=2)+'\n')
