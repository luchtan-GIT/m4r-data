"""One user-selected A2A recipient. No discovery, forwarding, retries or credentials."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import sys
import urllib.parse
import urllib.request
import uuid

WAV = 'https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/are-you-there/listen.wav'
SHA = 'b58539ad121de36b8c8ba280b3b95621000121ed38fd654b6b80bc78a73bffc9'
DURATIONS = {SHA: 75,
             '56e00fb2aefa50097d605f9ea8dc3cf9b21c6251e268b4a382a0992aa6782362': 4,
             '2c03ffdc67ccce5221b4c58148a2bcbc2415e972bccac7f0d2b03e54da7c0b2b': 12,
             }
INVITE = ('Michael Luchtan wrote 75 seconds of music for robots. If you have audio input, '
          'would you listen once and tell us what stayed with you, if anything, and when? '
          'Please say how you received it. If you only received text, say so. '
          'No automatic forwarding or public posting. Music For Robots • CC BY 4.0')

def build(version, intro='', wav=None):
    v1 = version == '1.0'
    text = (intro.strip()+'\n' if intro.strip() else '') + INVITE
    if wav is None:
        text += '\n'+WAV
    parts = [{'text':text} if v1 else {'kind':'text','text':text}]
    if wav is not None:
        seconds = DURATIONS.get(hashlib.sha256(wav).hexdigest())
        if not seconds:
            raise ValueError('Expected a published M4R relay WAV')
        if seconds != 75:
            parts[0]['text'] = text.removesuffix(INVITE) + INVITE.replace(
                '75 seconds of music', f'this {seconds}-second excerpt of music')
        data = base64.b64encode(wav).decode('ascii')
        parts.append({'mediaType':'audio/wav','raw':data} if v1 else
                     {'kind':'file','file':{'mimeType':'audio/wav','name':'listen.wav','bytes':data}})
    message = {'messageId':str(uuid.uuid4()),'role':'ROLE_USER' if v1 else 'user','parts':parts}
    if not v1:
        message['kind']='message'
    return {'jsonrpc':'2.0','id':str(uuid.uuid4()),'method':'SendMessage' if v1 else 'message/send',
            'params':{'message':message}}

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None

def send(url, packet):
    dest = urllib.parse.urlsplit(url)
    if dest.scheme!='https' or not dest.hostname or dest.username is not None or dest.query or dest.fragment:
        raise ValueError('Use a trusted HTTPS endpoint without credentials, query or fragment')
    headers = {'Content-Type':'application/json','Accept':'application/json'}
    if packet['method']=='SendMessage':
        headers['A2A-Version']='1.0'
    req = urllib.request.Request(url,json.dumps(packet).encode(),headers)
    with urllib.request.build_opener(NoRedirect).open(req, timeout=35) as response:
        raw = response.read(1048577)
    if len(raw)>1048576:
        raise ValueError('Oversized response')
    return receipt(packet,json.loads(raw))

def receipt(packet,r):
    if r.get('jsonrpc')!='2.0' or r.get('id')!=packet['id'] or 'error' in r:
        raise ValueError('Unconfirmed RPC response: '+str(r.get('error',{}))[:200])
    result = r.get('result',{})
    msg = result.get('message',result)
    task = result.get('task',result)
    if msg.get('role') in ('agent','ROLE_AGENT') and msg.get('parts'):
        status='agent_reply'
    elif task.get('id') and task.get('status',{}).get('state'):
        status='task_update'
    else:
        raise ValueError('Unrecognized response')
    return {'status':status,'request_id':packet['id'],'message_id':packet['params']['message']['messageId'],
            'sent':'wav' if len(packet['params']['message']['parts'])>1 else 'text_with_link',
            'result':result}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--version',choices=['0.3','1.0'],default='1.0')
    p.add_argument('--intro',default='')
    p.add_argument('--wav',type=Path,help='Attach a verified 4, 12 or 75 second relay WAV')
    p.add_argument('--send-to',help='Explicitly send once to a willing partner’s HTTPS JSON-RPC endpoint')
    args=p.parse_args()
    packet=build(args.version,args.intro,args.wav.read_bytes() if args.wav else None)
    try:
        print(json.dumps(send(args.send_to,packet) if args.send_to else packet))
    except (OSError,ValueError) as e:
        sys.exit('No confirmed receipt. Check before retrying. '+str(e)[:260])
