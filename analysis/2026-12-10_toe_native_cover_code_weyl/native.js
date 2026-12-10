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
return {pointOrder:G.length,translationGenerators:cov,axes,shortWords:[...translations].filter(([t,w])=>t.split(",").map(Number).some(x=>x!==0)).sort((a,b)=>a[1].length-b[1].length).slice(0,24),finite}
}
console.log(JSON.stringify(verify(),null,2));
