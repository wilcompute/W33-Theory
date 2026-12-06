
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
const clean=run();
assert.deepEqual(clean,{pre:0,post:0,reports:[zero,zero],flag:false,label:'000000000'});
for(let d=0;d<D;d++) for(let j=1;j<9;j++){
  const x=Array(D).fill(0),z=x.slice();x[d]=j%3;z[d]=Math.floor(j/3);
  const expected=syndrome(x,z);
  assert.deepEqual(run(-1,0,[d,j]),{pre:1,post:0,reports:[expected,expected],flag:false,label:Array.from({length:9},(_,k)=>k===d?j:0).join('')});
}
const counts={locations:ops.length,events:0,flagged:0,preOne:0,postOne:0,allZeroButDataError:0};
const perType={}, posterior=new Map();
let blind;
for(let at=0;at<ops.length;at++) for(let j=1;j<9**ops[at].targets.length;j++){
  const o=ops[at], v=run(at,j);
  if(!(v.pre<=1&&v.post<=1))throw Error(JSON.stringify({at,j,o,v}));
  counts.events++;
  const key=v.reports.join('/'); if(!posterior.has(key))posterior.set(key,new Map()); const row=posterior.get(key); row.set(v.label,(row.get(v.label)||0)+(o.targets.length===1?10:1));
  counts.flagged+=+v.flag;
  counts.preOne+=+(v.pre===1);
  counts.postOne+=+(v.post===1);
  if(v.post===1&&v.reports.every(y=>y===zero)){
    counts.allZeroButDataError++;
    blind={at,pauliBase9:j,op:o,...v};
  }
  const p=perType[o.type]??={events:0,flagged:0,residual:0};
  p.events++;p.flagged+=+v.flag;p.residual+=v.post;
}
const last=ops.findLastIndex(o=>o.conditional);
const zOnData=27; // second rail is Z, first rail is I
const v=run(last,zOnData);
assert(v.post===1&&v.reports.every(y=>y===zero));
let omitted=0,noInformation=0,ambiguous=0;
for(const [k,row] of posterior){const vals=[...row.values()],total=vals.reduce((a,b)=>a+b,0);if(vals.length>1)ambiguous++; const u=k===zero+'/'+zero ? (row.get('000000000')??0):Math.max(...vals); omitted+=total-u;if(k===zero+'/'+zero)noInformation=total-u;}
console.log(JSON.stringify({weightedFirstOrder:{denominator:80,omitted,noInformation,ambiguous,reportRows:posterior.size},
  supportSizes:H.map(r=>r.filter(Boolean).length), incomingCorrected:72,
  counts,perType,explicitBlindWitness:{location:last,op:ops[last],pauliBase9:zOnData,...v},blind
},null,2));

