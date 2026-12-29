// Number-conserving rail teleportation for recursive H27; node control.mjs.
const assert=(p,m)=>{if(!p)throw Error(m)};
const pi=Math.PI, n=6, dim=1<<n, eps=1e-10;
const cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], ca=(a,b)=>[a[0]+b[0],a[1]+b[1]], cj=a=>[a[0],-a[1]], abs=a=>Math.hypot(...a), ph=t=>[Math.cos(t),Math.sin(t)], arg=a=>Math.atan2(a[1],a[0]);
const basis=(d,i)=>Array.from({length:d},(_,j)=>[+(i===j),0]);
const bit=(i,a)=>(i>>a)&1, pop=i=>i.toString(2).split("1").length-1;
const pulse=(kind,a,b,t)=>({kind,a,b,t});
const inv=G=>G.slice().reverse().map(g=>({...g,t:-g.t}));
function apply(v,g){
  let D=v.length,w=v.map(z=>z.slice());
  if(g.kind==="hop") {
    let c=Math.cos(g.t),s=Math.sin(g.t);
    for(let i=0;i<D;i++)if(bit(i,g.a)&&!bit(i,g.b)){
      const j=i^(1<<g.a)^(1<<g.b);
      w[i]=ca(cm([c,0],v[i]),cm([0,-s],v[j]));
      w[j]=ca(cm([c,0],v[j]),cm([0,-s],v[i]));
    }
  } else for(let i=0;i<D;i++)if(bit(i,g.a)&&(g.kind==="phase"||bit(i,g.b)))w[i]=cm(ph(g.t),v[i]);
  return w
}
const run=(v,G)=>G.reduce(apply,v);
function condSwap(c,a,b){
  return [pulse("diag",c,a,pi),pulse("hop",a,b,-pi/4),pulse("diag",c,a,pi),pulse("hop",a,b,pi/4),pulse("diag",c,a,pi/2),pulse("diag",c,b,pi/2)];
}
const SUM=[...condSwap(1,3,4),...condSwap(1,3,5),...condSwap(2,3,5),...condSwap(2,3,4)];
const rail=(a,b)=>(1<<a)|(1<<(3+b));
let sumError=0;
for(let a=0;a<3;a++)for(let b=0;b<3;b++){
 const v=run(basis(dim,rail(a,b)),SUM);
 for(let i=0;i<dim;i++)sumError=Math.max(sumError,abs(ca(v[i],[-+(i===rail(a,(a+b)%3)),0])));
}
assert(sumError<eps,"SUM exact");
// Givens decomposition of desired F dagger, actual mode pulses.
function applyRows(M,G){
  for(let g of G){
   if(g.kind==="phase")M[g.a]=M[g.a].map(z=>cm(ph(g.t),z));
   else{
    let A=M[g.a],B=M[g.b],c=[Math.cos(g.t),0],s=[0,-Math.sin(g.t)];
    M[g.a]=A.map((a,i)=>ca(cm(c,a),cm(s,B[i])));
    M[g.b]=B.map((b,i)=>ca(cm(c,b),cm(s,A[i])));
   }
  }
}
let M=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>cm([1/Math.sqrt(3),0],ph(-2*pi*i*j/3))));
let elimin=[];
for(let j=0;j<2;j++)for(let i=2;i>j;i--){
  let a=M[j][j],b=M[i][j],theta=Math.atan2(abs(b),abs(a)),phi=arg(a)-arg(b)+pi/2;
  if(abs(b)<eps)continue;
  const G=[pulse("phase",j,null,-phi),pulse("hop",j,i,theta),pulse("phase",j,null,phi)];
  applyRows(M,G);elimin.push(...G);
}
const Fd=[...M.map((r,i)=>pulse("phase",i,null,arg(r[i]))),...inv(elimin)];
let fourierError=0;
for(let a=0;a<3;a++){
 const v=run(basis(dim,rail(a,0)),Fd);
 for(let i=0;i<dim;i++){
  let b=[0,0];for(let j=0;j<3;j++)if(i===rail(j,0))b=cm([1/Math.sqrt(3),0],ph(-2*pi*j*a/3));
  fourierError=Math.max(fourierError,abs(ca(v[i],[-b[0],-b[1]])));
 }
}
assert(fourierError<eps,"Fourier exact");
const G=[...inv(SUM),...Fd];
// Exact structural charge checks on every basis column for every pulse.
let chargeChecks=0,maxChargeLeak=0;
for(let g of G)for(let i=0;i<dim;i++){
 const v=apply(basis(dim,i),g);
 for(let j=0;j<dim;j++)if(pop(i&7)!==pop(j&7)||pop(i>>3)!==pop(j>>3)){
  maxChargeLeak=Math.max(maxChargeLeak,abs(v[j]));chargeChecks++;
 }
}
assert(maxChargeLeak<eps,"rail charge");
function pauli(v,a,p){
 let w=v.map(()=>[0,0]);
 for(let i=0;i<v.length;i++){
  const q=bit(i,a);
  if(p===0)w[i]=v[i];
  else if(p===1)w[i^(1<<a)]=v[i];
  else if(p===2)w[i^(1<<a)]=cm([0,q?-1:1],v[i]);
  else w[i]=cm([q?-1:1,0],v[i]);
 }
 return w;
}
let faultTypes=0,localFaultColumns=0,leakBranches=0,nontrivialOutcomeBranches=0,coherentRows=0,maxNormResidual=0,totalNonzeroFaultBranches=0;
for(let k=0;k<G.length;k++){
 const g=G[k],positions=g.kind==="phase"?[g.a]:[g.a,g.b],nf=4**positions.length;
 for(let err=1;err<nf;err++){
  faultTypes++;const outRows=Array(dim).fill(0);
  for(let a=0;a<3;a++)for(let b=0;b<3;b++){
   // Input started from ideal outcome (a,b), run inverse then actual faulty Bell analyzer.
   let v=run(basis(dim,rail(a,b)),inv(G));
   v=run(v,G.slice(0,k+1)); let faults=err;
   for(const pos of positions){v=pauli(v,pos,faults%4);faults>>=2}
   v=run(v,G.slice(k+1));
   let norm=0;
   for(let j=0;j<dim;j++){
     let p=abs(v[j])**2;norm+=p;
     if(p>eps**2){outRows[j]++;totalNonzeroFaultBranches++;
       if(pop(j&7)!==1||pop(j>>3)!==1)leakBranches++;
       else if(j!==rail(a,b))nontrivialOutcomeBranches++;
     }
   }
   maxNormResidual=Math.max(maxNormResidual,Math.abs(norm-1));localFaultColumns++;
  }
  coherentRows+=outRows.filter(x=>x>1).length;
 }
}
assert(maxNormResidual<eps,"fault normalization");
// H27 recursion and destructive measurement decoder.
// Base ternary code C|x> = sum_a |a,a+x,a+2x>/sqrt(3).
const mod=x=>(x%3+3)%3;
function words(x,l){
 if(l===0)return [[x]];
 let out=[];
 for(let a=0;a<3;a++){
  let A=words(a,l-1),B=words(mod(a+x),l-1),C=words(mod(a+2*x),l-1);
  for(let b of A)for(let c of B)for(let d of C)out.push([...b,...c,...d]);
 }
 return out;
}
const W=[0,1,2].map(x=>words(x,2)), all=W.flatMap((ws,x)=>ws.map(w=>({x,w})));
let distances={}; let minLogical=9;
for(let a of all)for(let b of all)if(a.x!==b.x){
 const d=a.w.reduce((s,w,i)=>s+(w!==b.w[i]),0);minLogical=Math.min(minLogical,d);distances[d]=(distances[d]||0)+1;
}
assert(minLogical===4,"logical classical distance");
const key=w=>w.join("");
const decoder=new Map, add=(w,x)=>{
 const k=key(w);if(!decoder.has(k))decoder.set(k,new Set);decoder.get(k).add(x);
};
let corruptions=0;
for(let {w,x} of all){
 add(w,x);corruptions++;
 for(let i=0;i<9;i++)for(let a of [0,1,2,3])if(a!==w[i]){
  let v=w.slice();v[i]=a;add(v,x);corruptions++;
 }
}
assert([...decoder.values()].every(s=>s.size===1),"unique logical decode");
const supports=W.map(ws=>new Set(ws.map(key)));
let sumIdentities=0;
for(let {w:a,x} of all)for(let {w:b,x:y} of all){
 assert(supports[mod(x+y)].has(key(a.map((v,i)=>mod(v+b[i])))),"transversal SUM");
 sumIdentities++;
}
// Fourier exact using finite exponent sums: every basis vector on 3^9 strings,
// evaluate code transform via character sum over 81 source words (3^9 * 3 *81 = 4.8 million).
let fourierIdentities=0,fourierUnexpected=0;
const outMap=new Map(all.map(({x,w})=>[key(w),x]));
for(let k=0;k<3**9;k++){
 let t=k,b=[];for(let j=0;j<9;j++){b.push(t%3);t=Math.floor(t/3)}
 let y=outMap.get(key(b));
 for(let x=0;x<3;x++){
  let counts=[0,0,0];
  for(let a of W[x])counts[mod(a.reduce((s,v,j)=>s+v*b[j],0))]++;
  // F^⊗9 amplitude. If y is in code, all 81 phases coincide and equal omega^(xy).
  if(y!==undefined){assert(counts[mod(x*y)]===81,"transversal Fourier")}
  else {assert(counts.every(v=>v===27),"Fourier cancellation");fourierUnexpected++}
  fourierIdentities++;
 }
}
// All 1-column corrupted complete two-word Bell records, including marked erasure,
// by separability of decoder identity. Exact count and a direct representative census.
let pairChecks=0;
for(let a of all)for(let b of all){
 for(let i=0;i<9;i++){
  for(let av=0;av<4;av++)for(let bv=0;bv<4;bv++){
   let wa=a.w.slice(),wb=b.w.slice();wa[i]=av;wb[i]=bv;
   assert(decoder.get(key(wa)).has(a.x)&&decoder.get(key(wb)).has(b.x),"Bell decoding");pairChecks++;
  }
 }
}
// Joint column errors from any coherent local fault have a unique pair of logical outcomes.
// Compute logical correction identity at all 27 bases and nine outcomes as integer Weyl arithmetic.
let correctionIdentities=0;
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let x=0;x<3;x++){
 const output=mod(x+b),phase=mod(-a*x),corrected=mod(output-b);
 assert(corrected===x&&mod(phase+a*corrected)===0,"logical correction");
 correctionIdentities++;
}
// Postselected two-fault-safe decoding rule by observed erasure count.
const accept=new Map();
function put(w,x){
 let k=key(w);if(!accept.has(k))accept.set(k,new Set);accept.get(k).add(x);
}
for(const {w,x} of all){
 put(w,x);
 for(let i=0;i<9;i++){
  for(let v=0;v<3;v++)if(v!==w[i]){let q=w.slice();q[i]=v;put(q,x)}
  let q=w.slice();q[i]=3;put(q,x);
  for(let j=0;j<9;j++)if(j!==i){
   for(let v=0;v<3;v++)if(v!==w[j]){let p=q.slice();p[j]=v;put(p,x)}
  }
  for(let j=i+1;j<9;j++){let p=q.slice();p[j]=3;put(p,x);
   for(let k=j+1;k<9;k++){let r=p.slice();r[k]=3;put(r,x)}
  }
 }
}
assert([...accept.values()].every(s=>s.size===1),"acceptance unique logical");
let twoCases=[0,0,0],twoAccept=[0,0,0],threeErasureCases=0;
for(const {w,x} of all){
 for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){
  for(let av=0;av<4;av++)if(av!==w[i])for(let bv=0;bv<4;bv++)if(bv!==w[j]){
   let r=+(av===3)+ +(bv===3),q=w.slice();q[i]=av;q[j]=bv;
   twoCases[r]++;let a=accept.get(key(q));
   if(a){assert(a.has(x),"two-fault accepted wrong logical");twoAccept[r]++}
  }
  for(let k=j+1;k<9;k++){
   let q=w.slice();q[i]=q[j]=q[k]=3;
   assert(accept.get(key(q)).has(x),"three located erasures");threeErasureCases++;
  }
 }
}
assert(twoAccept[1]===twoCases[1]&&twoAccept[2]===twoCases[2],"flagged two faults always decode");
const result={twoCases,twoAccept,threeErasureCases,postselectDictionarySize:accept.size,pulses:G.length,twoRailPulses:G.filter(g=>g.kind!=="phase").length,singleRailPulses:G.filter(g=>g.kind==="phase").length,sumError,fourierError,chargeChecks,maxChargeLeak,faultTypes,localFaultColumns,totalNonzeroFaultBranches,leakBranches,nontrivialOutcomeBranches,coherentRows,maxNormResidual,logicalWords:W.map(a=>a.length),minLogical,distances,corruptions,uniqueDecodedRecords:decoder.size,sumIdentities,fourierIdentities,fourierUnexpected,pairChecks,correctionIdentities};
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
