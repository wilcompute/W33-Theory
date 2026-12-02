"use strict";
const calc=function calc(C,D){
 const mod=x=>(x%3+3)%3,n=7,S=729;const enc=a=>a.reduce((s,x,i)=>s+mod(x)*3**i,0),dec=(x,n)=>Array.from({length:n},(_,i)=>Math.floor(x/3**i)%3);
 const add=(x,y,n)=>enc(dec(x,n).map((v,i)=>v+Math.floor(y/3**i)%3));
 const plus=Array.from({length:S},(_,x)=>Array.from({length:S},(_,y)=>add(x,y,6)));
 const err=[];for(let j=0;j<n;j++){err[j]=[];for(let x=0;x<3;x++)for(let z=0;z<3;z++)err[j][3*x+z]=[enc([...C.Z.map(r=>r[j]*x),...C.X.map(r=>r[j]*z)]),enc([x*C.LZ[j],z*C.LX[j]])]}
 if(new Set(err.flat().filter(([s])=>s!==0).map(([s])=>s)).size!==56)throw Error("single syndrome");
 function decode(mask){
   let states=new Map([[0,0]]);
   for(let j=0;j<n;j++)if(mask>>j&1){let q=new Map();for(let [s,l] of states)for(let [a,b] of err[j]){let k=plus[s][a],v=add(l,b,2);if(q.has(k)&&q.get(k)!==v)throw Error("erasure ambiguity");q.set(k,v)}states=q}
   let queue=[...states.keys()];
   for(let i=0;i<queue.length;i++){let s=queue[i],l=states.get(s);for(let j=0;j<n;j++)if(!(mask>>j&1))for(let [a,b] of err[j].slice(1)){let k=plus[s][a];if(!states.has(k)){states.set(k,add(l,b,2));queue.push(k)}}}
   if(states.size!==S)throw Error("syndrome span");return states
 }
 const tables=new Map();for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){for(let mask of [0,1<<i,1<<j,(1<<i)|(1<<j)])if(!tables.has(mask))tables.set(mask,decode(mask))}
 // truth table for all pairs and four erasure flags. Pair Pauli q=(x,z,a,b).
 const tests=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let flags=0;flags<4;flags++){
  let mask=(flags&1?1<<i:0)|(flags&2?1<<j:0),D0=tables.get(mask),bad=new Uint8Array(81*81);
  for(let a=0;a<81;a++)for(let b=0;b<81;b++){let x=err[i][Math.floor(a/9)],y=err[j][Math.floor(b/9)],z=err[i][a%9],w=err[j][b%9];
    const ok=(x,y)=>D0.get(plus[x[0]][y[0]])===add(x[1],y[1],2);
    bad[81*a+b]=+( !ok(x,y)||!ok(z,w) );
  }if(flags===3&&bad.some(x=>x))throw Error("two erasures");tests.push({i,j,flags,bad})
 }
 for(let j=0;j<n;j++)for(let [s,l] of err[j]){if(tables.get(0).get(s)!==l||tables.get(1<<j).get(s)!==l)throw Error("single fault")}
 const rows=[];
 for(let [ri,r] of D.rows.entries()){
  let pp=r.paulis.map(x=>x[4]),p0=pp[0],e=r.average_leakage,u=pp.slice(1);let pbad=1-p0;
  let sums=[0,0,0,0];
  for(let t of tests)for(let a=0;a<81;a++)for(let b=0;b<81;b++)if(t.bad[81*a+b]){
    let pa=t.flags&1?e/81:a?pp[a]:0,pb=t.flags&2?e/81:b?pp[b]:0;sums[t.flags]+=pa*pb*p0**5
  }
  let tail=0;const bin=[1,7,21,35,35,21,7,1];for(let k=3;k<=7;k++)tail+=bin[k]*pbad**k*p0**(7-k);
  const low=sums.reduce((a,b)=>a+b,0);
  rows.push({row:ri,exchange_error:r.exchange_error,drift_error:r.drift_error,local_error:r.local_error,jitter_sigma:r.jitter_sigma,seed:r.seed,primitive_bad:pbad,primitive_erasure:e,logical_failure_lower:low,logical_failure_upper:low+tail,tail_three_or_more:tail,failure_two_unlocated:sums[0],failure_first_erased:sums[1],failure_second_erased:sums[2],failure_two_erased:sums[3]})
 }
 return {syndrome_count:S,decoder_tables:tables.size,pair_outcome_tests:tests.length*81*81,rows,scope:"Exact <=2 fault enumeration for mathematically Pauli-twirled full SUM on seven independent pairs, separate CSS syndrome decoding with flags and maximally mixed replacement of both erased qutrits. Tail >=3 bounded, no physical syndrome extraction or real leakage detector."}
};
console.log(JSON.stringify(calc(require("../data/toe_20261201b_outer_css_block_fault.json"),require("../data/toe_20261202c_native_full_SUM.json")),null,2));
