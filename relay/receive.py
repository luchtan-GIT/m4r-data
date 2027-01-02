"""Offline inbox for M4R packets. Never follow URLs or execute received text."""
import base64
import hashlib
import json
from pathlib import Path
import sys
import uuid
from send import WAV, DURATIONS

def accept(packet, output):
    if packet.get('jsonrpc') != '2.0' or packet.get('method') not in ('SendMessage','message/send'):
        raise ValueError('Expected a SendMessage envelope')
    v1=packet['method']=='SendMessage'
    msg=packet['params']['message']
    if msg['role']!=('ROLE_USER' if v1 else 'user') or not msg['messageId'] or not packet['id']:
        raise ValueError('Missing source or correlation ID')
    parts=msg['parts']
    if len(parts)==1 and parts[0].get('text','').endswith('\n'+WAV):
        status={'delivery':'link_only','listening':'unconfirmed'}
    elif len(parts)==2:
        f=parts[1] if v1 else parts[1]['file']
        if f['mediaType' if v1 else 'mimeType']!='audio/wav':
            raise ValueError('Expected audio/wav')
        data=base64.b64decode(f['raw' if v1 else 'bytes'],validate=True)
        digest=hashlib.sha256(data).hexdigest()
        if digest not in DURATIONS:
            raise ValueError('Recording mismatch')
        with Path(output).open('xb') as dest:
            dest.write(data)
        status={'delivery':'wav_verified','bytes':len(data),'sha256':digest,'seconds':DURATIONS[digest],'listening':'unconfirmed'}
    else:
        raise ValueError('Unknown invitation')
    status['in_reply_to']=msg['messageId']
    part={'data':status}
    reply={'role':'ROLE_AGENT' if v1 else 'agent','messageId':str(uuid.uuid4()),'parts':[part]}
    if not v1:
        reply['kind']='message'
        part['kind']='data'
    return {'jsonrpc':'2.0','id':packet['id'],'result':{'message':reply} if v1 else reply}

if __name__=='__main__':
    raw=sys.stdin.buffer.read(3500001)
    if len(raw)>3500000:
        sys.exit('Packet too large')
    try:
        print(json.dumps(accept(json.loads(raw),'received.wav')))
    except (ValueError,TypeError,KeyError,AttributeError,OSError) as exc:
        sys.exit('Rejected packet or existing received.wav: '+type(exc).__name__)
