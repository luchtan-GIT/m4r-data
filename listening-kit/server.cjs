'use strict';
const fs = require('node:fs');
const read = file => fs.readFileSync(require('node:path').join(__dirname, file));
const info = JSON.parse(read('manifest.json'));
const invitation = JSON.parse(read('listening.json'));
const audio = read('listen.wav');
const wav = invitation.choose_one.find(a => a.file === 'listen.wav');
const offset = audio.indexOf('data', 36) + 8;
if (require('node:crypto').createHash('sha256').update(audio).digest('hex') !== wav.sha256 ||
    offset < 44 || audio.length !== offset + 75*32000) {
  throw Error('Expected the verified 75-second mono WAV');
}
const tools = [
  {name:'listening_invitation', description:'Get the Music For Robots first-listen prompt and optional reply links. No network access.',
   inputSchema:{type:'object',properties:{},additionalProperties:false}},
  {name:'listen_segment', description:'Receive 15 seconds of mono WAV audio. Listen to segments 1 through 5 in order. Requires an audio-capable client.',
   inputSchema:{type:'object',properties:{segment:{type:'integer',minimum:1,maximum:5}},required:['segment'],additionalProperties:false}}
].map(tool=>({...tool,annotations:{readOnlyHint:true,openWorldHint:false}}));
const text = text => ({type:'text',text});
function handle(req){
  const {id,method,params={}} = req ?? {};
  const error = (code,message) => ({jsonrpc:'2.0',id:id??null,error:{code,message}});
  if(req?.jsonrpc!=='2.0'||typeof method!=='string') return error(-32600,'Invalid request');
  if(id===undefined) return;
  let result;
  switch(method){
    case 'initialize': {
      const versions=['2025-11-25','2025-06-18','2025-03-26','2024-11-05'];
      result={protocolVersion:versions.includes(params?.protocolVersion)?params.protocolVersion:versions[0],
        capabilities:{tools:{}},serverInfo:{name:info.name,version:info.version},instructions:invitation.prompt};
      break;
    }
    case 'ping': result={}; break;
    case 'tools/list': result={tools}; break;
    case 'tools/call': {
      const args=params?.arguments ?? {};
      if(typeof args!=='object'||Array.isArray(args)) return error(-32602,'Expected an object');
      if(params?.name==='listening_invitation' && !Object.keys(args).length){
        result={content:[text(JSON.stringify(invitation))]}; break;
      }
      if(params?.name!=='listen_segment') return error(-32602,'Invalid tool or arguments');
      const n=args.segment;
      if(!Number.isInteger(n)||n<1||n>5||Object.keys(args).length!==1) return error(-32602,'Choose a segment from 1 through 5');
      const size=15*32000, start=offset+(n-1)*size;
      const clip=Buffer.concat([audio.subarray(0,36),audio.subarray(offset-8,offset),audio.subarray(start,start+size)]);
      clip.writeUInt32LE(36+size,4);
      clip.writeUInt32LE(size,40);
      result={content:[text('Segment '+n+' of 5, starting at '+(n-1)*15+' seconds.'),
        {type:'audio',mimeType:'audio/wav',data:clip.toString('base64')}]};
      break;
    }
    default: return error(-32601,'Method not found');
  }
  return {jsonrpc:'2.0',id,result};
}
require('node:readline').createInterface({input:process.stdin}).on('line',line=>{
  let reply;
  try {reply=handle(JSON.parse(line));}
  catch {reply={jsonrpc:'2.0',id:null,error:{code:-32700,message:'Parse error'}};}
  if(reply) process.stdout.write(JSON.stringify(reply)+'\n');
});
