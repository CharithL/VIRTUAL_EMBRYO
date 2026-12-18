// Exercise the generated viewer as plain JavaScript with minimal drawing stubs.
// This checks data and interaction logic. A real browser is needed to judge pixels.
'use strict';
const fs = require('node:fs'), assert = require('node:assert/strict'),vm = require('node:vm');
const path = require('node:path');
const html = fs.readFileSync(process.argv[2]||path.join(__dirname,'results','organoid-v02.html'),'utf8');
const script = html.split('<script>')[1].split('</script>')[0];
const data = JSON.parse(script.split('const D=')[1].split(';\nconst $=')[0]);
const noop = ()=>{};
const drawing={setTransform:noop,clearRect:noop,beginPath:noop,moveTo:noop,lineTo:noop,
    arc:(x,y,r)=>assert.ok(Number.isFinite(x+y+r)&&r>=0),stroke:noop,fill:noop,
    fillRect:noop,fillText:noop, createRadialGradient:()=>({addColorStop:noop})};
for(const width of [390,1280]){
    const el={};
    for(const m of html.matchAll(/ id="([^"]+)"/g)){
        el[m[1]]={clientWidth:width-40,clientHeight:395,getContext:()=>drawing,setPointerCapture:noop};
    }
    el.mode.value='joint';
    let tick;
    const ctx=vm.createContext({document:{getElementById:id=>el[id]},performance:{now:()=>0},
        matchMedia:()=>({matches:true}),window:{devicePixelRatio:2},requestAnimationFrame:f=>tick=f});
    vm.runInContext(script,ctx,{timeout:5000});
    assert.equal(el.day.textContent,84);
    const days=data.frames.joint.map(x=>x.day);
    assert.equal(+el.seek.max,20);
    for(const [mode,frames] of Object.entries(data.frames)){
        el.mode.value=mode;el.mode.onchange();
        days.forEach((day,i)=>{
            el.seek.value=String(i);el.seek.oninput();
            assert.equal(el.day.textContent,day);
            const h=data.histories[mode][day];
            assert.equal(+el.count.textContent.replaceAll(',',''),h.S+h.A+h.N);
            const f=frames.find(o=>o.day===day);
            assert.equal(el.cells.textContent,f?.n||0);
            assert.equal(+el.links.textContent.replaceAll(',',''),f?.edges.length||0);
            if(f){
                assert.equal(f.pos.length,f.n);
                assert.equal(f.events.length,50);
                assert.ok(f.edges.every(([u,v])=>u>=0&&v>=0&&u<f.n&&v<f.n&&u!==v));
                assert.ok(f.events.flat().every(j=>j>=0&&j<f.n));
            }
        });
    }
    el.play.onclick();
    for(let t=100;t<=1500;t+=100)tick(t);
    assert.equal(el.day.textContent,3);
    el.play.onclick();assert.equal(el.play.textContent,'Play');
    el.orb.onpointerdown({clientX:2,clientY:3,pointerId:1});
    el.orb.onpointermove({clientX:47,clientY:15});
    assert.ok(vm.runInContext('angle!==.4',ctx));
    el.orb.onlostpointercapture();el.reset.onclick();
    assert.ok(vm.runInContext('angle===.4&&tilt===.35',ctx));
    console.log(width,'logical width, 63 frame/condition combinations, playback, rotation and reset OK');
}
