'use strict';
function closure(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mod=(x,n)=>(x%n+n)%n,steps=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let a of [-1,1])for(let b of [-1,1])steps.push(R(3).map(k=>k===i?a:k===j?b:0));
let out=[];for(let k of [2,3,4,6]){let L=2*k,V=[];for(let x of R(L))for(let y of R(L))for(let z of R(L))if((x+y+z)%2===0)V.push([x,y,z]);let ix=new Map(V.map((x,i)=>[x.join(),i])),v=x=>ix.get(x.map(y=>mod(y,L)).join()),nb=V.map(x=>steps.map(s=>v(x.map((a,i)=>a+s[i])))),S=nb.map(a=>new Set(a)),tri=0,sq=0,wind4=0,wordCount={};
for(let i of R(V.length))for(let j of nb[i])if(j>i)for(let h of nb[j])if(h>i&&h!==j){if(S[h].has(i)&&h>j)tri++;for(let a of nb[h])if(a>j&&a!==h&&S[a].has(i)){sq++;let q=[i,j,h,a,i],delta=R(3).map(z=>q.slice(1).reduce((s,x,t)=>{let d=V[x][z]-V[q[t]][z];if(d>L/2)d-=L;if(d< -L/2)d+=L;return s+d},0));ck(delta.every(x=>x%L===0),"lift");if(delta.some(x=>x/L%2!==0))wind4++}}
ck(tri===32*k**3,"triangles");let E=24*k**3,F=32*k**3,rank=20*k**3-2;
out.push({k,V:V.length,primalEdges:E,dualLinks:F,dualSquareRank:rank,fluxFiberDimension:F-rank,fluxFiberAfterGauge:3,lowTempPolynomial:{0:1,1:0,2:0,3:tri,4:sq-wind4},allSimpleSquares:sq,windingSquaresRemoved:wind4})}
return out}
console.log(JSON.stringify(closure(),null,2));
