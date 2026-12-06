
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
const cleanBlock=run();
const zlab=cleanBlock.label;
const cleanRep=cleanBlock.reports.join("/");
const cleanRec=Array(8).fill(cleanRep).join("|"), cleanLabel=Array(8).fill(zlab).join("|");
const unitPrior = new Map();
const stats={macroLocations:9*mops.length,extractLocations:8*ops.length,macroTrials:0,
  extractionTrials:0,macroAnyExactFailure:0,extractionAgreementResidual:0,extractionFlags:0,verifiedSingleIncoming:0,
  extractionSilent:0,macroActiveHistogram:{},macroGateWeight:0,extractionGateWeight:0};

const records=new Map();
function put(rec, lab, w, origin, recoverLabel){
  if(!records.has(rec))records.set(rec,{cosets:new Map(),recovery:recoverLabel,counts:[0,0]});
  const row=records.get(rec);
  assert.equal(row.recovery,recoverLabel);
  row.cosets.set(lab,(row.cosets.get(lab)||0)+w);
  row.counts[origin]+=w;
}
function guessed(r){
  const corr=r.reports[0]===r.reports[1]?recovery.get(r.reports[0]):null;
  return corr?Array.from({length:9},(_,d)=>d===corr[0]?corr[1]+3*corr[2]:0).join(""):zlab;
}
for(let col=0;col<9;col++)for(let j=1;j<9;j++){
  const out=run(-1,0,[col,j]);
  assert.equal(out.post,0);
  assert.equal(guessed(out),out.label);
  unitPrior.set(col+":"+j,out);
  stats.verifiedSingleIncoming++;
}
for(let at=0;at<mops.length;at++){
  const o=mops[at], sites=o.type==="SUM"?[o.a,o.b]:[o.a];
  for(let j=1;j<9**sites.length;j++){
    const x=Array(8).fill(0),z=x.slice();
    sites.forEach((a,k)=>{const s=Math.floor(j/9**k)%9;x[a]=s%3;z[a]=Math.floor(s/3)});
    for(let k=at+1;k<mops.length;k++)macroStep(x,z,mops[k]);
    const patterns=x.map((a,b)=>a+3*z[b]);
    const act=patterns.filter(Boolean).length;
    assert(act>=1);
    for(let col=0;col<9;col++){
      const reports=patterns.map(j=>j?unitPrior.get(col+":"+j):cleanBlock);
      const rec=reports.map(o=>o.reports.join("/")).join("|");
      const lab=reports.map(o=>o.label).join("|");
      const recLab=reports.map(guessed).join("|");
      assert.equal(recLab,lab);
      const w=sites.length===1?10:1;
      put(rec,lab,w,0,recLab);
      stats.macroGateWeight+=w;
      stats.macroTrials++;
      stats.macroActiveHistogram[act]=(stats.macroActiveHistogram[act]||0)+1;
    }
  }
}
let blind=null, unsafeWitness=null, weightTwoWitness=null;
for(let at=0;at<ops.length;at++)for(let j=1;j<9**ops[at].targets.length;j++){
  const out=run(at,j), o=ops[at], rep=out.reports.join("/"), corr=guessed(out);
  assert(out.pre<=1 && out.post<=1);
  const w=o.targets.length===1?10:1;
  for(let b=0;b<8;b++){
    const rr=Array(8).fill(cleanRep), ll=Array(8).fill(zlab), gg=Array(8).fill(zlab);
    rr[b]=rep;ll[b]=out.label;gg[b]=corr;
    put(rr.join("|"),ll.join("|"),w,1,gg.join("|"));
    stats.extractionTrials++;
    stats.extractionGateWeight+=w;
    stats.extractionAgreementResidual+=out.post;
    stats.extractionFlags+=+out.flag;
    if(rep===cleanRep&&out.label!==zlab){
      stats.extractionSilent++;
      if(o.conditional && j===27)blind={block:b,location:at,op:o,pauli:j,postLabel:out.label};
    }
  }
}
assert(stats.macroLocations===369&&stats.macroTrials===17208&&stats.extractionTrials===136768&&stats.extractLocations===3272);
const post={records:records.size,mixedOriginRecords:0,ambiguousRecords:0,weightedAgreementLoss:0,weightedBayesLoss:0,
 weightedNoInformation:0,weightedSafeBayesLoss:0,bayesMaxResidualsPerBlock:0,unsafeBayesRecords:0,unsafeAfterSingleDecoder:0};
function diffPerBlock(a,b){
  return a.split("|").map((p,i)=>{let q=b.split("|")[i];return [...p].reduce((s,x,j)=>s+(x!==q[j]),0)});
}
const logicalBasis=[0,0,0,0,1,2,0,2,1];
assert(H.every(h=>dot(h,logicalBasis)===0));
function logical(a){
  return a.split("|").map(p=>{const v=[...p].map(Number);return [dot(logicalBasis,v.map(x=>x%3)),dot(logicalBasis,v.map(x=>Math.floor(x/3)))].join("");}).join("|");
}
for(const [rec,row] of records){
  let best='', bw=-1, total=0;
  for(const [lab,w] of row.cosets){if(w>bw){best=lab;bw=w}total+=w}
  if(rec===cleanRec){best=cleanLabel;bw=row.cosets.get(best)||0;post.weightedNoInformation=total-bw;}
  post.weightedBayesLoss+=total-bw;
  post.weightedAgreementLoss+=total-(row.cosets.get(row.recovery)||0);
  post.mixedOriginRecords+=+(row.counts[0]>0&&row.counts[1]>0);
  post.ambiguousRecords+=+(row.cosets.size>1);

  assert([...row.cosets.keys()].every(lab=>Math.max(...diffPerBlock(row.recovery,lab))<=1));
  let safe = row.cosets.get(row.recovery)||0, unsafe=false, harmful=false;
  for(const [lab,w] of row.cosets){
    if(rec!==cleanRec && w>safe && [...row.cosets.keys()].every(o=>Math.max(...diffPerBlock(lab,o))<=1))safe=w;
    const wts=diffPerBlock(best,lab);
    post.bayesMaxResidualsPerBlock=Math.max(post.bayesMaxResidualsPerBlock,...wts);
    if(Math.max(...wts)>1){
       unsafe=true;
       if(!weightTwoWitness) {
          const b=wts.findIndex(x=>x>1);
          weightTwoWitness={block:b,records:rec.split("|")[b],actual:lab.split("|")[b],correction:best.split("|")[b]};
       }
       for(let b=0;b<8;b++)if(wts[b]>1){
          const aa=lab.split("|")[b],bb=best.split("|")[b];
          const x=[...aa].map((v,i)=>m(Number(v)%3-Number(bb[i])%3));
          const z=[...aa].map((v,i)=>m(Math.floor(Number(v)/3)-Math.floor(Number(bb[i])/3)));
          const c=recovery.get(syndrome(x,z));
          if(c){
             x[c[0]]=m(x[c[0]]-c[1]);z[c[0]]=m(z[c[0]]-c[2]);
             if(dot(logicalBasis,x)||dot(logicalBasis,z)){
                harmful=true;
                if(!unsafeWitness)unsafeWitness={block:b,record:rec.split("|")[b],physical:aa,bayesChoice:bb,recovery:c,logical:[dot(logicalBasis,x),dot(logicalBasis,z)]};
             }
          }
       }
    }
  }
  post.unsafeBayesRecords+=+unsafe;
  post.unsafeAfterSingleDecoder+=+harmful;
  post.weightedSafeBayesLoss+=total-safe;
}
assert(post.weightedBayesLoss<=post.weightedAgreementLoss);
assert(stats.macroGateWeight===80*stats.macroLocations&&stats.extractionGateWeight===80*stats.extractLocations);
assert(blind&&post.weightedNoInformation>0);
console.log(JSON.stringify({schedule:stats,posterior:post,bayesCoefficient:post.weightedBayesLoss/80,
 agreementCoefficient:post.weightedAgreementLoss/80,safeBayesCoefficient:post.weightedSafeBayesLoss/80,weightTwoWitness,unsafeWitness,silentCoefficient:post.weightedNoInformation/80,blind},null,2));

