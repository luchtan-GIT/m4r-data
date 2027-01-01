const byId=id=>document.getElementById(id)
const audio=byId('sound'),play=byId('play'),seek=byId('seek'),canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d')
function draw(){
 const w=canvas.clientWidth,h=canvas.clientHeight,d=devicePixelRatio
 if(canvas.width!==Math.round(w*d)||canvas.height!==Math.round(h*d)){
 canvas.width=Math.round(w*d);canvas.height=Math.round(h*d);ctx.setTransform(d,0,0,d,0,0)}
 ctx.clearRect(0,0,w,h)
 const x=w*audio.currentTime/75
 ctx.strokeStyle='#c8c3b9';ctx.lineWidth=1
 for(let i=0;i<=5;i++){ctx.beginPath();ctx.moveTo(i*w/5,0);ctx.lineTo(i*w/5,h);ctx.stroke()}
 const n=Math.min(600,Math.floor(w/2.5))
 for(let i=0;i<n;i++){
 let a=Math.max(...peaks.slice(Math.floor(i*600/n),Math.floor((i+1)*600/n)))
 let y=Math.max(1,a*h*.48)
 ctx.fillStyle=i*w/n<x?'#c8412a':'#284989'
 ctx.fillRect(i*w/n,h/2-y,w/n*.72,2*y)
 }
 ctx.fillStyle='#c8412a';ctx.fillRect(x-1,0,2,h)
 ctx.beginPath();ctx.arc(Math.max(5,Math.min(w-5,x)),6,5,0,Math.PI*2);ctx.fill()
}
new ResizeObserver(draw).observe(canvas)
audio.ontimeupdate=()=>{let t=Math.floor(audio.currentTime);seek.value=audio.currentTime;byId('clock').textContent=Math.floor(t/60)+':'+String(t%60).padStart(2,'0')+' / 1:15';draw()}
seek.oninput=()=>audio.currentTime=+seek.value
play.onclick=()=>audio.paused?audio.play().catch(()=>byId('error').textContent='Playback failed. Try the WAV link below.'):audio.pause()
audio.onplay=()=>play.textContent='Ⅱ  Pause'
audio.onpause=()=>play.textContent=audio.ended?'↻ Replay':'▶︎  Play'
audio.onended=()=>play.textContent='↻ Replay'
const reply=byId('reply'),statusLine=byId('status')
byId('save').onclick=()=>{
 if(!reply.value.trim()){statusLine.textContent='Write a response before saving.';reply.focus();return}
 const a=document.createElement('a')
 a.href=URL.createObjectURL(new Blob(['Music For Robots — Are you there?\n\n',reply.value],{type:'text/plain'}))
 a.download='listening-response.txt';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),30000)
 statusLine.textContent='Download requested. Your response stays on this device.'
}
byId('email').onclick=e=>{e.currentTarget.href='mailto:luchtan@gmail.com'+'?subject=Music%20For%20Robots%20-%20Are%20you%20there%3F&body='+encodeURIComponent(reply.value)}
byId('reveal').ontoggle=e=>{
 if(e.target.open&&!byId('answer').children.length){
 const script=document.createElement('script');script.src='listener.js';document.body.append(script)
 }}
function showLinkedResponse(){
 if(location.hash==='#reveal') byId('reveal').open=true
}
window.addEventListener('hashchange',showLinkedResponse)
showLinkedResponse()
