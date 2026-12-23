'use strict';
const assert=require('node:assert/strict');
// doubled E8 roots; A2 simple roots e1-e2 and e2-e3
let roots=[];
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let a of [-2,2])for(let b of [-2,2]){let r=Array(8).fill(0);r[i]=a;r[j]=b;roots.push(r)}
for(let m=0;m<256;m++){let r=Array.from({length:8},(_,i)=>(m>>i)&1?-1:1);if(r.filter(x=>x<0).length%2===0)roots.push(r)}
let groups={};for(let r of roots){let a=(r[0]-r[1])/2,b=(r[1]-r[2])/2,k=[a,b].join(",");(groups[k]??=[]).push(r)}
assert(roots.length===240&&groups["0,0"].length===72);
let specs={},linear=[],cubic=[],charges=[];
for(let [k,rr] of Object.entries(groups))if(rr.length===27){
 let weights=rr.map(r=>[r[0]+r[1]+r[2],...r.slice(3)]),counts={};
 for(let w of weights){counts[w[0]]=(counts[w[0]]??0)+1}
 specs[k]=counts;
 for(let i=0;i<6;i++){linear.push(weights.reduce((s,w)=>s+w[i],0));for(let j=0;j<6;j++)for(let l=0;l<6;l++)cubic.push(weights.reduce((s,w)=>s+w[i]*w[j]*w[l],0))}
 if(counts[4]===1)charges.push(k.split(",").map(Number));
}
assert(linear.every(x=>x===0)&&cubic.every(x=>x===0));
let allowed=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)if([0,1].every(a=>charges[i][a]+charges[j][a]+charges[k][a]===0))allowed.push([i,j,k])
assert(allowed.length===6&&allowed.every(t=>new Set(t).size===3));
let anom={pureA:27*charges.reduce((s,r)=>s+r[0]**3,0),pureB:27*charges.reduce((s,r)=>s+r[1]**3,0),AAB:27*charges.reduce((s,r)=>s+r[0]**2*r[1],0),ABB:27*charges.reduce((s,r)=>s+r[0]*r[1]**2,0)};
assert(Math.abs(anom.AAB)===27&&Math.abs(anom.ABB)===27)
function masses2(r){let p=Math.sqrt(r[0]*r[1]*r[2]),x=Math.max(-1,Math.min(1,3*Math.sqrt(3)*p)),angle=Math.acos(x)/3;return [0,1,2].map(k=>4/3*Math.cos(angle-2*Math.PI*k/3)**2).sort((a,b)=>a-b)}
function f(r){return r<=0?0:r*r*(Math.log(r)-1.5)}
function V(r,k=1){return r.reduce((s,x)=>s+f(x+1),0)+k*(r[0]*r[1]+r[0]*r[2]+r[1]*r[2])-.125*masses2(r).reduce((s,x)=>s+f(x),0)}
let q=[.0012430162791942,.0576486540800339,.941108329640772],grid=[],cases=0;
for(let k of [.5,.75,1,1.25,1.5]){let E=Infinity,r0;for(let i=0;i<=500;i++)for(let j=i;j<=500-i;j++){let c=500-i-j;if(c<j)continue;let r=[i/500,j/500,c/500],m=masses2(r);assert(m[2]<=4*m[1]+1e-12);cases++;let v=V(r,k);if(v<E){E=v;r0=r}}grid.push({k,r:r0,E})}
let d=q.map(x=>2*Math.log(x+1)-.25*Math.log(x)-1),A=d[0]+d[2],B=d[2],D=d[1]+d[2],det=A*D-B*B,sens={};
for(let [k,g] of Object.entries({k:x=>-x,l:x=>-2*x*(Math.log(x)-1),t:x=>2*Math.log(x+1)})){let F1=g(q[0])-g(q[2]),F2=g(q[1])-g(q[2]),da=(-D*F1+B*F2)/det,db=(B*F1-A*F2)/det,dc=-da-db;sens[k]=(dc/q[2]-da/q[0])*(k==="l"?.125:1)}
console.log(JSON.stringify({rootGroups:Object.fromEntries(Object.entries(groups).map(([k,v])=>[k,v.length])),spin10:specs,charges,allowed,anom,linear:linear.length,cubic:cubic.length,nativeMultiplicityRatio:20/160,masses2:masses2(q),grid,cases,sens},null,2));

let famInv=[],prodInv=[];for(let i=0;i<3;i++)for(let j=i;j<3;j++)for(let k=j;k<3;k++){let full=true,prod=true;for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++){let t=[a,b,c],v=(t[i]+t[j]+t[k])%3;if(v)full=false;if((a+b+c)%3===0&&v)prod=false;}if(full)famInv.push([i,j,k]);if(prod)prodInv.push([i,j,k])}assert(famInv.length===3&&prodInv.length===4);console.log(JSON.stringify({independentPhases:famInv,determinantOnePhases:prodInv}));
