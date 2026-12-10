"use strict";
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)}, pc=x=>{let s=0;while(x){x&=x-1;s++}return s},par=x=>pc(x)&1,range=n=>Array.from({length:n},(_,i)=>i),hist=(a,k)=>{const x={};for(const z of a){const t=k(z);x[t]=(x[t]||0)+1}return x};
 // 1: exact syndrome-translation block decomposition of the binary Hamming code
 const cols=[1,2,3,4,5,6,7],sy=x=>cols.reduce((a,c,i)=>a^((x>>i&1)?c:0),0),C=range(128).filter(x=>sy(x)===0),reps=range(8).map(s=>s?1<<(s-1):0);
 assert(C.length===16,"code size");const chars=new Map();for(const w of range(128)){let k=C.map(c=>par(w&c)).join("");if(!chars.has(k))chars.set(k,w)}
 assert(chars.size===16,"character size");let checks=0,blocks=[];
 for(const w of chars.values()){
  const H=range(8).map(s=>range(8).map(t=>s===t?pc(s):0));
  for(const s of range(8))for(const i of range(7)){const t=s^cols[i],c=reps[s]^(1<<i)^reps[t];assert(sy(c)===0,"shift");H[t][s]-=par(w&c)?-1:1}
  for(const x of range(128)){const s=sy(x),a=x^reps[s];for(const i of range(7)){let y=x^(1<<i),t=sy(y),b=y^reps[t];assert((par(w&a)?-1:1)*H[t][s]===-(par(w&b)?-1:1),"block intertwiner");checks++}}
  assert(H.every((r,i)=>r.every((v,j)=>v===H[j][i])),"symmetry");blocks.push(H)
 }
 let triple=[];for(const c of C.filter(c=>pc(c)===3)){const is=range(7).filter(i=>c>>i&1);let num=0;for(const i of is)for(const j of is)if(i!==j){let k=is.find(t=>t!==i&&t!==j);num+=36/(pc(cols[i])*pc(cols[k]))}assert(Number.isInteger(num),"rational");triple.push({word:c,columns:is.map(i=>cols[i]),coefficientNumeratorOver36:num})}
 // 2: hypercubic scalar transfer, moments and eighth-order massless residual
 const offsets=[];for(const a of [-1,0,1])for(const b of [-1,0,1])for(const c of [-1,0,1])for(const d of [-1,0,1]){const v=[a,b,c,d],w=[0,12,1,1,0][v.filter(Boolean).length];if(w)offsets.push({v,w})}
 const sum=f=>offsets.reduce((a,{v,w})=>a+w*f(v),0);
 const moments=[sum(v=>1),sum(v=>v[0]**2),sum(v=>v[0]**2*v[1]**2),sum(v=>v[0]**2*v[1]**2*v[2]**2)];assert(moments.join()==="152,60,20,8","moments");
 const B=c=>12+2*c.reduce((a,b)=>a+b,0)+4*(c[0]*c[1]+c[0]*c[2]+c[1]*c[2]),S=c=>24*c.reduce((a,b)=>a+b,0)+4*(c[0]*c[1]+c[0]*c[2]+c[1]*c[2])+8*c[0]*c[1]*c[2];
 const corners=range(8).map(i=>B(range(3).map(j=>i>>j&1?-1:1)));assert(Math.min(...corners)===6,"positive B");
 const energies=[];for(const r of [.5,1,2])for(const d of [1,2,3]){const k=range(3).map(i=>i<d?r/Math.sqrt(d):0),c=k.map(Math.cos),e=Math.acosh((152-S(c))/(2*B(c)));energies.push({r,d,E:e,relativeError:e/r-1})}
 // 3: actual E8 discriminant classes by explicit short-vector enumeration in doubled coordinates
 const key=v=>{const m=v.map(t=>(t%4+4)%4),a=m.join(""),b=m.map(t=>(t+2)%4).join("");return (a<b?a:b)+":"+((v.reduce((a,b)=>a+b,0)%8+8)%8)};
 const roots=[],norm4=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let s of [-2,2])for(let t of [-2,2]){let v=range(8).map(k=>k===i?s:k===j?t:0);roots.push(v)}
 for(let z=0;z<256;z++){let v=range(8).map(i=>z>>i&1?-1:1);if(v.reduce((a,b)=>a+b,0)%4===0)roots.push(v)}
 for(let i=0;i<8;i++)for(let s of [-4,4])norm4.push(range(8).map(k=>i===k?s:0));
 for(let m=0;m<256;m++)if(pc(m)===4)for(let z=0;z<256;z++)if((z&~m)===0)norm4.push(range(8).map(i=>m>>i&1?(z>>i&1?-2:2):0));
 for(let i=0;i<8;i++)for(let z=0;z<256;z++){let v=range(8).map(k=>(z>>k&1?-1:1)*(k===i?3:1));if(v.reduce((a,b)=>a+b,0)%4===0)norm4.push(v)}
 const h1=hist(roots,key),h2=hist(norm4,key);assert(roots.length===240&&norm4.length===2160&&Object.keys(h1).length===120&&Object.keys(h2).length===135&&Object.values(h1).every(x=>x===2)&&Object.values(h2).every(x=>x===16),"E8 coset counts");assert(!Object.keys(h1).some(k=>k in h2),"disjoint");
 const type=(a,b)=>a===0&&b===0?0:par(a&b)?1:2;let glue={},norm4by={},words=0;for(let a=0;a<16;a++)for(let c=0;c<16;c++)for(let b=0;b<16;b++){let t=[type(a,b),type(c,b),type(a^c,b)].sort((x,y)=>x-y);let k=t.join("");glue[k]=(glue[k]||0)+1;let n=t.reduce((a,b)=>a+b,0);assert(n===0||n>=4,"rootless");if(n===4)norm4by[k]=(norm4by[k]||0)+t.reduce((a,b)=>a*[1,2,16][b],1);words++}
 norm4by["000"]=720;assert(words===4096&&Object.values(norm4by).reduce((a,b)=>a+b,0)===196560,"Leech kissing");
 // 4: exhaustive Pauli X component propagation for verified cat parity, single faults after each CNOT
 let cat=[];
 for(const w of [3,5,8,9,12,14,15,18]){
  const gates=[];for(let i=1;i<w;i++)gates.push({a:0,b:i,kind:"prep"});for(let i=0;i<w-1;i++){gates.push({a:i,b:w+i,kind:"verify"});gates.push({a:i+1,b:w+i,kind:"verify"})}for(let i=0;i<w;i++)gates.push({a:i,b:2*w-1+i,kind:"data"});
  // data circuit models controlled-X parity; controlled-Z follows by local basis change.
  let accepted=0,rejected=0,max=0,unverified=0,measurementFaults=0;const full=(1<<w)-1;
  for(let l=0;l<gates.length;l++)for(let p=1;p<16;p++){
   const g=gates[l];let x=new Set(),z=new Set();if(p&1)x.add(g.a);if(p&2)z.add(g.a);if(p&4)x.add(g.b);if(p&8)z.add(g.b);
   const toggle=(s,i)=>s.has(i)?s.delete(i):s.add(i);
   for(let j=l+1;j<gates.length;j++){const {a,b}=gates[j];if(x.has(a))toggle(x,b);if(z.has(b))toggle(z,a)}
   if(g.kind==="prep")unverified=Math.max(unverified,Math.min(range(w).filter(i=>x.has(i)).length,range(w).filter(i=>!x.has(i)).length));
   if(range(w-1).some(i=>x.has(w+i))){rejected++;continue}
   accepted++;let n=range(w).filter(i=>x.has(2*w-1+i)||z.has(2*w-1+i)).length;
   // full X on all data is the measured Pauli, harmless within the measured eigenspace;
   // no Z on data for a prep fault. Handle modulo measured Pauli rather than raw weight.
   let nm=range(w).filter(i=>!x.has(2*w-1+i)||z.has(2*w-1+i)).length;max=Math.max(max,Math.min(n,nm));assert(Math.min(n,nm)<=1,"hook fault");if(range(w).reduce((a,i)=>a^Number(z.has(i)),0))measurementFaults++;
  }
  cat.push({w,accepted,rejected,maxDataWeightModuloMeasuredPauli:max,maxUnverifiedCatXWeight:unverified,acceptedCatReadoutPhaseFaults:measurementFaults})
 }
 // 5: modular-clock Fisher ceiling (Reeb-Wolf optimization), evaluate exact defining scalar equation.
 const clocks=[];for(const d of [2,3,4,9,27,81,240]){let a=2,b=2*Math.log(d)+10;for(let n=0;n<100;n++){let x=(a+b)/2;if(x*Math.tanh((x-Math.log(d-1))/2)>2)b=x;else a=x}let x=(a+b)/2,P=.5+1/x;const vals=[P,...range(d-1).map(()=> (1-P)/(d-1))],mean=vals.reduce((a,p)=>a-p*Math.log(p),0),v=vals.reduce((a,p)=>a+p*(-Math.log(p)-mean)**2,0);assert(Math.abs(4*v-(x*x-4))<1e-10,"clock maximum");clocks.push({d,x,P,QFI:4*v})}
 return {syndrome:{size:C.length,characterCount:chars.size,exactIntertwinerChecks:checks,weightDistribution:hist(C,pc),tripleCoefficients:triple},spacetime:{moments,cornerTransferCouplings:corners,energies},leech:{shortVectors:[roots.length,norm4.length],cosetSizes:[Object.keys(h1).length,Object.keys(h2).length],glueTypeCounts:glue,norm4ByType:norm4by,totalNorm4:196560},cat,clocks};
}
console.log(JSON.stringify(run(),null,2));
