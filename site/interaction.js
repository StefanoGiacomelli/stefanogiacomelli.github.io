const textOf=(en,ita)=>it?ita:en;
const updateLists=all('.library').map(box=>{
 const entries=Array.from(box.querySelectorAll('.entry')),input=box.querySelector('input'),out=box.querySelector('output'),more=box.querySelector('.expand'),clear=box.querySelector('.clear'),buttons=Array.from(box.querySelectorAll('.choice'));
 let kind='all',full=false;
 input.dataset.orig=input.placeholder;
 function update(){
  input.placeholder=textOf(input.dataset.orig,input.dataset.ph);input.setAttribute('aria-label',input.placeholder);
  const words=input.value.toLowerCase().trim().split(/\s+/);
  const hits=entries.filter(e=>(kind==='all'||e.dataset.tag===kind)&&words.every(w=>(e.textContent+' '+(e.dataset.doi||'')).toLowerCase().includes(w)));
  const n=Number(box.dataset.n);
  for(const entry of entries){const pos=hits.indexOf(entry);entry.hidden=pos<0||(!full&&pos>=n)}
  for(const btn of buttons)btn.setAttribute('aria-pressed',String(btn.dataset.kind===kind));
  out.textContent=(full?hits.length:Math.min(n,hits.length))+' / '+hits.length;
  more.hidden=hits.length<=n;more.textContent=full?textOf('Show less','Mostra meno'):textOf('Show all','Mostra tutto')+' ('+hits.length+')';
  more.setAttribute('aria-expanded',String(full));clear.hidden=kind==='all'&&!input.value;
  message.hidden=!!hits.length;message.textContent=textOf('No results for this search.','Nessun risultato per questa ricerca.');
 }
 const message=document.createElement('p');message.className='soft';box.insertBefore(message,more.parentElement);
 input.oninput=()=>{full=false;update()};
 for(const btn of buttons)btn.onclick=()=>{kind=btn.dataset.kind;full=false;update()};
 clear.onclick=()=>{input.value='';kind='all';full=false;update();input.focus({preventScroll:true});box.scrollIntoView({block:'start'})};
 more.onclick=()=>{full=!full;update();if(!full)box.scrollIntoView({block:'start'})};
 return update
});
const shelf=$('.shelf'),widgets=all('.widget'),slugs=widgets.map(a=>a.dataset.slug);
shelf.dataset.total=widgets.length;
const snapshot=%%SNAPSHOT%%;
const validStat=a=>Array.isArray(a)&&a.length===2&&a.every(x=>Number.isSafeInteger(x)&&x>=0);
let recent=snapshot,busy=false,liveStats=false;
try{
 const cache=JSON.parse(memory.get('git-public-v2'));
 if(Date.parse(cache.date)>Date.parse(snapshot.date)&&slugs.every(s=>validStat(cache.values[s])))recent=cache;
}catch{}
function syncInfo(){
 const fmt=new Intl.DateTimeFormat(it?'it-IT':'en-US',{day:'numeric',month:'short',year:'numeric'});
 const date=fmt.format(new Date(recent.date));
 for(const w of widgets){
   const [stars,forks]=recent.values[w.dataset.slug],target=w.querySelector('.ghdata');
   target.textContent='☆ '+stars+'   ·   '+forks+' fork'+(!it&&forks!==1?'s':'');
   target.title=textOf('Stars and forks on GitHub','Stelle e fork su GitHub')+' · '+date;
 }
 const status=$('.sync');
 status.textContent=liveStats?textOf('Updated from GitHub','Aggiornato da GitHub'):textOf('GitHub · as of ','GitHub · dati del ')+date;
}
function localize(){for(const update of updateLists)update();syncInfo()}
async function repoData(){
 if(busy||!globalThis.fetch||!globalThis.AbortController)return;
 busy=true;
 const control=new AbortController(),timeout=setTimeout(()=>control.abort(),10000);
 try{
  const result=await fetch('https://api.github.com/users/StefanoGiacomelli/repos?per_page=100&type=owner',{signal:control.signal,referrerPolicy:'no-referrer',credentials:'omit'});
  if(!result.ok)return;
  const data=await result.json(),values={};
  if(!Array.isArray(data))return;
  for(const slug of slugs){
   const rec=data.find(r=>!r.private&&r.full_name?.toLowerCase()===('stefanogiacomelli/'+slug).toLowerCase());
   const pair=[rec?.stargazers_count,rec?.forks_count];
   if(!validStat(pair))return;
   values[slug]=pair
  }
  const clock=Date.parse(result.headers.get('date'))||Date.now();
  if(clock<Date.parse(recent.date))return;
  recent={date:new Date(clock).toISOString(),values};liveStats=true;
  memory.set('git-public-v2',JSON.stringify(recent))
 }catch{}finally{busy=false;clearTimeout(timeout);syncInfo()}
}
addEventListener('online',()=>{if(!liveStats)repoData()});
if(!('IntersectionObserver' in window))repoData();
if('IntersectionObserver' in window){
 const watch=new IntersectionObserver(([e])=>{if(e.isIntersecting){watch.disconnect();repoData()}},{rootMargin:'430px'});watch.observe(shelf);
 const intro=new IntersectionObserver(es=>{for(let e of es)if(e.isIntersecting){intro.unobserve(e.target);if(!paused&&!reduce.matches)e.target.animate([{transform:'translateY(17px)',opacity:.23},{transform:'translateY(0)',opacity:1}],{duration:510,easing:'cubic-bezier(.21,.76,.19,1)'})}},{threshold:0});
 for(const node of all('.folio h3,.widget,.group'))intro.observe(node)
}
const jumps=nav.map(a=>$(a.hash));

