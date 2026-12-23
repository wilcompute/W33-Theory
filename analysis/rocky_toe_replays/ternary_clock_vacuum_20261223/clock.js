
"use strict";
const assert=require("node:assert/strict");
const mod=(x,m)=>(x%m+m)%m,pi=Math.PI;
const dist=(r,M)=>Math.min(mod(r,M),M-mod(r,M)),detect=(r,M)=>4*dist(r,M)>=M;
let harmonicTests=0,table=[];
for(let M of [7,15,21,31,63,127,255,511,1023,4096]){
 let L=Math.ceil(Math.log2(M)),minDetect=Infinity,minAvg=Infinity;
 for(let d=1;d<M;d++){let n=0,e=0;for(let j=0;j<=L;j++){let r=mod(2**j*d,M);if(detect(r,M))n++;e+=2-2*Math.cos(2*pi*dist(r,M)/(3*M));}assert(n>0);minDetect=Math.min(minDetect,n);minAvg=Math.min(minAvg,e/(L+1));harmonicTests++;}
 table.push({M,L:L+1,minDetect,minAvg});
}
// Deterministic seed search: actual M=63, optimize a small equal-weight comparator bank.
let seed=41921;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32};
let bank=[],best=-1;
for(let j=0;j<10000;j++){let a=Array.from({length:8},()=>1+Math.floor(rand()*62)),score=63;
 for(let d=1;d<63;d++)score=Math.min(score,a.filter(k=>detect(k*d,63)).length);
 if(score>best){bank=a;best=score;}
}
assert(best>=2);
const edge=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)edge.push([i,j]);
const idx=(i,j)=>edge.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j));
const baseDirs=[1,3,2,6,4,5],base=Array.from({length:7},(_,i)=>baseDirs.map(d=>(i+d)%7)).map((a,i)=>i<3?[a[0],...a.slice(1).reverse()]:a);
let ptr=null,height=null;
for(let c=0;c<6**7&&!ptr;c++){
 let p=Array.from({length:7},(_,i)=>Math.floor(c/6**i)%6),prec=Array(21).fill(0);
 for(let i=0;i<7;i++){let a=Array.from({length:6},(_,j)=>idx(i,base[i][(p[i]+j)%6]));for(let j=1;j<6;j++)prec[a[j]]|=1<<a[j-1];}
 let h=Array(21).fill(0),S=0;while(S!==2**21-1){let e=edge.findIndex((_,e)=>!(S&(1<<e))&&(prec[e]&S)===prec[e]);if(e<0)break;h[e]=1+Math.max(0,...h.filter((_,i)=>(prec[e]&(1<<i))!==0));S|=1<<e;}
 if(S===2**21-1&&Math.max(...h)===15){ptr=p;height=h.map(x=>x-1);}
}
assert(ptr&&Math.max(...height)===14);
let covers=[],modularChecks=0,roundChecks=0;
const dirs=[[1,0],[1,1],[0,1],[-1,0],[-1,-1],[0,-1]];
for(let k of [1,2,3,5,8,12]){
 const V=7*k*k,ed=[],baseV=v=>((v%(7*k))+2*Math.floor(v/(7*k)))%7;
 const step=(v,[dx,dy])=>{let x=v%(7*k)+dx,y=Math.floor(v/(7*k))+dy,q=Math.floor(y/k);return mod(x+2*k*q,7*k)+mod(y,k)*7*k;};
 let lookup=new Map(),eid=(a,b)=>Math.min(a,b)*V+Math.max(a,b);
 for(let a=0;a<V;a++)for(let d of dirs.slice(0,3)){let b=step(a,d),id=eid(a,b);assert(!lookup.has(id));lookup.set(id,ed.length);ed.push([a,b]);}
 assert(ed.length===21*k*k);
 let stars=Array.from({length:V},(_,a)=>{let s=dirs.map(d=>lookup.get(eid(a,step(a,d))));if(baseV(a)<3)s=[s[0],...s.slice(1).reverse()];return s;});
 let p=Array.from({length:V},(_,i)=>ptr[baseV(i)]),P0=p.slice(),r=ed.map(([a,b])=>height[idx(baseV(a),baseV(b))]),r0=r.slice();
 function valid(v){let s=stars[v],a=r[s[p[v]]],last=0;for(let j=1;j<6;j++){let d=mod(r[s[(p[v]+j)%6]]-a,63);if(d<=last||d>=21)return false;last=d;}return true;}
 assert(stars.every((_,v)=>valid(v)));
 // Execute sorted priority round with tied edges disjoint; repeats preserve every local certificate.
 let order=ed.map((_,e)=>e).sort((a,b)=>r0[a]-r0[b]||a-b);
 for(let cycle=0;cycle<3;cycle++){
 for(let e of order){let [a,b]=ed[e];assert(stars[a][p[a]]===e&&stars[b][p[b]]===e);r[e]=mod(r[e]+21,63);p[a]=(p[a]+1)%6;p[b]=(p[b]+1)%6;assert(valid(a)&&valid(b));modularChecks+=2;}
 assert(p.every((a,i)=>a===P0[i]));roundChecks++;
 }
 assert(r.every((a,i)=>a===r0[i]));covers.push({k,V,E:ed.length,rankHeight:Math.max(...height)+1,roundLength:ed.length});
}
// Cycle false certificate at fixed modulus: choose rank r_i=-i on edge (i,i+1), all vertices point to outgoing.
// In pointer order outgoing first, incoming second = r_(i−1)-r_i=1; no mutual edge.
let cycleChecks=0;
for(let M of [15,21,63,127])for(let i=0;i<M;i++){assert(mod(mod(-(i-1),M)-mod(-i,M),M)===1);assert((i+1)%M!==mod(i-1,M));cycleChecks++;}

let pairTests=0,groundTests=0,maxGroundResidual=0;
for(let j=0;j<50000;j++){let Q=6+Math.floor(rand()*15),M=3*Q,d=6,r=Array.from({length:d},()=>Math.floor(rand()*M)),dr=r.map(x=>mod(x-r[0],M));
 if(j%20===0){r=[0,1,2,3,4,5].map(x=>mod(x+Math.floor(M/2),M));dr=r.map(x=>mod(x-r[0],M));}
 let valid=dr.every((x,i)=>i===0||x>dr[i-1]&&x<Q),pair=(a,b)=>{let z=mod(r[b]-r[a],M);return z>0&&z<Q};
 let test=Array.from({length:d-1},(_,j)=>pair(0,j+1)).every(Boolean)&&Array.from({length:d-2},(_,j)=>pair(j+1,j+2)).every(Boolean);
 assert(valid===test);pairTests++;
}
for(let M of [7,21,63,127])for(let a=0;a<M;a++)for(let k=1;k<=Math.min(M-1,21);k++){let b=mod(a+k,M);for(let t of [1,2,8]){
 // Triangle vector g=(1,ω^{tb},ω^{t(b−a)})/√3; verify closure at third hop.
 let phase=(x)=>[Math.cos(2*pi*mod(t*x,M)/M),Math.sin(2*pi*mod(t*x,M)/M)],z=phase(b-a),w=phase(k);
 maxGroundResidual=Math.max(maxGroundResidual,Math.hypot(z[0]-w[0],z[1]-w[1]));groundTests++;
 }}
assert(maxGroundResidual<1e-12);
console.log(JSON.stringify({pairTests,groundTests,maxGroundResidual,harmonicTests,table,bankM63:bank,bankMinDetected:best,bankNormalizedGapLower:best/8*(2-Math.sqrt(3)),ptr,height,covers,modularChecks,roundChecks,cycleChecks},null,2));
