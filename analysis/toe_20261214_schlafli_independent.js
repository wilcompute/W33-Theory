// Independent finite-field, incidence, weighted code and temporal controls.
const mod=x=>(x%3+3)%3;
const assert=(x,m)=>{if(!x)throw Error(m)};
const V=d=>Array.from({length:3**d},(_,n)=>Array.from({length:d},(_,i)=>Math.floor(n/3**(d-1-i))%3));
const P=V(4).filter(v=>v.find(x=>x)!==undefined&&v.find(x=>x)===1);
const norm=v=>v.map(x=>mod(x*v.find(y=>y))).join('');
const omega=(v,w)=>mod(v[0]*w[1]-v[1]*w[0]+v[2]*w[3]-v[3]*w[2]);
const pindex=new Map(P.map((v,i)=>[v.join(''),i]));
const planes=new Map();
for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(omega(P[i],P[j])){
 const v=P[i],w=P[j];
 const l=[[1,0],[0,1],[1,1],[1,2]].map(([a,b])=>pindex.get(norm(v.map((x,k)=>mod(a*x+b*w[k]))))).sort((a,b)=>a-b);
 planes.set(l.join(','),l);
}
const L=[...planes.values()].sort((a,b)=>{for(let i=0;i<4;i++)if(a[i]!==b[i])return a[i]-b[i];return 0});
const idx=new Map(L.map((l,i)=>[l.join(','),i]));
const perp=L.map(l=>idx.get(P.map((v,j)=>l.every(i=>!omega(v,P[i]))?j:-1).filter(j=>j>=0).join(',')));
const hist=(xs)=>xs.reduce((h,x)=>(h[x]=(h[x]||0)+1,h),{});
function cover(blocks,N,minBranch){
 const masks=blocks.map(b=>b.reduce((x,j)=>x|(1n<<BigInt(j)),0n));
 const by=Array.from({length:N},(_,j)=>blocks.flatMap((l,i)=>l.includes(j)?[i]:[]));
 const full=(1n<<BigInt(N))-1n, out=[];
 function rec(c,s){
  if(c===full){out.push(s.slice().sort((a,b)=>a-b));return}
  let cand=null;
  for(let j=0;j<N;j++)if(!(c&(1n<<BigInt(j)))){
   const a=by[j].filter(i=>!(masks[i]&c));
   if(!minBranch){cand=a;break}
   if(cand===null||a.length<cand.length)cand=a;
  }
  for(const i of cand)rec(c|masks[i],[...s,i]);
 }
 rec(0n,[]);return out;
}
function geometry(){
 const all=cover(L,40,true),closed=all.filter(s=>s.every(i=>s.includes(perp[i])));
 const pairs=L.flatMap((l,i)=>i<perp[i]?[[i,perp[i]]]:[]);
 const direct=cover(pairs.map(([i,j])=>[...L[i],...L[j]]),40,false);
 assert(all.length===459&&closed.length===27&&direct.length===27,'spread count');
 const lines=pairs.map(([i])=>closed.flatMap((s,k)=>s.includes(i)?[k]:[]));
 assert(lines.every(l=>l.length===3)&&new Set(lines.map(l=>l.join(','))).size===45,'45 triples');
 const A=closed.map((s,i)=>closed.map((t,j)=>+(i!==j&&!s.some(x=>t.includes(x)))));
 for(let i=0;i<27;i++)for(let j=0;j<27;j++){
  const n=A[i].reduce((a,x,k)=>a+x*A[j][k],0);
  assert(n===(i===j?16:A[i][j]?10:8),'SRG identity');
 }
 // Fixed witness obtained independently by server graph matching against divisor classes.
 // Search graph isomorphism with common-neighbor constraints and ordered candidates.
 const E=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>+(i===j)));
 const D=[...E.map(e=>[0,...e])];
 for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)D.push([1,...E[i].map((x,k)=>-x-E[j][k])]);
 for(let i=0;i<6;i++)D.push([2,...E[i].map(x=>x-1)]);
 const B=D.map((x,i)=>D.map((y,j)=>+(i!==j&&x[0]*y[0]-x.slice(1).reduce((s,a,k)=>s+a*y[k+1],0)===0)));
 let map=Array(27).fill(-1),used=new Set();
 function iso(){
  if(used.size===27)return true;
  let chosen=-1,cand=null;
  for(let i=0;i<27;i++)if(map[i]<0){
   const c=Array.from({length:27},(_,j)=>j).filter(j=>!used.has(j)&&map.every((v,k)=>v<0||A[i][k]===B[j][v]));
   if(cand===null||c.length<cand.length){chosen=i;cand=c;}
  }
  for(const j of cand){map[chosen]=j;used.add(j);if(iso())return true;used.delete(j);map[chosen]=-1;}
  return false;
 }
 assert(iso(),'cubic divisor isomorphism');
 const pm=P.map((p,i)=>pairs.flatMap(([a,b],j)=>L[a].includes(i)||L[b].includes(i)?[j]:[]));
 assert(pm.every(s=>s.length===9&&new Set(s.flatMap(i=>lines[i])).size===27),'point spread');
 const overlap={};
 for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){
  const n=pm[i].filter(x=>pm[j].includes(x)).length;
  assert(n===(omega(P[i],P[j])?1:3),'W33 reconstruction');
  const k=omega(P[i],P[j])?'nonorthogonal_1':'orthogonal_3';overlap[k]=(overlap[k]||0)+1;
 }
 const total=cover(lines,27,false);assert(total.length===200,'all line spreads');
 return {all_spreads:all.length,complement_closed:closed.length,direct_complement_pair_covers:direct.length,
         cubic_divisor_isomorphism:map,GQ_lines:lines.length,GQ_all_line_spreads:total.length,
         distinguished_spreads:pm.length,overlap,point_vectors:P,closed_spreads:closed.map(s=>s.map(i=>L[i])),
         incidence_lines:lines,W33_to_GQ_spreads:pm};
}
function weightedCode(){
 // Exact moment checks on every reduced monomial with degree <=8.
 const X=V(5).filter(x=>x[4]!==2&&x.some(Boolean));
 const exponents=V(5).filter(a=>a.reduce((s,x)=>s+x,0)<=8);
 for(const a of exponents){
  const s=X.reduce((s,x)=>s+(x[4]-2)*x.reduce((p,v,i)=>p*v**a[i],1),0);
  assert(mod(s)===(a.some(Boolean)?0:2),'weighted moment');
 }
 const gateInputs=V(4);
 for(const l of gateInputs){
  const value=X.reduce((sum,x)=>{
   const F=l.reduce((r,a,i)=>r*mod(a+x[i]*x[i]+x[(i+1)%4]*x[4]),1);
   return sum-(x[4]-2)*F;
  },0);
  assert(mod(value)===mod(l.reduce((r,x)=>r*x,1)),'logical quartic');
 }
 const projection=[];
 for(const [a,b,x,z] of V(4)){
  const count=hist(V(2).map(([y,w])=>mod(a*b*(x*y+z*w))));
  const amp=(count[0]||0)-(count[1]||0);
  assert((count[1]||0)===(count[2]||0)&&amp===(mod(a*b)&& (x||z)?0:9),'projection');
  projection.push(amp/9);
 }
 return {weighted_moment_checks:exponents.length,quartic_input_checks:81,projection:hist(projection)};
}
function temporal(){
 let errs=[],kvals=[.1,.03,.01,.003,2];
 for(const k of kvals){
  const a=1,b=2,c=Math.cos(k/2)*Math.cos(k),s=Math.sin(k/2)*Math.sin(k);
  const h=c-(a*a/(b*b)+b*b/(a*a))/2*s;
  errs.push({k,half_trace:h,stable:Math.abs(h)<=1});
 }
 // Periodic homogeneous scale, fixed mean 1.5 but varying amplitude.
 // ADM gravity functional per spatial coordinate volume, omitting 1/(16 pi G).
 const rows=[];
 for(const amplitude of [0,.1,.25,.5]){
  let kinetic=0,mean=0;const N=100000;
  for(let i=0;i<N;i++){
   const t=(i+.5)/N,a=1.5+amplitude*Math.cos(2*Math.PI*t),ap=-2*Math.PI*amplitude*Math.sin(2*Math.PI*t);
   kinetic-=6*ap*ap/a**5/N;mean+=a/N;
  }
  assert(Math.abs(mean-1.5)<1e-10,'same conformal period');
  rows.push({amplitude,mean,ADM_kinetic_integral:kinetic});
 }
 return {layer_monodromy:errs,same_optical_period_distinct_gravity:rows};
}
function hypercharge(){
 // G2 roots in short alpha, long beta coordinates; coroot charges.
 const positive=[[1,0],[0,1],[1,1],[2,1],[3,1],[3,2]];
 const short=[[1,0],[1,1],[2,1]];
 const weights7=[[0,0],...short,...short.map(v=>v.map(x=>-x))];
 const weights14=[[0,0],[0,0],...positive,...positive.map(v=>v.map(x=>-x))];
 const branch=(weights,weak)=>{
  const H={};
  for(const [a,b] of weights){
   const q=weak==='short'?b:a,m=weak==='short'?2*a-3*b:-a+2*b;
   (H[q]??=[]).push(m);
  }
  const out=[];
  for(const [q,ms] of Object.entries(H)){
   const w=ms.slice();
   while(w.length){const m=Math.max(...w);for(let j=m;j>=-m;j-=2){const i=w.indexOf(j);assert(i>=0,'SU2 weights');w.splice(i,1);}
    out.push({q:Number(q),dimension:m+1});
   }
  }
  return out.sort((a,b)=>a.q-b.q||a.dimension-b.dimension);
 };
 const result=[];
 for(const weak of ['short','long']){
  const b7=branch(weights7,weak),b14=branch(weights14,weak);
  assert(b7.reduce((s,x)=>s+x.dimension,0)===7,'7');
  assert(b14.reduce((s,x)=>s+x.dimension,0)===14,'14');
  const doublets=b7.filter(x=>x.dimension===2).map(x=>x.q);
  const coloredSinglets=[0,...b7.filter(x=>x.dimension===1).map(x=>x.q)];
  assert(doublets.every(x=>Math.abs(x)===1)&&!coloredSinglets.some(x=>Math.abs(x)===4),'hypercharge ratio no-go');
  result.push({weak_root:weak,G2_7:b7,G2_14:b14,colored_singlet_charges:coloredSinglets});
 }
 return result;
}
const results={geometry:geometry(),code:weightedCode(),temporal:temporal(),hypercharge:hypercharge()};
if(typeof process!=='undefined')console.log(JSON.stringify(results,null,2));
