"use strict";
function verify(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},one=[1,2,3,0,0,0],rho=[[-2,-1,3,1,1,0],[1,3,2,0,0,0],[2,1,3,0,0,0],[1,2,-3,0,0,0]],key=a=>a.flat().join(","),mod=(x,n)=>(x%n+n)%n;
function comp(a,b){return R(3).map(i=>Math.sign(a[i])*b[Math.abs(a[i])-1]).concat(R(3).map(i=>a[i+3]+Math.sign(a[i])*b[Math.abs(a[i])-1+3]))}
function mul(a,b){return [comp(a[0],b[a[2]]),comp(a[1],b[1^a[2]]),a[2]^b[2]]} // tuple acts by right multiplying g with component chosen by incoming type; composition word order
const id=[one,one,0],gen=[[rho[0],rho[0],0],[rho[1],rho[1],0],[rho[2],rho[3],0],[one,one,1]],lin=a=>key([a[0].slice(0,3),a[1].slice(0,3),a[2]]),reduce=(a,L)=>[a[0].slice(0,3).concat(a[0].slice(3).map(x=>mod(x,L))),a[1].slice(0,3).concat(a[1].slice(3).map(x=>mod(x,L))),a[2]];
function enumerate(L){let G=[id],map=new Map([[key(id),0]]);for(let a of G)for(let b of gen){let c=reduce(mul(a,b),L),k=key(c);if(!map.has(k)){map.set(k,G.length);G.push(c)}}return G.length}
let G=[id],W=[""],ix=new Map([[lin(id),0]]);for(let i=0;i<G.length;i++)for(let j=0;j<4;j++){let c=mul(G[i],gen[j]),k=lin(c);if(!ix.has(k)){ix.set(k,G.length);G.push(c);W.push(W[i]+j)}}
let translations=new Map(),rev=w=>[...w].reverse().join(""),evalw=w=>[...w].reduce((a,j)=>mul(a,gen[+j]),id);
for(let i=0;i<G.length;i++)for(let j=0;j<4;j++){let b=mul(G[i],gen[j]),h=ix.get(lin(b)),w=W[i]+j+rev(W[h]),c=evalw(w);ck(lin(c)===lin(id),"kernel");let t=c[0].slice(3).concat(c[1].slice(3));if(!translations.has(key(t))||translations.get(key(t)).length>w.length)translations.set(key(t),w)}
let axes=[];for(let j=0;j<6;j++){let t=R(6).map(i=>i===j?2:0),w=translations.get(key(t));if(w===undefined){let neg=t.map(x=>-x);if(translations.has(key(neg)))w=rev(translations.get(key(neg)))}axes.push(w??null)}
let cov=translations.size,finite=[2].map(L=>({L,order:enumerate(L)})); // L4 2.36M? 36864*64=2.36M -> avoid
return {pointOrder:G.length,translationGenerators:cov,axes,allTranslations:[...translations],shortWords:[...translations].filter(([t,w])=>t.split(",").map(Number).some(x=>x!==0)).sort((a,b)=>a[1].length-b[1].length).slice(0,24),finite}
}

function complete(d){
const ck=(x,m)=>{if(!x)throw Error(m)},R=n=>Array.from({length:n},(_,i)=>i),rev=w=>[...w].reverse().join(""),one=[1,2,3,0,0,0],rho=[[-2,-1,3,1,1,0],[1,3,2,0,0,0],[2,1,3,0,0,0],[1,2,-3,0,0,0]];
function comp(a,b){return R(3).map(i=>Math.sign(a[i])*b[Math.abs(a[i])-1]).concat(R(3).map(i=>a[i+3]+Math.sign(a[i])*b[Math.abs(a[i])-1+3]))}
const gen=[[rho[0],rho[0],0],[rho[1],rho[1],0],[rho[2],rho[3],0],[one,one,1]],id=[one,one,0],mul=(a,b)=>[comp(a[0],b[a[2]]),comp(a[1],b[1^a[2]]),a[2]^b[2]],ev=w=>[...w].reduce((a,j)=>mul(a,gen[+j]),id),vec=w=>{let a=ev(w);ck(a[2]===0&&a.slice(0,2).every(x=>x.slice(0,3).join()==="1,2,3"),"translation");return a[0].slice(3).concat(a[1].slice(3))};
let axes=d.axes.slice();axes[2]="1"+axes[1]+"1";axes[5]="1"+axes[4]+"1";axes.forEach((w,i)=>ck(vec(w).every((v,j)=>v===2*Number(i===j)),"axis"));
const tr=d.allTranslations.map(([s,w])=>[s.split(",").map(Number),w]);let span=new Map([[0,""]]);for(let [v,w] of tr){ck((v[0]+v[1]+v[2])%2===0&&(v[3]+v[4]+v[5])%2===0,"D3 parity");let m=v.reduce((s,x,i)=>s|((x&1)<<i),0);if(!span.has(m))for(let [a,b] of [...span])span.set(a^m,b+w)}ck(span.size===16,"residue span");
let primitive=[];for(let block=0;block<2;block++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let target=R(6).map(k=>Number(k===3*block+i||k===3*block+j)),w=span.get(target.reduce((s,x,i)=>s|(x<<i),0)),v=vec(w);for(let h=0;h<6;h++){let delta=(target[h]-v[h])/2;w+=(delta<0?rev(axes[h]):axes[h]).repeat(Math.abs(delta))}ck(vec(w).join()===target.join(),"primitive");primitive.push({target,word:w,length:w.length})}
return {pointOrder:d.pointOrder,residueKernel:span.size,axisWords:axes,primitive,finiteOrderFormula:"36864*k^6",split:"D3^2 semidirect ((B3 x_det B3) semidirect C2)"}
}
console.log(JSON.stringify(complete(verify()),null,2));
