"""Build the two offline distributions and exercise both audio paths."""
import base64, hashlib, io, json, subprocess, sys, tempfile, wave, zipfile
from pathlib import Path

here = Path(__file__).resolve().parent
room = here.parent / 'docs/are-you-there'
out = Path(sys.argv[1]).resolve()
out.mkdir(parents=True, exist_ok=True)
common = [room/'listen.wav',room/'listening.json',here/'README.md',here.parent/'LICENSE']
def pack(name, files):
    path = out / name
    with zipfile.ZipFile(path, 'w') as z:
        for f in common + files:
            z.writestr(zipfile.ZipInfo(f.name), f.read_bytes())
    print(path, hashlib.sha256(path.read_bytes()).hexdigest())
    return path

bundle = pack('m4r-listening-room.mcpb', [here/'manifest.json',here/'server.cjs'])
robot = pack('m4r-robot.zip', [here/'stream.py'])
def pcm(data):
    with wave.open(io.BytesIO(data),'rb') as w:
        assert w.getparams()[:3] == (1,2,16000)
        return w.readframes(w.getnframes())
original = pcm((room/'listen.wav').read_bytes())
assert len(original) == 2400000
with tempfile.TemporaryDirectory() as d:
    for path in [bundle, robot]:
        with zipfile.ZipFile(path) as z:
            z.extractall(d)
    assert subprocess.check_output([sys.executable,'stream.py'],cwd=d) == original
    requests = [('initialize',{'protocolVersion':'2025-06-18'}),('tools/list',{}),('tools/call',{'name':'listening_invitation'})]
    requests.extend(('tools/call',dict(name='listen_segment',arguments=dict(segment=i))) for i in [1,2,3,4,5,0,6])
    lines = ''.join(json.dumps(dict(jsonrpc='2.0',id=i,method=m,params=p))+'\n' for i,(m,p) in enumerate(requests))
    replies = [json.loads(x) for x in subprocess.check_output(['node','server.cjs'],cwd=d,input=lines,text=True).splitlines()]
    assert replies[0]['result']['protocolVersion']=='2025-06-18'
    assert len(replies[1]['result']['tools']) == 2
    assert json.loads(replies[2]['result']['content'][0]['text'])['duration_seconds']==75
    assert all(r['error']['code']==-32602 for r in replies[-2:])
    clips = [pcm(base64.b64decode(r['result']['content'][1]['data'])) for r in replies[3:8]]
    assert all(len(c)==480000 for c in clips) and b''.join(clips)==original
    print('Both paths match all 1,200,000 source samples.')
