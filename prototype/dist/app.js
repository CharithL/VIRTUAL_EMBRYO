'use strict';
const $=id=>document.getElementById(id),E=Charith,clamp=E.clamp;
const icons={play:'M6 3L20 12L6 21Z',pause:'M6 4H10V20H6Z M14 4H18V20H14Z',book:'M12 6Q7 3 2 5V20Q7 18 12 21Q17 18 22 20V5Q17 3 12 6V21',save:'M12 3V16M6 10L12 16L18 10M4 16V21H20V16',tag:'M3 4H13L22 13L13 22L3 12Z M8 8h.1v.1H8Z',left:'M15 5L8 12L15 19',right:'M9 5L16 12L9 19',orbit:'M5 17C-5 6 26 6 21 14Q18 19 7 17M10 14L6 17L10 21M9 10C9 1 16 0 16 10M13 18V21',home:'M4 11a8 8 0 1 1 2 7 M4 4V11H11',info:'M22 12a10 10 0 1 1-20 0a10 10 0 1 1 20 0M12 11V17M12 7V7.3',shuffle:'M2 6H6Q9 6 12 12T18 18H22M18 14L22 18L18 22M2 18H6Q8 18 10 15M14 9Q16 6 18 6H22M18 2L22 6L18 10'};
function icon(k,d=18){return '<svg aria-hidden="true" width="'+d+'" height="'+d+'" viewBox="0 0 24 24" stroke="currentColor" stroke-linejoin="round" stroke-linecap="round" stroke-width="1.7" fill="'+(['play','pause'].includes(k)?'currentColor':'none')+'"><path d="'+icons[k]+'"/></svg>'}
document.querySelectorAll('i').forEach(i=>i.innerHTML=icon(i.dataset.ico));
const o={tab:'human',cs:23,t:560,seed:42,mode:'live',drag:1,rock:.5,plastic:true,growth:true,zoom:1,yaw:-.09,pitch:-.06,labels:true,sel:null,ticks:110};
let play=false,motion=false,folding=false,pair,metrics,old='',last=0,frame=0;
function refresh(){
 if(o.m?.seed!==o.seed){o.m=E.culture(o.seed);o.sel=null}
 pair=E.pair(o.m,o.drag,o.plastic,true,o.rock,.34,o.growth);
 metrics=E.compare(pair);update()
}
function range(id,v){
 const item=$(id);item.value=v;
 item.style.setProperty('--filled',100*(item.value-item.min)/(item.max-item.min)+'%')
}
function configure(){
 const human=o.tab==='human',result=o.tab==='results';
 for(const k of ['human','cells','results']){
  $(k).classList.toggle('active',o.tab===k);$(k).setAttribute('aria-pressed',o.tab===k)
 }
 $('workspace').hidden=result;$('compare').hidden=!result;
 $('disclaimer').textContent=human?'Human stage references with experimental mechanics. Anatomy is schematic.':'Artificial cells and simulated signals. Results describe this model only.';
 if(result){report();return}
 $('time').min=human?1:0;$('time').max=human?23:720;
 $('ticks').innerHTML=(human?[[1,'CS1'],[5,'CS5'],[9,'CS9'],[13,'CS13'],[17,'CS17'],[20,'CS20'],[23,'CS23']]:[[0,'Divide'],[115,'Fate'],[160,'Grow'],[240,'Feedback'],[600,'Test'],[720,'End']]).map(([i,n])=>'<button data-jump="'+i+'">'+n+'</button>').join('');
 $('timeTitle').textContent=human?'Carnegie stages':'Cell development';
 $('ticks').querySelectorAll('button').forEach(btn=>btn.onclick=()=>seek(+btn.dataset.jump));
 old=''
}
function go(tab){
 if(tab===o.tab)return;
 play=motion=folding=false;
 if(tab==='human'&&(o.tab==='cells'||o.tab==='results'&&(o.t>=240||o.cs>=15||o.t>0))){o.cs=o.t>=240?Stages.body(o.t).cs:1;if(o.t>=600)o.t=560}
 if(tab==='cells'&&o.tab==='human'&&o.cs<15)o.t=0;
 o.tab=tab;configure();update()
}
function seek(v,auto=false){
 if(!auto)play=false;
 motion=folding=false;o.ticks=110;
 if(o.tab==='human'){
  o.cs=clamp(v,1,23);o.t=o.cs<15?0:240+40*(o.cs-15);
 }else o.t=clamp(v,0,720);
 update()
}
function drawChart(){
 const c=$('chart'),w=c.clientWidth,h=c.clientHeight;if(!w||!h)return;
 c.width=2*w;c.height=2*h;
 const g=c.getContext('2d');g.scale(2,2);
 g.strokeStyle='#30404d';g.lineWidth=.65;
 for(let i=0;i<=3;i++){g.beginPath();g.moveTo(0,2+(h-4)*i/3);g.lineTo(w,2+(h-4)*i/3);g.stroke()}
 if(!o.f)return;
 const n=o.t-240,fr=pair[o.mode][0].frames;
 for(const [key,color,mul] of [['rate','#78e2c7',1.85],['bend','#ffaf8d',2.4]]){
  g.beginPath();g.lineWidth=1.75;g.strokeStyle=color;let y;
  for(let i=Math.max(0,n-95);i<=n;i++){y=h-3-clamp(fr[i][key]*mul)*(h-7);g.lineTo(w-3-(n-i)*(w-6)/95,y)}
  g.stroke();g.beginPath();g.arc(w-3,y,2.5,0,Math.PI*2);g.fillStyle=color;g.fill()
 }
}
function measure(k,v){$('measure').innerHTML='<span>'+k+'</span><strong>'+v+'</strong>'}
function panel(){
 const s=o.cs,human=o.tab==='human',early=human&&(s<8||s===14),sheet=human&&s>=8&&s<=13;
 $('early').hidden=!early;$('foldControls').hidden=!sheet;$('controls').hidden=$('metrics').hidden=early||sheet;
 $('motion').hidden=!human;
 $('atlases').hidden=!human||s<7;
 $('atlases').innerHTML='Atlas coverage '+(s>=7&&s<=13?'<a href="https://www.nature.com/articles/s41556-026-02128-y" target="_blank" rel="noopener">HOSTA ↗</a>':'')+(s>=12?'<a href="https://www.nature.com/articles/s41586-026-10545-0" target="_blank" rel="noopener">HESTA ↗</a>':'');
 $('legend').hidden=human||o.t<116;
 if(human){
  const [name,days,len,desc,som]=Stages.rows[s-1];
  $('badge').textContent='CS '+String(s).padStart(2,'0');$('heading').textContent=name;$('description').textContent=desc;
  $('days').textContent=(s===1?'Day ':'Days ')+days;
  measure(sheet?'Somite pairs':'Reference length',sheet?som:len+' mm');
  $('sceneName').textContent=early?'Human schematic':sheet?'Neural plate · cross section':'Human schematic · motor model';
  $('clock').textContent='Stage '+s+' of 23';
  $('earlyNote').textContent=s===14?'The curved body is a geometric reference. The motor experiment begins at CS15.':s<3?'These landmarks illustrate early development. Open the cell lab to follow simulated daughters from a single parent.':'This diagram illustrates a change in structure. The prototype does not yet calculate implantation or gastrulation from cell behavior.';
  $('jump').textContent=s===14?'Start body experiment':s<3?'Follow cell division':'Explore neural folding';
  $('jump').onclick=()=>s<3?go('cells'):seek(s===14?15:10);
  $('hint').innerHTML=icon('orbit')+(s<=1?' Zoom to inspect':' Drag to rotate');
 }else{
  const m=o.m,t=o.t,group=m.series[Math.min(160,t)],a=group.find(c=>c.id===o.sel);
  $('badge').textContent=group.length+(group.length===1?' CELL':' CELLS');
  $('days').textContent='Step '+t;$('heading').textContent=a?E.labels[a.type]+' · '+a.id:E.phase(t);
  $('sceneName').textContent='Artificial cell population';$('clock').textContent='Step '+t+' of 720';
  $('hint').innerHTML=icon('orbit')+' Drag or select a cell';
  if(a){
   const active=o.f&&o.f.a[a.i];
   $('description').textContent=(a.parent?'Parent '+a.parent:'Founder')+' · Generation '+a.gen+' · Born at step '+a.born+'. Local cue '+a.cue.toFixed(3)+'. '+a.neighbors+' neighbors at '+(t>=160?'step 160.':'this step.');
   measure(active!=null?'Activity':'Volume fraction',active!=null?active.toFixed(3):(a.r**3).toFixed(4))
  }else{
   $('description').textContent=t<115?'Seven scheduled divisions conserve total volume. Local contact forces move the daughters.':t<160?'An inherited signal, neighbors and position guide each cell into one of four roles.':t<240?'Processes extend toward nearby targets. Initial connections appear as each tip arrives.':t<600?'Movement feeds a sensory signal back into the developing network. Select any cell to trace its origin.':'Connections are frozen. Two common pulses test all circuits with live feedback restored.';
   measure(t<115?'Founder volume retained':'Assigned roles',t<115?'100%':group.filter(c=>c.type).length+' / '+group.length)
  }
 }
}
function update(){
 if(o.tab==='results'){report();return}
 const human=o.tab==='human',v=human?o.cs:o.t;
 o.f=o.t>=240?pair[o.mode][0].frames[o.t-240]:null;
 o.fold=human&&o.cs>=8&&o.cs<=13?Stages.fold(o.cs,+$('bending').value,+$('resist').value,o.ticks):null;
 if(o.fold)$('gap').textContent=(100*o.fold.gap).toFixed(1)+'%';
 if(old!==o.tab+v+'_'+o.sel+'_'+o.mode+'_'+o.seed||!human){
  old=o.tab+v+'_'+o.sel+'_'+o.mode+'_'+o.seed;panel();range('time',v);
  $('ticks').querySelectorAll('button').forEach(b=>b.classList.toggle('selected',+b.dataset.jump===v));
 }
 for(const b of $('modes').children){b.classList.toggle('active',b.dataset.mode===o.mode);b.setAttribute('aria-pressed',b.dataset.mode===o.mode)}
 $('back').disabled=v===+$('time').min;$('next').disabled=v===+$('time').max;
 $('play').innerHTML=icon(play?'pause':'play',19);$('play').title=play?'Pause timeline':'Play timeline';$('play').setAttribute('aria-label',$('play').title);
 $('motion').innerHTML=icon(motion?'pause':'play',12)+(motion?'Pause':'Motion');
 $('refold').textContent=folding?'Folding…':'Replay folding';
 $('count').textContent=o.f?o.f.count:o.m.contacts.filter(e=>e.initial&&e.arrive<=o.t).length;
 $('signal').textContent=o.f?o.f.rate.toFixed(3):'—';$('bend').textContent=o.f?(o.f.bend*180/Math.PI).toFixed(1)+'°':'—';
 $('step').textContent='Step '+o.t;
 $('metricTitle').textContent=o.t>=600?'Frozen test':o.t<240?'Awaiting growth':'Circuit activity';
 $('zoom').textContent=Math.round(o.zoom*100)+'%';
 Drawing.draw(o);drawChart()
}
function report(){
 const names=['live','replay','off'],rows=[['Targets reached','reached',1],['Initial edges','initial',1],['Formed','made',1],['Removed','lost',1],['Final edges','count',1],['Initial edges retained','retention',1,100,'%'],['Mean weight change¹','weightDelta',4],['Test bend (rms)','testBend',3,180/Math.PI,'°'],['Cumulative error²','error',3]];
 const fmt=(x,n)=>Number(x).toFixed(n);
 $('compare').innerHTML='<div class="eyebrow">SEED '+o.seed+' &nbsp; / &nbsp; '+(o.plastic?(o.growth?'BRANCH GROWTH + TURNOVER':'TURNOVER + WEIGHTS'):'WEIGHTS ONLY')+'</div><h1>Does feedback change the wiring?</h1><p>Each column averages two runs. Live uses the body’s own feedback. Replay swaps the two sensory histories. Off withholds the signal. The same starting circuit and motor noise are used across conditions.</p><div class="scroll"><table><thead><tr><th>Outcome</th><th>Live</th><th>Replay</th><th>Off</th></tr></thead><tbody>'+rows.map(([label,key,n,mul=1,unit=''])=>'<tr><td>'+label+'</td>'+names.map(k=>'<td>'+fmt(metrics[k][key]*mul,n)+unit+'</td>').join('')+'</tr>').join('')+'</tbody></table></div><p class="note">¹ Mean absolute weight change for continuously retained initial edges. The final test measures root mean square bending after a common disturbance. ² Error sums absolute angular deviations from rest in radians over the test, averaged across axes. Lower is better for stabilization.</p><h3>'+fmt(metrics.different,1)+' differing connections on average</h3><p>We counted directed edges present in only one of the two graphs, comparing live to replay within each run. '+(o.growth&&o.plastic?'An average of '+fmt(metrics.diffReach,1)+' candidate paths reached a target in only one condition. ':'')+' '+(o.plastic?'This tests edge identity even when the total counts are similar.':'With structural changes disabled, only connection strengths can change.')+' Drag '+o.drag.toFixed(1)+'× · External motion '+o.rock.toFixed(1)+'×.</p><button id="adjust" class="action">Adjust experiment</button><h3>Benchmark across 32 seeds</h3><p>With branch growth and turnover on, live and replay differed on 15.39 reached paths and 35.53 final connections on average. The difference in total count was only +0.81 (95% interval −0.40 to +2.02). The error difference was +0.035 (−0.032 to +0.102). Different wiring did not establish better stabilization.</p><p>These fixed benchmark values cover 576 simulated runs at default drag and motion. With all targets already in reach, the mean wiring difference was 52.55. With just weights changing it was zero. The table above recomputes for the current settings. Export CSV saves the six current runs.</p>';
 $('adjust').onclick=()=>{o.t=560;o.cs=23;go('human')}
}
function download(){
 const rows=[];
 for(const [mode,list] of Object.entries(pair))for(const tr of list)rows.push({seed:o.seed,twin:tr.twin,mode,plastic:o.plastic,growth:o.plastic&&o.growth,drag:o.drag,external_motion:o.rock,...tr.metrics});
 const data=[Object.keys(rows[0]).join(','),...rows.map(row=>Object.values(row).join(','))].join('\n');
 const link=document.createElement('a');link.href=URL.createObjectURL(new Blob([data],{type:'text/csv;charset=utf-8'}));link.download='CHARITH-seed-'+o.seed+'.csv';document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(link.href),1500)
}
$('export').onclick=download;$('export').setAttribute('aria-label','Export CSV');
$('methods').onclick=$('help').onclick=()=>{play=motion=folding=false;update();$('guide').showModal();$('guide').scrollTop=0};
$('close').onclick=()=>$('guide').close();document.querySelectorAll('.sources a').forEach(a=>{a.target='_blank';a.rel='noopener'});
for(const id of ['human','cells','results'])$(id).onclick=()=>go(id);
for(const id of ['bending','resist','drag','rock']){
 const input=$(id);
 const label=()=>{range(id,+input.value);$(id+'Val').textContent=(+input.value).toFixed(id==='drag'||id==='rock'?1:2)+'×'};
 label();input.oninput=()=>{label();if(id==='bending'||id==='resist'){o.ticks=110;folding=false;update()}};
 if(id==='drag'||id==='rock')input.onchange=()=>{o[id]=+input.value;refresh()}
}
for(const b of $('modes').children)b.onclick=()=>{o.mode=b.dataset.mode;update()};
$('plastic').onchange=()=>{o.plastic=$('plastic').checked;$('growRow').hidden=!o.plastic;refresh()};
$('growth').onchange=()=>{o.growth=$('growth').checked;refresh()};
$('seed').onchange=()=>{o.seed=clamp(Math.round(+$('seed').value)||1,1,99999);$('seed').value=o.seed;refresh()};
$('reroll').onclick=()=>{$('seed').value=1+Math.floor(Math.random()*99999);$('seed').onchange()};
$('time').oninput=()=>seek(+$('time').value);
$('first').onclick=()=>seek(+$('time').min);
for(const [id,inc] of [['back',-1],['next',1]])$(id).onclick=()=>seek(+$('time').value+inc);
$('play').onclick=()=>{
 if(!play&&$('time').value===$('time').max)seek(+$('time').min);
 play=!play;motion=folding=false;last=performance.now();update()
};
$('motion').onclick=()=>{motion=!motion;play=false;last=performance.now();update()};
$('refold').onclick=()=>{folding=true;play=false;o.ticks=0;last=performance.now();update()};
function animate(now){
 const dt=now-last;
 if(play&&dt>(o.tab==='human'?1050:45)){
  const v=+$('time').value+1;last=now;
  if(v>=+$('time').max)play=false;seek(v,true)
 }else if(motion&&dt>95){
  last=now;o.t=240+40*(o.cs-15)+(o.t-239)%40;update()
 }else if(folding&&dt>23){
  last=now;o.ticks+=2;if(o.ticks>=110)folding=false;update()
 }
 requestAnimationFrame(animate)
}
const scene=$('scene');let start=null;
scene.onpointerdown=e=>{scene.setPointerCapture(e.pointerId);start=[e.clientX,e.clientY,o.yaw,o.pitch]};
scene.onpointermove=e=>{if(start){o.yaw=start[2]+(e.clientX-start[0])*.011;o.pitch=clamp(start[3]-(e.clientY-start[1])*.009,-1.3,1.3);if(!frame)frame=requestAnimationFrame(()=>{frame=0;if(o.tab!=='results')Drawing.draw(o)})}};
scene.onpointerup=e=>{
 if(start&&Math.hypot(e.clientX-start[0],e.clientY-start[1])<5&&o.tab==='cells'){
  const rect=scene.getBoundingClientRect();o.sel=Drawing.pick(e.clientX-rect.left,e.clientY-rect.top)||null;play=false;update()
 }start=null
};
scene.onpointercancel=()=>start=null;
scene.onkeydown=e=>{if(e.key.startsWith('Arrow')){e.preventDefault();o.yaw+=(e.key==='ArrowLeft'?-.1:e.key==='ArrowRight'?.1:0);o.pitch=clamp(o.pitch+(e.key==='ArrowUp'?.1:e.key==='ArrowDown'?-.1:0),-1.3,1.3);update()}};
$('home').onclick=()=>{o.yaw=-.09;o.pitch=-.06;o.zoom=1;update()};
$('labels').onclick=()=>{o.labels=!o.labels;$('labels').classList.toggle('on',o.labels);$('labels').setAttribute('aria-pressed',o.labels);update()};
for(const [id,k] of [['minus',-.15],['plus',.15]])$(id).onclick=()=>{o.zoom=clamp(o.zoom+k,.55,2.2);update()};
window.addEventListener('resize',()=>{if(pair)update()});
configure();refresh();requestAnimationFrame(animate)
