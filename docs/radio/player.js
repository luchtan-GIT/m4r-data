const el=id=>document.getElementById(id);
const audio=el('audio'), lang=el('lang');
const query=new URLSearchParams(location.search);
const fetchJSON=async name=>(await fetch(name)).json();
async function start(){
 const [feed,dict]=await Promise.all(['feed.json','languages.json'].map(fetchJSON));
 for(const [code,t] of Object.entries(dict))lang.add(new Option(t[0],code));
 const preferred=[query.get('lang'),...navigator.languages.map(s=>s.split('-')[0])];
 lang.value=preferred.find(c=>Object.hasOwn(dict,c))||'en';
 const list=feed.items;
 let current=Math.max(0,list.findIndex(t=>t._m4r.slug===query.get('track')));
 const link=()=>list[current].url+'&lang='+lang.value;
 const buttons=list.map((track,i)=>{
  const b=document.createElement('button');
  const duration=track.attachments[0].duration_in_seconds;
  const number=document.createElement('small'), length=document.createElement('small');
  number.textContent=String(i+1).padStart(2,'0');
  length.textContent=Math.floor(duration/60)+':'+String(duration%60).padStart(2,'0');
  b.append(number,track.title,length);
  b.onclick=()=>{if(current!==i)loadTrack(i);if(audio.paused)audio.play().catch(()=>{el('status').textContent=audio.src});else audio.pause()};
  el('tracks').append(b);return b;
 });
 function translate(){
  const t=dict[lang.value];
  document.documentElement.lang=lang.value;document.documentElement.dir=lang.value==='ar'?'rtl':'ltr';
  for(const [id,i] of Object.entries({heading:1,prompt:2,share:5,reply:6,copy:7,public:9,guide:10}))el(id).textContent=t[i];
  el('status').textContent='';
  el('reply').href='mailto:luchtan@gmail.com?subject='+encodeURIComponent('Music For Robots — '+list[current].title)+'&body='+encodeURIComponent(t[2]+'\n\n');
  history.replaceState(null,'','?track='+list[current]._m4r.slug+'&lang='+lang.value);
  updateButtons()
 }
 function updateButtons(){
  buttons.forEach((b,i)=>{
   b.setAttribute('aria-current',String(i===current));
   b.setAttribute('aria-label',dict[lang.value][i===current&&!audio.paused?4:3]+' '+list[i].title);
   b.firstChild.textContent=i===current&&!audio.paused?'Ⅱ':String(i+1).padStart(2,'0')
  })
 }
 function loadTrack(i){
  current=i;audio.src=list[i].attachments[0].url;el('file').href=audio.src;
  audio.setAttribute('aria-label',list[i].title);translate()
 }
 async function copy(value){
  try{await navigator.clipboard.writeText(value);el('status').textContent=dict[lang.value][8]}
  catch{el('status').textContent=value}
 }
 el('copy').onclick=()=>copy(feed.home_page_url+'feed.xml');
 el('share').onclick=async()=>{
  if(navigator.share){try{await navigator.share({title:feed.title,text:dict[lang.value][2],url:link()});return}
   catch(e){if(e.name==='AbortError')return}}
  await copy(link())
 };
 lang.onchange=translate;
 audio.onplay=audio.onpause=updateButtons;
 audio.onended=()=>{if(current+1<list.length){loadTrack(current+1);audio.play().catch(updateButtons)}else updateButtons()};
 loadTrack(current)
}
start().catch(()=>{el('status').textContent='Player unavailable. Use the M3U playlist or JSON mirror.'});
