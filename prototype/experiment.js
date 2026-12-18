'use strict';
const E=require('./dist/engine'),fs=require('node:fs'),assert=require('node:assert/strict');
const {fold}=require('./dist/stages');
const trialRows=[],pairs=[],n=32,average=a=>a.reduce((s,x)=>s+x)/a.length;
const save=(filename,list)=>fs.writeFileSync('analysis/'+filename+'.csv',[Object.keys(list[0]).join(','),...list.map(row=>Object.values(row).join(','))].join('\n')+'\n');
for(let i=8;i<=13;i++){
 assert(fold(i,1.1).gap<=fold(i,.8).gap);
 if(i>8)assert(fold(i).gap<=fold(i-1).gap);
}
for(let seed=1;seed<=n;seed++){
 const m=E.culture(seed);
 assert.equal(m.series[0].length,1);assert.equal(m.cells.length,128);
 for(const group of m.series){
  assert(Math.abs(group.reduce((s,c)=>s+c.r**3,0)-1)<1e-9);
  for(const c of group)assert(Number.isFinite(c.x+c.y+c.z+c.cue));
 }
 assert(m.contacts.every(e=>e.arrive<240));
 for(const arm of ["growing","turnover","weights"]){
  const growth=arm==="growing",plastic=arm!=="weights";
  const paired=E.pair(m,1,plastic,seed===1,.5,.34,growth);
  for(let i=0;i<2;i++){
   assert.deepEqual(paired.live[i].tape,paired.replay[1-i].tape);
   assert(paired.off[i].tape.every(x=>x===0));
   for(const mode of ['live','replay','off']){
    const tr=paired[mode][i],mt=tr.metrics;
    assert(Object.values(mt).every(Number.isFinite));assert(tr.w.every(Number.isFinite));
    assert.equal(mt.initial+mt.made-mt.lost,mt.count);
    assert(tr.alive.every((on,k)=>!on||tr.tips[k]===1));
    assert.equal(tr.alive.reduce((a,b)=>a+b),mt.count);
    if(!plastic)assert.equal(mt.made+mt.lost,0);
    if(seed===1&&i===0){
     assert.equal(tr.frames.length,481);
     for(const f of tr.frames)if(f.t>=600){
      if(growth)assert.deepEqual(f.tips,Float32Array.from(tr.tips));assert.deepEqual(f.alive,tr.alive);assert.deepEqual(f.w,Float32Array.from(tr.w));
     }
     assert(tr.events.every(e=>e[0]<600));
     if(mode==='live')assert.deepEqual(tr.w,E.trial(m,{plastic,growth,record:false}).w)
    }
    trialRows.push({seed,twin:i,arm,mode,...mt});
   }
  }
  const {live,replay,off,different,diffReach}=E.compare(paired);
  if(!plastic)assert.equal(different,0);
  pairs.push({seed,arm,different,diffReach,liveError:live.error,replayError:replay.error,offError:off.error,liveMinusReplayError:live.error-replay.error,liveMinusOffError:live.error-off.error,liveCount:live.count,replayCount:replay.count,offCount:off.count,
    liveMinusReplayCount:live.count-replay.count,liveMinusOffCount:live.count-off.count,
    liveMinusReplayRetention:live.retention-replay.retention,
    liveMinusReplayBend:live.testBend-replay.testBend,liveMinusOffBend:live.testBend-off.testBend})
 }
}
const summary=[];
for(const arm of ["growing","turnover","weights"]){
 const data=pairs.filter(p=>p.arm===arm);
 for(const outcome of Object.keys(data[0]).slice(2)){
  const values=data.map(x=>x[outcome]),mean=average(values),half=2.0395*Math.sqrt(average(values.map(x=>(x-mean)**2))/(n-1));
  summary.push({arm,outcome,mean,lower95:mean-half,upper95:mean+half})
 }
}
save('runs',trialRows);save('paired',pairs);save('summary',summary);
console.table(summary);console.log('Passed. 32 seeds, 576 runs. Intervals use independent seed means.');
