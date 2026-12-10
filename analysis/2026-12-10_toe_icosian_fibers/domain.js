'use strict';
function domain(){
const ck=(x,m)=>{if(!x)throw Error(m)},R=n=>Array.from({length:n},(_,i)=>i);
let phase=[[[0,0],[0,1],[0,2],[0,3]],[[0,1],[0,0],[1,3],[3,2]],[[0,2],[3,3],[0,0],[1,1]],[[0,3],[1,2],[3,1],[0,0]]],mul=(a,b)=>{let x=phase[a[1]][b[1]],y=phase[a[2]][b[2]];return [(a[0]+b[0]+x[0]+y[0])%4,x[1],y[1]]};
let G=[[0,1,1],[0,1,2],[0,1,3],[0,2,0],[0,3,0]];for(let i=0;i<5;i++)for(let j=0;j<5;j++){let a=mul(G[i],G[j]),b=mul(G[j],G[i]);ck(i===j?a.join()==="0,0,0":a[1]===b[1]&&a[2]===b[2]&&(a[0]-b[0]+4)%4===2,"Clifford")}
let P=mul([1,0,0],mul(G[4],G[3]));ck(P.join()==="0,1,0","boundary");
let phases=[-9,-7,-5,-3,-1,1].map(m=>{let idx=0,nodes=[];for(let q of R(16)){let n=R(4).filter(j=>q>>j&1).length,M=m+2*n;if(M<0)idx+=(-1)**n;nodes.push({n,M})}return {m,degreeConvention:idx,negativeMassCorners:nodes.filter(x=>x.M<0).length}});
let tests=[];for(let p of [[0,0,0],[.1,.2,.3],[.4,.4,.4],[.8,.1,.1],[1.2,.2,0],[Math.PI,0,0]]){let M=p.reduce((s,x)=>s+1-Math.cos(x),0),e=Math.sqrt(p.reduce((s,x)=>s+Math.sin(x)**2,0));let z={p,M,energy:e,normalizable:M<1};if(z.normalizable){for(let L of [8,16,32]){let v=R(L).map(n=>M**n),norm=Math.sqrt(v.reduce((s,x)=>s+x*x,0)),res=Math.abs(M*v[L-1]/norm);ck(v.slice(0,-1).every((x,i)=>Math.abs(M*x-v[i+1])<1e-12),"recursion");(z.slabResiduals??=[]).push({L,res})}}tests.push(z)}
let corners=R(8).map(q=>({q,M:2*R(3).filter(j=>q>>j&1).length}));ck(corners.filter(c=>c.M<1).length===1,"single Weyl");
let lowerBoundChecks=0;for(let i of R(8))for(let j of R(8))for(let k of R(8))for(let l of R(8)){let x=[i,j,k,l].map(a=>a*Math.PI/7),a=x.map(t=>1-Math.cos(t)),E=x.reduce((s,t)=>s+Math.sin(t)**2,0)+(a.reduce((s,t)=>s+t,0)-1)**2,b=1;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)b+=2*a[i]*a[j];ck(Math.abs(E-b)<1e-11&&E>=1-1e-11,"bulk gap");lowerBoundChecks++}
return {gammaPaulis:G,boundaryProjectorPauli:P,phases,tests,corners,lowerBoundChecks,bulkGap:1,selectedBoundaryConeCount:1}
}
console.log(JSON.stringify(domain(),null,2));
