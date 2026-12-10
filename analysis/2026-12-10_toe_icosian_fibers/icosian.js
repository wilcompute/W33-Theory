'use strict';
function bridge(){
const ck=(x,m)=>{if(!x)throw Error(m)},R=n=>Array.from({length:n},(_,i)=>i);
return [11,19].map(p=>{
const mod=x=>(x%p+p)%p, mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(mod),id=[1,0,0,1],key=a=>a.join(),neg=a=>a.map(x=>mod(-x)),canon=a=>{let i=a.find(x=>x);return i<=p/2?a:neg(a)},phi=R(p).find(x=>mod(x*x-x-1)===0),x=[0,p-1,1,0];
let y;for(let a of R(p))for(let b of R(p)){let c=mod(b-phi),d=mod(1-a);if(mod(a*d-b*c)===1&&!y)y=[a,b,c,d]}ck(y,"y");
function grp(gen,projective=false){let A=[id],seen=new Set([key(id)]);for(let a of A)for(let b of gen){let c=mul(a,b);if(projective)c=canon(c);let k=key(c);if(!seen.has(k)){seen.add(k);A.push(c)}}return A}
let H=grp([x,y]);ck(H.length===120,"binary");let G=grp([[1,1,0,1],x],true),A=grp([x,y],true);ck(A.length===60&&G.length===p*(p*p-1)/2,"PSL");
let cos=[],lab=new Map();for(let g of G)if(!lab.has(key(g))){let a=cos.length;cos.push(g);for(let h of A)lab.set(key(canon(mul(g,h))),a)}
let actions=A.map(h=>cos.map(g=>lab.get(key(canon(mul(h,g))))));
let orbits=[],seen=new Set();for(let i of R(cos.length))if(!seen.has(i)){let o=[...new Set(actions.map(a=>a[i]))];o.forEach(i=>seen.add(i));orbits.push(o)}
const o=orbits.find(o=>o.length===(p===11?10:6));ck(o,"graph orbital");
let graph=cos.map(g=>o.map(i=>lab.get(key(canon(mul(g,cos[i]))))));ck(graph.every((a,i)=>a.every(j=>graph[j].includes(i))),"undirected");
let distances=graph.map((_,i)=>{let d=Array(cos.length).fill(-1),Q=[i];d[i]=0;for(let j of Q)for(let h of graph[j])if(d[h]<0){d[h]=d[j]+1;Q.push(h)}return d});let array=[];for(let h=0;h<=Math.max(...distances[0]);h++){let vals=new Set();for(let i of R(cos.length))for(let j of R(cos.length))if(distances[i][j]===h)vals.add([h?graph[j].filter(k=>distances[i][k]===h-1).length:0,graph[j].filter(k=>distances[i][k]===h).length,graph[j].filter(k=>distances[i][k]===h+1).length].join());array.push([...vals])}
let classes=[];for(let t of R(p)){let n=H.filter(h=>mod(h[0]+h[3])===t).length;if(n)classes.push([t,n])}
return {p,phi,x,y,binaryOrder:H.length,projectiveOrder:A.length,ambientOrder:G.length,cosets:cos.length,subdegrees:orbits.map(o=>o.length).sort((a,b)=>a-b),distanceLayers:R(array.length).map(h=>distances[0].filter(x=>x===h).length),intersectionNumbers:array,traceCensus:classes,graph}
})
}
console.log(JSON.stringify(bridge(),null,2));
