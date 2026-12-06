
"use strict";
// Two full extraction rounds, one verified qutrit cat per check.
const assert = require("node:assert/strict");
const m = x => (x % 3 + 3) % 3;
const H = [
  [1,1,1,0,0,0,0,0,0],
  [0,0,0,1,1,1,0,0,0],
  [0,0,0,0,0,0,1,1,1],
  [0,1,2,0,1,2,0,1,2]
];
const dot=(a,b)=>m(a.reduce((s,v,i)=>s+v*b[i],0));
for(const a of H) for(const b of H) assert.equal(dot(a,b),0);
const D=9, A=10, C=16, N=24, ops=[];
const add=(type,targets,extra={})=>ops.push({type,targets,...extra});
for(let round=0;round<2;round++){
  if(round) for(let d=0;d<D;d++) add("idle",[d]);
  for(let p=0;p<2;p++) for(let s=0;s<H.length;s++){
    const num=8*round+4*p+s;
    const support=H[s].map((r,i)=>({i,r})).filter(o=>o.r);
    const w=support.length;
    // |+> on one leader, |0> on followers; Pauli frame resets on every prep.
    for(let j=0;j<w;j++) add("prep",[A+j]);
    for(let j=1;j<w;j++) add("sum",[A,A+j],{k:1});
    for(let j=1;j<w;j++){
      const f=C+j;
      add("prep",[f]);
      add("sum",[A+j,f],{k:1});
      add("sum",[A,f],{k:-1});
      add("mz",[f],{num});
    }
    for(let j=0;j<w;j++){
      const {i,r}=support[j];
      add(p?"cz":"sum",[A+j,i],{k:r,num,conditional:true,first:j===0,w});
    }
    for(let j=0;j<w;j++) add("mx",[A+j],{num});
  }
}
const syndrome=(x,z)=>H.map(h=>m(-dot(h,z))).concat(H.map(h=>dot(h,x))).join("");
const zero="00000000";
const recovery=new Map();
for(let d=0;d<D;d++) for(let j=1;j<9;j++){
  const x=Array(D).fill(0), z=x.slice();x[d]=j%3;z[d]=Math.floor(j/3);
  const s=syndrome(x,z);
  assert(s!==zero&&!recovery.has(s));
  recovery.set(s,[d,x[d],z[d]]);
}
function run(at=-1,j=0,initial=null){
  const x=Array(N).fill(0),z=x.slice(),bad=Array(16).fill(false),r=Array(16).fill(0);
  function pauli(d,v){x[d]=m(x[d]+v%3);z[d]=m(z[d]+Math.floor(v/3));}
  if(initial) pauli(...initial);
  for(let n=0;n<ops.length;n++){
    const {type,targets:[u,v],k,num,conditional,first,w}=ops[n];
    if(conditional&&bad[num])continue;
    // A common cat X shift applies exactly a data stabilizer; remove its modal value.
    if(first){const h=[0,0,0]; for(let i=0;i<w;i++)h[x[A+i]]++;const a=h.indexOf(Math.max(...h));for(let i=0;i<w;i++)x[A+i]=m(x[A+i]-a);}
    // Measurements treat explicit location faults as pre-measurement Paulis.
    if(n===at&&(type==="mx"||type==="mz")) pauli(u,j);
    if(type==="prep"){x[u]=z[u]=0;}
    if(type==="sum"){x[v]=m(x[v]+k*x[u]);z[u]=m(z[u]-k*z[v]);}
    if(type==="cz"){z[v]=m(z[v]+k*x[u]);z[u]=m(z[u]+k*x[v]);}
    if(type==="mz"){bad[num] ||= x[u]!==0;}
    if(type==="mx"){r[num]=m(r[num]+z[u]);}
    if(n===at&&type!=="mx"&&type!=="mz"){pauli(u,j%9);if(v!==undefined)pauli(v,Math.floor(j/9));}
  }
  const weight=()=>x.slice(0,D).filter((u,i)=>u||z[i]).length;
  const pre=weight(), label=x.slice(0,D).map((a,d)=>a+3*z[d]).join(''), reports=[0,8].map(k=>r.slice(k,k+8).map((v,j)=>bad[k+j]?"!":v).join(""));
  const corr=reports[0]===reports[1]?recovery.get(reports[0]):null;
  if(corr){const [d,a,b]=corr; x[d]=m(x[d]-a);z[d]=m(z[d]-b);}
  return {pre,post:weight(),reports,flag:bad.some(Boolean),label};
}

const mops=[]; let macroStep;
{
 const ops=mops;
 function macro(target,changes){let W=changes.filter(([i])=>i!==target).map(([b,s])=>({type:"SUM",a:target,b,s}));ops.push(...W.map(o=>({...o,s:-o.s})).reverse(),{type:"F",a:target,s:1},{type:"P",a:target,s:1},{type:"F",a:target,s:-1},...W)}
 for(let i=0;i<4;i++)macro(4+i,[[4+i,1],[i,1],[(i+1)%4,-1]]);macro(4,[[4,1],[5,1],[6,1],[7,1]]);for(let i=4;i<8;i++)ops.push({type:"P",a:i,s:1});
 function step(x,z,o){let a=o.a,b=o.b,s=o.s;if(o.type==="SUM"){x[b]=m(x[b]+s*x[a]);z[a]=m(z[a]-s*z[b])}else if(o.type==="F"){let y=x[a];x[a]=m(-s*z[a]);z[a]=m(s*y)}else z[a]=m(z[a]+2*s*x[a])}

 macroStep=step;
}

const clean=run(), Z=clean.label, cleanRep=clean.reports.join("/");
const b9=(i,k)=>Array.from({length:9},(_,j)=>j===i?k:0).join("");
const merge=(a,b,factor=1)=>[...a].map((v,i)=>{v=+v;const w=+b[i];return m(v%3+factor*(w%3))+3*m((v/3|0)+factor*(w/3|0))}).join("");
const syn=a=>syndrome([...a].map(v=>+v%3),[...a].map(v=>+v/3|0));
const wgt=a=>[...a].filter(x=>x!=="0").length;
function frame([s,t]){if(s!==t)return Z;const c=recovery.get(s);return c?b9(c[0],c[1]+3*c[2]):Z;}
const addSyn=(r,s)=>[...r].map((x,i)=>x==="!"?"!":m(+x+(+s[i]))).join("");
const keyAdd=(map,k,v)=>{if(map.has(k))map.get(k).mass+=v.mass;else map.set(k,v);};
const blind=new Map(), ext=new Map(), inherited=new Map(), summaries=new Map();
for(let i=0;i<ops.length;i++)for(let a=1;a<9**ops[i].targets.length;a++){
 const r=run(i,a), mass=ops[i].targets.length===1?10:1;
 const label=merge(r.label,frame(r.reports),-1);
 assert(wgt(label)<=1);
 const k=r.label+"|"+r.reports.join("/");
 keyAdd(ext,k,{...r,mass,at:i,pauli:a});
 if(r.reports.join("/")===cleanRep&&label!==Z)keyAdd(blind,label,{label,mass});
 if(label!==Z)keyAdd(inherited,label,{label,mass});
}
function macroLabel(col,inB,inP){
 const x=Array(8).fill(0),z=x.slice();x[inB]=inP%3;z[inB]=inP/3|0;
 for(const o of mops)macroStep(x,z,o);
 return x.map((u,j)=>b9(col,u+3*z[j]));
}
for(const l of inherited.values()){
 const col=[...l.label].findIndex(x=>x!=="0");
 for(let b=0;b<8;b++){
  const v=macroLabel(col,b,+l.label[col]); for(const u of v) {
   const s=syn(u);assert.equal(merge(u,frame([s,s]),-1),Z);
  }
 }
}
// Use actual suffix propagation grouped by output block, column and local Pauli.
const profiles=Array.from({length:8},()=>Array.from({length:9},()=>new Float64Array(9)));
let macroMass=0;
for(let at=0;at<mops.length;at++){
 const o=mops[at],sites=o.type==="SUM"?[o.a,o.b]:[o.a];
 for(let j=1;j<9**sites.length;j++){
  const x=Array(8).fill(0),z=x.slice(); sites.forEach((a,k)=>{const p=Math.floor(j/9**k)%9;x[a]=p%3;z[a]=p/3|0;});
  for(let k=at+1;k<mops.length;k++)macroStep(x,z,mops[k]);
  const mass=sites.length===1?10:1;macroMass+=9*mass;
  for(let b=0;b<8;b++)for(let col=0;col<9;col++)profiles[b][col][x[b]+3*z[b]]+=mass;
 }
}
const stats={firstResidualWeight:[...inherited.values()].reduce((s,q)=>s+q.mass,0)*8,firstBlindWeight:[...blind.values()].reduce((s,q)=>s+q.mass,0)*8, inheritedLabels:inherited.size,blindLabels:blind.size,macroMass};

function nextCheck(a){const s=syn(a);return merge(a,frame([s,s]),-1);}
const ell=[0,0,0,0,1,2,0,2,1];
const extBins = [...ext.values()];
for(let p=0;p<72;p++){
 const initial=[p/8|0,p%8+1], label=b9(...initial), s=syn(label);
 for(let q=0;q<8;q++){
   const a=extBins[(p*101+q*1291)%extBins.length];
   const r=run(a.at,a.pauli,initial);
   assert.equal(r.label,merge(a.label,label));
   assert.equal(r.reports.join("/"),a.reports.map(x=>addSyn(x,s)).join("/"));
 }
}
const local=new Map();
function testLocal(label){
 if(local.has(label))return local.get(label);
 const s=syn(label);
 const R={total:0,clear:0,w2:0,w3:0,logical:0,notSingleCoset:0};
 for(const out of extBins){
   const w=out.mass;const reports=out.reports.map(r=>addSyn(r,s));
   const raw=merge(label,out.label), r=merge(raw,frame(reports),-1);
   assert(wgt(r)<=3);R.total+=w;R.clear+=w*(r===Z);
   if(wgt(r)===2){R.w2+=w;R.example2??={label,second:out.label,reports,output:r};}
   if(wgt(r)===3)R.w3+=w;
   const later=nextCheck(r);
   if(syn(later)!==zero)R.notSingleCoset+=w;
   if(syn(later)===zero&&later!==Z){
     const logical=[dot(ell,[...later].map(v=>+v%3)),dot(ell,[...later].map(v=>+v/3|0))];
     if(logical.some(Boolean)){
       R.logical+=w;R.notSingleCoset+=w;R.exampleLogical??={label,second:out.label,reports,output:r,later,logical};
     }
   }
 }
 local.set(label,R);return R;
}
const lateByMode={};
for(const [mode,initial] of [["all_first_agreement_residual",inherited],["first_all_zero_record",blind]]){
 const row={macroFaultTotal:0,macroDangerousBlockMultiplicity:0,extractionFaultTotal:0,extractionLeavesWeight2:0,extractionLeavesWeight3:0,extractionExactlyClear:0,unseenLogicalAfterNextCleanBlock:0,extractionOutsideSingleCoset:0,macroOutsideSingleCosetMultiplicity:0,examples:{}};
 for(const {label,mass} of initial.values()){
  const col=[...label].findIndex(x=>x!=="0");
  for(let source=0;source<8;source++){
   const incoming=macroLabel(col,source,+label[col]);
   row.macroFaultTotal+=macroMass*mass;
   for(let b=0;b<8;b++){
    const target=incoming[b];
    if(target!==Z)for(let c=0;c<9;c++)for(let t=1;t<9;t++){
      const w=profiles[b][c][t]*mass;if(!w)continue;
      const r=nextCheck(merge(target,b9(c,t)));
      if(wgt(r)>=2) {
        row.macroDangerousBlockMultiplicity+=w;
        // Clean agreement can add a correction only if it annihilates the syndrome;
        // a zero-syndrome residual here has weight <=3, hence is a stabilizer.
        if(syn(r)!==zero)row.macroOutsideSingleCosetMultiplicity+=w;
        row.examples.macro??={source,firstLabel:label,block:b,secondCol:c,secondPauli:t,output:r};
      }
    }
    const l=testLocal(target);
    row.extractionFaultTotal+=l.total*mass;
    row.extractionExactlyClear+=l.clear*mass;
    row.extractionLeavesWeight2+=l.w2*mass;
    row.extractionLeavesWeight3+=l.w3*mass;
    row.unseenLogicalAfterNextCleanBlock+=l.logical*mass;
    row.extractionOutsideSingleCoset+=l.notSingleCoset*mass;
    if(l.example2)row.examples.extract??={source,firstLabel:label,block:b,...l.example2};
    if(l.exampleLogical)row.examples.logical??={source,firstLabel:label,block:b,...l.exampleLogical};
   }
  }
 }
 lateByMode[mode]=row;
}
assert(lateByMode.first_all_zero_record.extractionLeavesWeight2>0);
console.log(JSON.stringify({stats,lateByMode},null,2));
