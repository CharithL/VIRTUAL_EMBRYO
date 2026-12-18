// CHARITH v0.1.0 — deterministic, dimensionless developmental model.
// Shared by the interactive viewer and the Node experiment runner.
(function(global){
'use strict';
const body=typeof module!=='undefined'?require('./stages').body:global.Stages.body;
const TRAIN=240,TEST=600,END=720,N=128;
const labels=['Progenitor','Sensory','Interneuron','Motor','Muscle'];
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
function rng(s){return ()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^(s>>>15),1|s);t=(t+Math.imul(t^(t>>>7),61|t))^t;return ((t^(t>>>14))>>>0)/4294967296}}
function normal(r){return r()+r()+r()-1.5}
function dist(a,b){return Math.hypot(a.x-b.x,a.y-b.y,a.z-b.z)}
function phase(t){return t<115?'Cell division':t<160?'Differentiation':t<TRAIN?'Axon growth':t<TEST?'Sensory feedback':'Frozen test'}
function culture(seed){
 const r=rng(seed),lineage={},series=[];
 function cell(id,x,y,z,born,cue){
  const gen=Math.floor(Math.log2(id));
  const a={id,parent:id>>1,x,y,z,born,gen,cue,r:Math.pow(.5,gen/3),split:gen<7?born+12+Math.floor(5*r()):null,type:0};
  lineage[id]=a;return a
 }
 let cells=[cell(1,0,0,0,0,.5)];
 for(let t=0;t<=160;t++){
  const next=[];
  for(const a of cells){
   if(a.split!==t){next.push(a);continue}
   const u=2*r()-1,theta=6.2831853*r(),q=Math.sqrt(1-u*u);
   for(let k=0;k<2;k++){
    const d=(2*k-1)*.46*a.r;
    next.push(cell(2*a.id+k,a.x+d*q*Math.cos(theta),a.y+d*q*Math.sin(theta),a.z+d*u,t,clamp(a.cue+.09*normal(r))))
   }
  }
  cells=next;
  for(let pass=0;pass<3;pass++){
   for(const a of cells){a.dx=-.009*a.x;a.dy=-.009*a.y;a.dz=-.009*a.z;a.neighbors=0;a.input=0}
   for(let i=0;i<cells.length;i++){
    let a=cells[i];for(let j=i+1;j<cells.length;j++){
     let b=cells[j],x=a.x-b.x,y=a.y-b.y,z=a.z-b.z,d2=x*x+y*y+z*z,R=a.r+b.r;
     if(d2>2.07*R*R)continue;
     const d=Math.sqrt(d2)||1e-6,f=(R-d)*(d<R?.21:.014)/d;
     a.dx+=f*x;a.dy+=f*y;a.dz+=f*z;b.dx-=f*x;b.dy-=f*y;b.dz-=f*z;
     a.neighbors++;b.neighbors++;a.input+=b.cue;b.input+=a.cue
    }
   }
   for(const a of cells){
    a.x+=a.dx;a.y+=a.dy;a.z+=a.dz;
    const local=a.neighbors?a.input/a.neighbors:a.cue;
    const field=clamp(.5+.5*a.y);
    a.cue+=.06*(.45*local+.55*field-a.cue)
   }
  }
  if(t===115)for(const a of cells)a.commit=116+Math.floor(42*r());
  for(const a of cells)if(a.commit===t){
   // Position, a diffusing abstract cue and crowding define fate. No human lineage map.
   const score=a.cue+.008*(a.neighbors-10)+.049*normal(r);
   a.type=score<.342?1:score<.51?2:score<.646?3:4;
   a.inhib=a.type===2 && r()<.32;
  }
  series.push(cells.map(({id,x,y,z,r,type,cue,neighbors,inhib,gen,born,parent})=>({id,x,y,z,r,type,cue,neighbors,inhib,gen,born,parent})));
 }
 cells=series[160];
 for(const [i,a] of cells.entries()){a.i=i;a.side=a.z>=0?1:-1;a.seg=clamp(Math.floor(1.5+1.65*a.x),0,2)}
 const contacts=[];
 for(const a of cells){
  if(a.type===4)continue;
  const candidates=[];
  for(const b of cells){
   if(a===b||b.type===1)continue;
   if(a.type===3?b.type!==4:b.type===4)continue;
   const d=dist(a,b),cost=d*(.81+.4*r())+(a.type===2&&a.inhib&&a.side===b.side?.16:0);
   if(d<1.32)candidates.push({b,d,cost})
  }
  candidates.sort((u,v)=>u.cost-v.cost);
  let k=0;
  for(const {b,d} of candidates.slice(0,7)){
   const start=160+Math.floor(r()*13);
   contacts.push({i:a.i,j:b.i,d,start,arrive:start+Math.ceil(d*45),initial:k++<3,
    sign:a.inhib?-1:1,w:.25+.36*r(),id:a.id+'-'+b.id});
  }
 }
 return {seed,lineage,series,cells,contacts,initial:contacts.filter(e=>e.initial).length}
}
function trial(model,{mode='live',plastic=true,drag=1,twin=0,record=true,donor=null,rock=.5,space=.34,growth=false}={}){
 const {seed,cells,contacts}=model,L=contacts.length;
 if(mode==='replay'&&!donor)throw Error('Replay requires a paired sensory record');
 let noise=rng(seed^(twin?0x79df7021:0xa7cdb723)),rewire=rng(seed^0x5cb7341a);
 const A=()=>new Float64Array(N),w=Float64Array.from(contacts,e=>e.w),alive=Uint8Array.from(contacts,e=>+e.initial);
 // Initial branches are mature. Extra tips follow finite candidate paths.
 const tips=Float64Array.from(contacts,e=>e.initial||!growth||!plastic?1:0);
 const corr=new Float64Array(L),born=new Int16Array(L),deaths=new Int16Array(L),everLost=new Uint8Array(L);
 for(let k=0;k<L;k++)born[k]=contacts[k].initial?contacts[k].arrive:-1;
 let a=A(),b=A(),drive=A(),mean=A(),inCount=A(),inSum=A(),out=A();
 const ang=new Float64Array(3),vel=new Float64Array(3),motor=new Float64Array(6),push=new Float64Array(6);
 const tape=new Float64Array((TEST-TRAIN)*3),events=[],frames=[];
 let error=0,contactsHit=0,made=0,lost=0,energy=0,trainEnergy=0,initialSurvive=0,count=model.initial,weightDelta=0;
 for(let t=TRAIN;t<=END;t++){
  const test=t>=TEST,step=t-TRAIN;
  if(t===TEST){
   // Carry topology and weights, clear fast neural and mechanical state.
   a.fill(0);b.fill(0);ang.fill(0);vel.fill(0);motor.fill(0);push.fill(0);
   noise=rng(seed^0xf45e90bb);
  }
  const stimulus=[],load=[],morph=body(t);
  // A shared dimensionless angular boundary stands in for available space.
  const lim=space+.1*(1-morph.f);
  for(let h=0;h<3;h++){
   const m=step*3+h;
   const contact=Math.sign(ang[h])*Math.max(0,Math.abs(ang[h])-lim);
   load[h]=contact;
   const own=Math.tanh((.55+.45*morph.f)*(1.8*ang[h]+1.2*vel[h]+3*contact));
   const input=test||mode==='live'?own:mode==='off'?0:donor[m];
   if(!test)tape[m]=input;
   stimulus[h]=input;
  }
  inCount.fill(0);inSum.fill(0);out.fill(0);
  for(let k=0;k<L;k++)if(alive[k]){
   const e=contacts[k];inSum[e.j]+=e.sign*w[k]*a[e.i];inCount[e.j]++;out[e.i]++
  }
  let total=0,n=0;
  for(let h=0;h<6;h++)push[h]=.79*push[h]+.33*normal(noise);
  for(let i=0;i<N;i++){
   const c=cells[i],h=c.seg*2+(c.side===1?1:0);
   const inp=inSum[i]/Math.sqrt(Math.max(1,inCount[i]));
   const random=normal(noise);
   let target;
   if(c.type===1)target=clamp(.14+1.1*c.side*stimulus[c.seg]+.035*random);
   else if(c.type===4)target=Math.tanh(1.6*Math.max(0,inp));
   else{
    drive[i]=.68*drive[i]+.26*random;
    if(test)drive[i]=0;
    const intrinsic=test?0:drive[i]+(c.type===3?push[h]:0);
    target=clamp(Math.tanh(1.38*inp+intrinsic+.035));
   }
   b[i]=a[i]+(c.type===4?.21:.46)*(target-a[i]);
   mean[i]+=.037*(b[i]-mean[i]);
   if(c.type!==4){total+=b[i];n++}
  }
  const sum=new Float64Array(6),num=new Float64Array(6);
  for(let i=0;i<N;i++){const c=cells[i];if(c.type!==4)continue;
   const h=2*c.seg+(c.side===1?1:0);sum[h]+=b[i];num[h]++}
  for(let h=0;h<6;h++)motor[h]=sum[h]/Math.max(1,num[h]);
  let bend=0;
  for(let h=0;h<3;h++){
   const dt=t-TEST;
   const flow=test?(dt<12?.034:dt>=55&&dt<68?-.042:0)*(1-.15*h):.002*normal(noise)+rock*.013*Math.sin(.086*step+.22*h);
   const coupling=(h>0?ang[h-1]-ang[h]:0)+(h<2?ang[h+1]-ang[h]:0);
   let torque=morph.gain*(h===1?1:morph.limb)*(motor[h*2]-motor[h*2+1]);
   vel[h]+=(torque+flow-morph.k*ang[h]+.024*coupling-.32*load[h])/morph.inertia-.24*drag*vel[h]
  }
  for(let h=0;h<3;h++){ang[h]+=vel[h];bend+=ang[h]*ang[h]/3}
  if(test){
   energy+=bend;
   for(const theta of ang)error+=Math.abs(theta)/3
  }else{
   trainEnergy+=bend;
   if(load.some(v=>Math.abs(v)>0))contactsHit++
  }
  if(!test){
   const gate=plastic&&(step+1)%15===0;
   for(let k=0;k<L;k++){
    const e=contacts[k],i=e.i,j=e.j;
    const signal=(a[i]-mean[i])*(b[j]-mean[j])*e.sign;
    corr[k]=.9*corr[k]+.1*signal;
    if(alive[k])w[k]=clamp(w[k]+.04*signal+.001*(.43-w[k]),.055,.94);
    // The rule is hypothetical. A growing tip only senses its source activity.
    // A target becomes eligible for correlation-based selection after arrival.
    if(tips[k]<1){
     tips[k]=Math.min(1,tips[k]+(.00075+.008*mean[i])/e.d);
     corr[k]=0
    }
    if(!gate)continue;
    const p=rewire(),score=Math.tanh(40*corr[k]);
    if(alive[k]&&out[i]>1&&t-born[k]>=30&&p<.065-.059*score){
     alive[k]=0;deaths[k]=t;everLost[k]=1;lost++;count--;out[i]--;
     if(record)events.push([t,e.id,'removed',w[k]]);
    }else if(!alive[k]&&tips[k]===1&&out[i]<5&&t-deaths[k]>=30&&p<(.06+.058*score)*(1.35-.55*e.d)){
     alive[k]=1;born[k]=t;w[k]=.31;made++;count++;out[i]++;
     if(record)events.push([t,e.id,'formed',w[k]]);
    }
   }
  }
  [a,b]=[b,a];
  if(record)frames.push({t,tips:growth&&plastic?Float32Array.from(tips):null,load,morph,count,made,lost,rate:total/n,stimulus,ang:Array.from(ang),motor:Array.from(motor),
    bend:Math.sqrt(bend),a:Float32Array.from(a),w:Float32Array.from(w),alive:alive.slice(),born:born.slice()});
 }
 for(let k=0;k<L;k++)if(contacts[k].initial&&!everLost[k]){initialSurvive++;weightDelta+=Math.abs(w[k]-contacts[k].w)}
 return {mode,plastic,growth,drag,twin,tips,tape,frames,events,alive,w,
  metrics:{reached:tips.filter(x=>x===1).length,extension:tips.reduce((sum,v,k)=>sum+(contacts[k].initial?0:v*contacts[k].d),0),contactsHit,error,initial:model.initial,count,made,lost,initialSurvive,retention:initialSurvive/model.initial,
   weightDelta:weightDelta/Math.max(1,initialSurvive),trainingBend:Math.sqrt(trainEnergy/(TEST-TRAIN)),testBend:Math.sqrt(energy/(END-TEST+1))}}
}
function pair(model,drag,plastic,record=false,rock=.5,space=.34,growth=false){
 const live=[0,1].map(twin=>trial(model,{drag,plastic,rock,space,growth,twin,record:record&&twin===0}));
 const replay=[0,1].map(twin=>trial(model,{drag,plastic,rock,space,growth,twin,mode:'replay',donor:live[1-twin].tape,record:record&&twin===0}));
 const off=[0,1].map(twin=>trial(model,{drag,plastic,rock,space,growth,twin,mode:'off',record:record&&twin===0}));
 return {live,replay,off}
}
function compare(pair){
 const a=pair.live,b=pair.replay;let delta=0,diffReach=0;
 for(let i=0;i<2;i++)for(let k=0;k<a[i].alive.length;k++){delta+=.5*(a[i].alive[k]!==b[i].alive[k]);diffReach+=.5*((a[i].tips[k]===1)!==(b[i].tips[k]===1))}
 const mean={};
 for(const name in pair){const [one,two]=pair[name];mean[name]={};for(let k in one.metrics)mean[name][k]=(one.metrics[k]+two.metrics[k])/2}
 return {different:delta,diffReach,...mean}
}
const API={TRAIN,TEST,END,N,phase,labels,culture,trial,pair,compare,clamp,rng};
if(typeof module!=='undefined')module.exports=API;else global.Charith=API
})(globalThis);
