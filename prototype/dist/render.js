'use strict';
const Drawing=(()=>{
 const tau=2*Math.PI,clamp=Charith.clamp,colors=['#8fc5e2','#66e3d0','#a999ff','#ffb571','#fa809c'];
 const canvas=document.querySelector('#scene'),g=canvas.getContext('2d'),buf=document.createElement('canvas'),ctx=buf.getContext('2d');
 let w,h,z,ox,oy,ca,sa,cb,sb,hits=[],markers=[],rand=Charith.rng(5397);
 const specks=Array.from({length:580},()=>[rand(),rand(),rand()]);
 function point(x,y,d=0){
  const a=x*ca+d*sa,b=d*ca-x*sa;
  return [a,y*cb-b*sb,b*cb+y*sb]
 }
 function circle(x,y,r,color,stroke=null,lw=1){
  g.beginPath();g.arc(x,y,r,0,tau);if(color){g.fillStyle=color;g.fill()}
  if(stroke){g.lineWidth=lw/z;g.strokeStyle=stroke;g.stroke()}
 }
 function line(pts,color,width=1){
  g.beginPath();for(let p of pts)g.lineTo(p[0],p[1]);g.strokeStyle=color;g.lineWidth=width/z;g.stroke()
 }
 function gradient(x,y,r,stops,dx=0,dy=0){
  const a=g.createRadialGradient(x+dx,y+dy,0,x,y,r);stops.forEach(([u,c])=>a.addColorStop(u,c));return a
 }
 function marker(p,name,side=1,shift=0){markers.push([p,name,side,shift])}
 function annotate(){
  g.save();g.setTransform(canvas.width/w,0,0,canvas.height/h,0,0);
  const dense=w<540;
  g.font=(dense?'12px':'14px')+' Segoe UI, Arial, sans-serif';g.textBaseline='middle';
  const rows=[[],[]];
  for(const [[a,b],txt,dir,dy] of markers){
   const x=ox+a*z,y=oy+b*z;if(y<28||y>h-35||x<10||x>w-10)continue;
   const side=a>40?1:a< -40?-1:dir,place=rows[side>0?0:1];
   const len=g.measureText(txt).width;
   const tx=side>0?Math.min(w-len-15,ox+194*z):Math.max(len+15,ox-194*z);
   let ty=clamp(y+dy*z,65,h-62);
   if(place.some(v=>Math.abs(v-ty)<26))ty+=32;
   if(ty>h-49||Math.abs(tx-x)<14)continue;
   place.push(ty);g.beginPath();g.moveTo(x,y);g.lineTo(x+(tx-x)*.45,ty);g.lineTo(tx-side*7,ty);
   g.lineWidth=1;g.strokeStyle='#c4e5e6a3';g.stroke();g.beginPath();g.arc(x,y,3,0,tau);g.fillStyle='#d9fff4';g.fill();
   g.textAlign=side>0?'left':'right';g.fillStyle='#dce8eb';g.strokeStyle='#0c1a22cc';g.lineWidth=4;g.strokeText(txt,tx,ty);g.fillText(txt,tx,ty);
  }
  g.restore()
 }
 function backdrop(r){
  g.clearRect(0,0,w,h);
  for(let x=ox%32;x<w;x+=32)for(let y=oy%32;y<h;y+=32){g.fillStyle='#8ecddd1b';g.fillRect(x,y,1.15,1.15)}
  g.save();g.translate(ox,oy);g.scale(z,z);
  for(const [u,v,s] of specks){
   const x=(u-.5)*830,y=(v-.5)*500;
   if(Math.hypot(x,y)>r)continue;
   g.globalAlpha=.1+s*.53;circle(x,y,s*.85,'#9eeced')
  }g.globalAlpha=1;
  circle(0,0,r,gradient(0,0,r,[[0,'#39637525'],[.6,'#4280951e'],[.9,'#447f8d26'],[.969,'#5aafbc4a'],[.986,'#82d9d754'],[1,'#4aa8bd32']]),'#87d6de88',1);
  circle(0,0,r-4,null,'#88dada3f');circle(0,0,r+6,null,'#78cecd24');
  for(let i=0;i<144;i++){
   const a=tau*i/144,R=r+11;
   line([[R*Math.cos(a),R*Math.sin(a)],[(R+(i%6?2:6))*Math.cos(a),(R+(i%6?2:6))*Math.sin(a)]],i%6?'#8cd4d435':'#8cd4d469')
  }
  for(let j=0;j<3;j++){
   g.beginPath();g.arc(0,0,r-1.5,j*2.72+3.48,j*2.72+4.25);g.strokeStyle='#bcffff67';g.lineWidth=1.7;g.stroke()
  }
 }
 function cell(p,r,c,lit=0,sel=false){
  const [x,y]=p;
  const fill=gradient(x,y,r,[[0,c+'be'],[.47,c+'62'],[.84,c+'48'],[.965,c+'aa'],[1,c+'4a']],-.35*r,-.38*r);
  circle(x,y,r,'#1024319c');circle(x,y,r,fill,sel?'white':c+'bf',sel?2.4:.7);
  if(lit>.1){g.globalAlpha=.65*lit;circle(x,y,1.5*r,gradient(x,y,r*1.5,[[0,c],[1,c+'00']]));g.globalAlpha=1}
  circle(x+.06*r,y+.06*r,r*(.3+.12*lit),gradient(x,y,r*.55,[[0,lit>.6?'#fff':c],[1,'#18354c']]),c+'d0',.7);
  circle(x-.36*r,y-.57*r,.11*r,'#edffff87');
  for(let i=0;i<7;i++)circle(x+.65*r*Math.cos(i*2.1),y+.65*r*Math.sin(i*2.1),r*(i%3+1)*.016,c+'89')
 }
 // Draw a smooth 3D union of the body volumes in orthographic projection.
 // The depth map is sampled again for normals, rim lighting and pigmentation.
 let depth,pig,img;
 function human(s,f){
  const size=Math.ceil(clamp(385*z*1.25,390,790)),sc=size/385,mid=size/2;
  if(buf.width!==size||!depth){buf.width=buf.height=size;depth=new Float32Array(size*size);pig=new Uint8Array(size*size);img=ctx.createImageData(size,size)}
  depth.fill(-3000);pig.fill(0);img.data.fill(0);
  function ball(p,r,k=.52,tone=0){
   const [a,b,c]=point(...p),x=a*sc+mid,y=b*sc+mid,R=r*sc,Z=c*sc,blend=R*k;
   const l=Math.max(1,Math.floor(x-R)),u=Math.min(size-2,x+R);
   for(let j=Math.max(1,Math.floor(y-R));j<=Math.min(size-2,y+R);j++){
    let v=R*R-(j-y)**2;
    for(let i=l;i<=u;i++){
     let d=v-(i-x)**2;if(d<0)continue;
     const id=j*size+i,h=Z+Math.sqrt(d),prev=depth[id];
     const delta=Math.max(0,blend-Math.abs(prev-h));
     if(h>prev)pig[id]=tone;
     depth[id]=Math.max(prev,h)+.25*delta*delta/(blend+.0001)
    }
   }
  }
  function limb(a,b,r,r2,k=.46,tone=0){
   const n=Math.max(3,Math.ceil(Math.hypot(...a.map((x,i)=>x-b[i]))/(.26*r2)));
   for(let i=0;i<=n;i++){const q=i/n;ball(a.map((x,j)=>x+q*(b[j]-x)),r+(r2-r)*q,k,tone)}
  }
  const u=clamp((s-14+(f&&s<23?(f.t%40)/40:0))/9),A=f?f.ang:[0,0,0],b=clamp(A[1],-.48,.48);
  const hx=-30+13*u+42*A[0],hy=-84+18*(1-u)+b*14;
  // Dorsal arc, spine and ventral trunk
  const spine=[];
  for(let i=0;i<=30;i++){
   const q=i/30,phi=-1.28+q*(3.24-.45*u)+q*b;
   const x=-9+(78-10*u)*Math.cos(phi)+b*40*q,y=8+(81+20*u)*Math.sin(phi),r=26+10*u+6*Math.sin(3.7*q)-8*q;
   const p=[x,y,0];ball(p,r,.58);spine.push([x+(r-2)*Math.cos(phi),y+(r-2)*Math.sin(phi),0])
  }
  ball([28,20,0],36+7*u,.7);ball([11,-3,0],23,.6);
  // Vault, face, jaw and eye cups.
  const hr=60-5*u;
  ball([hx,hy,0],hr,.66);ball([hx+34,hy+5,0],hr*.81,.7);
  ball([hx-22,hy+19,0],38,.46);ball([hx-18,hy+37,0],25,.44);
  ball([hx-50,hy+24,0],10,.37);
  for(const side of [-1,1]){
   const e=[hx-35,hy+15,side*(40-3*u)];
   ball(e,11,.2,1);ball([e[0]-1,e[1]+1,e[2]+side*5],7.3,.1,2);
   if(s>=17){ball([hx+10,hy+30,side*43],10,.23,1);ball([hx+8,hy+31,side*48],5,.2,3)}
   for(let j=0;j<3;j++)ball([hx-14+j*3,hy+39+4*j,side*17],12,.41);
  }
  let hand,foot;
  for(const side of [-1,1]){
   const arm=21*A[2]*side;
   const p=[40,-17,side*28],el=[34-18*u+arm*.45,-2+39*u,side*(31+14*u)],end=[12-49*u+arm,2+16*u+arm*.9,side*(30+19*u)];
   limb(p,el,10+4*u,10+2*u);limb(el,end,10+u,7+u);ball(end,9+3*u,.4);
   const hip=[44+b*32,69,side*22],knee=[29-48*u+b*26,82-24*u-arm*.65,side*(30+9*u)],ankle=[13-17*u+b*28,102+15*u-arm,side*27];
   limb(hip,knee,14+3*u,10+3*u);limb(knee,ankle,10+2*u,7+u);
   foot=[ankle[0]-8-15*u,ankle[1]+3,side*28];limb(ankle,foot,9,8+u);
   if(s>=17)for(let j=-2;j<=2;j++){
    const a=[end[0]-3,end[1]+j*4,side*(Math.abs(end[2])+j*.7)];
    const tip=[a[0]-5-(15-Math.abs(j)*3)*u,a[1]+j*(1+u*1.8)-6*u,side*(Math.abs(a[2])-6*u)];
    limb(a,tip,3.7,2.6,.23,1)
   }
   if(s>=19)for(let j=-2;j<=2;j++)limb([foot[0],foot[1]+j*2,foot[2]+j*2],[foot[0]-9*u,foot[1]+j*2-4*u,foot[2]+j*3],3.1,2.65,.25,1);
   hand=end;
  }
  const rgba=img.data;
  for(let y=1;y<size-1;y++)for(let x=1;x<size-1;x++){
   const i=y*size+x,d=depth[i];if(d<-1000)continue;
   const dx=(depth[i+1]-depth[i-1])*.5,dy=(depth[i+size]-depth[i-size])*.5,nz=1/Math.sqrt(1+dx*dx+dy*dy),nx=-dx*nz,ny=-dy*nz;
   const L=Math.max(0,-.44*nx-.68*ny+.57*nz),spec=Math.pow(Math.max(0,-.26*nx-.38*ny+.887*nz),24),
   rim=(1-nz)**2,noise=(((x*7919)^(y*18131)^(x*y*991))%83)/83-.5;
   const q=4*i,skin=pig[i],m=.67+.39*L+noise*.046+Math.min(.1,d/size*.3);
   let r=245*m+35*rim,gr=(100+79*L)*m+90*rim,bl=(75+70*L)*m+110*rim;
   if(skin===1){gr*=.87;bl*=.92}
   if(skin===2){r=46+20*L;gr=29+25*L;bl=38+30*L}
   if(skin===3){r*=.84;gr*=.68;bl*=.65}
   const shine=spec*(skin===2?154:43);
   rgba[q]=r+shine;rgba[q+1]=gr+shine;rgba[q+2]=bl+shine;rgba[q+3]=255
  }
  ctx.putImageData(img,0,0);g.drawImage(buf,-192.5,-192.5,385,385);
  const arc=spine.map(p=>point(...p));
  for(let i=2;i<arc.length;i++){
   const [x,y,d]=arc[i];if(d< -28)continue;
   circle(x,y,3.7,'#ffe7b15e','#ffdeb790',.6);circle(x-.5,y-.8,1.5,'#fff2bfa8')
  }
  line(arc.slice(2),'#fff1ba91',1.1);
  marker(point(hx-15,hy-27,26),'Head',-1,-17);marker(point(...hand),s<15?'Arm bud':'Hand',-1,15);
  marker(point(...foot),s<16?'Leg bud':'Foot',-1,15);marker(arc[11],'Spinal axis',1,-19);
  marker(point(38,63,30),'Trunk',1,15)
 }
 function early(s){
  if(s<3){
   const coords=s===1?[[0,0,0]]:Array.from({length:8},(_,i)=>point((i&1?1:-1)*46,(i&2?1:-1)*46,(i&4?1:-1)*46));
   for(const p of coords.sort((a,b)=>a[2]-b[2]))cell(p,s===1?115:56,'#ffac93');
   if(s===1){cell([-19,0],23,colors[0]);cell([25,-6],22,colors[1]);marker([23,-6],'Pronuclei')}
   else marker(coords[7],'Blastomere')
  }else if(s<5){
   for(let i=0;i<38;i++){let a=i*tau/38+Math.atan2(sa,ca);cell([105*Math.cos(a),105*Math.sin(a)],13,'#ffb58d')}
   for(let i=0;i<16;i++){const a=i*2.4,r=8*Math.sqrt(i);cell([-58+r*Math.cos(a),-33+r*Math.sin(a)],13,colors[1])}
   marker([-58,-33],'Inner mass',-1);marker([42,9],'Cavity');
   if(s===4){line([[-79,126],[0,117],[80,126]],'#fd8d96',11);marker([0,119],'Lining')}
  }else{
   const list=[];
   for(let j=0;j<(s===5?2:3);j++)for(let a=-8;a<=8;a++)for(let b=-5;b<=5;b++)if(Math.hypot(a/8,b/5)<=1)list.push([point(a*15,(j-1)*21+b*7,b*11),j,a,b]);
   for(const [p,j,a,b] of list.sort((a,b)=>a[0][2]-b[0][2]))cell(p,10,s>=6&&j===0&&a>=0&&b===0?'#fff3bb':[colors[1],s===5?colors[3]:colors[4],colors[3]][j]);
   marker(point(-67,-23,0),'Epiblast',-1,-36);marker(point(48,-20,0),s===5?'Disc':'Midline',1,-37)
  }
 }
 function fold(s,folded){
  const half=folded.half,list=[];
  for(const side of [-1,1])for(let i=0;i<16;i++)for(let layer=0;layer<5;layer++){
   const [x,y]=half[i],[x1,y1]=half[i+1];
   const p=point((x+x1)*side*76,48+(y+y1)*76+(layer-2)*4,13*(layer-2));
   list.push([p,layer])
  }
  const mid=point(0,85,0);cell(mid,18,colors[3]);marker(mid,'Notochord',1,18);
  for(const [p,k] of list.sort((a,b)=>a[0][2]-b[0][2]))cell(p,8.4,k===4?colors[1]:'#72b3c1');
  const p=point(half[16][0]*152,48+half[16][1]*152,0);
  marker(p,'Fold edge',1,-48);marker(point(-half[9][0]*152,48+half[9][1]*152,0),'Neural plate',-1,-30)
 }
 function culture(state){
  const {m,t,f,sel}=state,group=m.series[Math.min(t,160)],loc=group.map(a=>point(a.x*110,a.y*110,a.z*110));
  for(let i=0;i<m.contacts.length;i++){
   const e=m.contacts[i];
   if(f?.tips&&!f.alive[i]&&f.tips[i]>0&&f.tips[i]<1){
    const a=loc[e.i],b=loc[e.j],v=f.tips[i],tip=[a[0]+v*(b[0]-a[0]),a[1]+v*(b[1]-a[1])];
    if(!sel||group[e.i].id===sel){
     line([a,tip],sel?'#fff4b3':'#fff4b352',sel?2:1);
     circle(...tip,sel?2.9:1.4,'#fff4bd')
    }
   }
   if(e.start>t||(f?!f.alive[i]:!e.initial))continue;
   const a=loc[e.i],b=loc[e.j],p=clamp((t-e.start)/(e.arrive-e.start)),on=sel===group[e.i].id||sel===group[e.j].id;
   const alpha=on?.98:f?.41+.46*f.a[e.i]:.58;g.globalAlpha=alpha;
   line([a,[a[0]+p*(b[0]-a[0]),a[1]+p*(b[1]-a[1])]],on?'white':e.sign<0?'#f1a8c5':colors[group[e.i].type],on?2.4:.95);g.globalAlpha=1
  }
  hits=group.map((a,i)=>({p:loc[i],a,r:a.r*110*(t>159?.41:.94),i})).sort((a,b)=>a.p[2]-b.p[2]);
  for(const {p,a,r,i} of hits){
   cell(p,r,colors[a.type],f?f.a[i]:0,a.id===sel);
   if(a.id===sel)marker(p,'Cell '+a.id,1,-30)
  }
 }
 function draw(o){
  w=canvas.clientWidth;h=canvas.clientHeight;if(!w||!h)return;
  const dpr=Math.min(2,devicePixelRatio||1);
  if(canvas.width!==Math.round(w*dpr)||canvas.height!==Math.round(h*dpr)){canvas.width=Math.round(w*dpr);canvas.height=Math.round(h*dpr)}
  g.setTransform(dpr,0,0,dpr,0,0);ox=w*.5;oy=h*.5;z=Math.min(w/(w<540?440:518),h/431)*o.zoom;
  ca=Math.cos(o.yaw);sa=Math.sin(o.yaw);cb=Math.cos(o.pitch);sb=Math.sin(o.pitch);
  markers=[];hits=[];backdrop(181);
  if(o.tab==='cells')culture(o);else if(o.cs<8)early(o.cs);else if(o.cs<=13)fold(o.cs,o.fold);else human(o.cs,o.f);
  g.restore();if(o.labels)annotate()
 }
 function pick(x,y){return [...hits].reverse().find(a=>Math.hypot((x-ox)/z-a.p[0],(y-oy)/z-a.p[1])<a.r)?.a.id}
 return {draw,pick,colors}
})();
