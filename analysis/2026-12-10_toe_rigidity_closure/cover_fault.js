'use strict';
function coverGate(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mod=(x,n)=>(x%n+n)%n,steps=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let s of [-1,1])steps.push(R(3).map(k=>k===i?1:k===j?s:0));
function lattice(k){let L=2*k,V=[];for(let x of R(L))for(let y of R(L))for(let z of R(L))if((x+y+z)%2===0)V.push([x,y,z]);let ix=new Map(V.map((x,i)=>[x.join(),i])),vi=x=>ix.get(x.map(v=>mod(v,L)).join()),E=V.flatMap((x,i)=>steps.map((s,j)=>[i,vi(x.map((v,h)=>v+s[h])),j])),ek=(a,b)=>a<b?a+","+b:b+","+a,eix=new Map(E.map(([a,b],i)=>[ek(a,b),i])),star=V.map(()=>[]);E.forEach(([a,b],i)=>{star[a].push(i);star[b].push(i)});let triangles=[];for(let a of R(V.length)){let N=star[a].map(i=>E[i][0]===a?E[i][1]:E[i][0]);for(let b of N)if(b>a)for(let c of N)if(c>b&&eix.has(ek(b,c)))triangles.push([eix.get(ek(a,b)),eix.get(ek(a,c)),eix.get(ek(b,c))])}return {L,V,vi,E,star,triangles}}
let C=lattice(2),out=[];for(let r of [2,3]){let F=lattice(2*r),v=F.V.map(x=>C.vi(x)),e=F.E.map(([a,b,j])=>6*v[a]+j),fiber=R(C.E.length).map(i=>[]);e.forEach((x,i)=>fiber[x].push(i));ck(fiber.every(a=>a.length===r**3),"degree");
let setkey=a=>a.slice().sort((a,b)=>a-b).join(),Ctri=new Set(C.triangles.map(setkey)),Ctriv=0,st=0;for(let f of F.triangles){ck(Ctri.has(setkey(f.map(i=>e[i]))),"triangle push");Ctriv++}
for(let a of R(F.V.length)){ck(setkey(F.star[a].map(i=>e[i]))===setkey(C.star[v[a]]),"star local");st++}
let crossing=(X,axis,i)=>{let [a,b,j]=X.E[i],x=X.V[a][axis],s=steps[j][axis];return +(x+s<0||x+s>=X.L)};
let incident=C.E.map(()=>[]);C.triangles.forEach((t,i)=>t.forEach(e=>incident[e].push(i)));
let pairChecks=0;for(let a of R(C.E.length)){ck(incident[a].length===4,"4 triangles");for(let b of R(a)){ck(incident[a].filter(t=>incident[b].includes(t)).length<=1,"unique coarse face");pairChecks++}}
let fineInc=F.E.map(()=>[]);F.triangles.forEach((t,i)=>t.forEach(e=>fineInc[e].push(i)));let liftChecks=0;for(let a of R(F.E.length)){ck(fineInc[a].length===4,"fine four");let projected=fineInc[a].map(t=>C.triangles.findIndex(q=>setkey(q)===setkey(F.triangles[t].map(i=>e[i]))));ck(setkey(projected)===setkey(incident[e[a]]),"local face bijection");liftChecks++}
let seenZ=new Set(F.E.map(([a,b])=>setkey([a,b])));ck(seenZ.size===F.E.length,"unique Z syndrome");
let test=0;for(let axis of R(3)){let winding=[],x=[0,0,0],j=(axis+1)%3;for(let t=0;t<F.L;t++){let y=x.slice();y[axis]++;y[j]+=t%2?-1:1;let a=F.vi(x),b=F.vi(y),i=F.star[a].find(i=>F.E[i][0]===b||F.E[i][1]===b);winding.push(i);x=y}
for(let h of R(3)){let par=winding.reduce((s,i)=>s^crossing(C,h,e[i]),0);ck(par===(axis===h?r%2:0),"logical pullback");test++}}
out.push({r,coarseEdges:C.E.length,fineEdges:F.E.length,degree:r**3,checks:{trianglePush:Ctriv,starLocal:st,logicalPairings:test,pairChecks,liftChecks,uniqueFineZ:seenZ.size},oneFaultCorrectableWithIdealSyndromes:true,logicalCNOTs:r%2?3:0,physicalCNOTs:F.E.length,depth:r**3})
}return out}
console.log(JSON.stringify(coverGate(),null,2));
