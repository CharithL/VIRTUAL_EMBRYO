// Stage anchors in days after fertilization and approximate length (mm).
// Ages are an index into overlapping windows, never a classifier.
(function(root){
const rows=[
['Zygote','1','0.1–0.15','The fertilized cell contains two pronuclei before their chromosomes join at division.'],
['Cleavage','2–3','0.1–0.2','Smaller daughter cells share the original cell volume as a compact morula develops.'],
['Free blastocyst','4–5','0.1–0.2','A cavity separates the inner cell mass from much of the outer cell layer.'],
['Attachment','5–6','0.1–0.2','The blastocyst begins to attach to the uterine lining.'],
['Embryonic disc','7–12','0.1–0.2','Implantation proceeds. Two layers form the early embryonic disc.'],
['Primitive streak','13–15','0.2','A midline streak marks the region where cells move inward during gastrulation.'],
['Body axis','15–17','0.4','The notochordal process extends toward the future head along the midline.'],
['Neural plate','17–19','1–1.5','The neural plate begins to take shape above the axial tissues.','—'],
['Neural folds','19–21','1.5–2.5','Paired blocks of tissue called somites appear beside the developing folds.','1–3'],
['First fusion','22–23','2–3.5','The folds begin to meet at specific positions along the body axis.','4–12'],
['Cranial closure','23–26','2.5–4.5','The opening at the head end closes while the spinal region continues to develop.','13–20'],
['Spinal closure','26–30','3–5','The caudal opening narrows and upper limb buds become visible.','21–29'],
['Four limb buds','28–32','4–6','Lower limb buds are visible. Completion of spinal closure varies between embryos.','~30'],
['Optic cup','31–35','5–7','The lens pit and optic cup mark development of the eyes. The body has a pronounced curve.'],
['Hand plates','35–38','7–9','The distal arms broaden into hand plates. Nasal pits become visible.'],
['Foot plates','37–42','8–11','The developing feet flatten into plates. Pigment appears in the eye.'],
['Finger rays','42–44','11–14','Rays mark developing fingers in the hand plates. The external ear begins to take shape.'],
['Toe rays','44–48','13–17','Developing toes become distinguishable and eyelid folds appear.'],
['Trunk extension','48–51','16–18','The trunk lengthens and begins to straighten relative to the early body curve.'],
['Elbow flexion','51–53','18–22','The arms lengthen and bend at the elbows.'],
['Hands turn inward','53–54','22–24','The growing hands and feet approach the body midline.'],
['Face and ears','54–56','23–28','External ears and eyelids become more distinct as the limbs lengthen.'],
['Late embryo','56–60','27–31','The head is rounded and the arms and legs have distinct joints and digits. This is the last Carnegie stage.']
];
const clamp=(v,l=0,r=1)=>Math.min(r,Math.max(l,v));
function body(t){
 // Training uses nine equal illustrative stage windows. The probe holds CS23.
 const u=clamp((t-240)/40,0,8),i=Math.floor(u),q=u-i;
 const sizes=[8,9.5,12.5,15,17,20,23,25.5,29,29];
 const mm=sizes[i]*(1-q)+sizes[i+1]*q;
 const f=(mm-8)/21;
 return {cs:15+i,mm,f,inertia:.58+.42*(mm/29)**3,k:.095-.018*f,gain:.036+.038*f,limb:.22+.78*f}
}
// A toy symmetric, inextensible sheet. The segments obey damped angular
// springs. Position is reconstructed from arc lengths, center to edge.
function fold(s,force=1,resistance=1,ticks=100){
 const n=16,base=[.12,.56,1.25,1.95,2.78,Math.PI][s-8];
 const a=Array(n).fill(0),v=a.slice(),half=[[0,0]];
 for(let t=0;t<ticks;t++){
  const target=base*force*Math.min(1,t/35);
  for(let i=0;i<n;i++){
   const frac=(i+.5)/n,lap=(i?a[i-1]:-a[0])+(i<n-1?a[i+1]:2*a[i]-a[i-1])-2*a[i];
   v[i]=.79*v[i]+.075*((target-.45*(resistance-1)*base)*frac-a[i])+.05*resistance*lap
  }
  for(let i=0;i<n;i++)a[i]=clamp(a[i]+v[i],0,Math.PI*(i+.5)/n)
 }
 let x=0,y=0;for(const angle of a){x+=Math.cos(angle)/n;y-=Math.sin(angle)/n;half.push([x,y])}
 return {half,gap:Math.max(0,x),angle:a[n-1]}
}
const api={rows,body,fold};
if(typeof module!=='undefined')module.exports=api;else root.Stages=api
})(globalThis);
