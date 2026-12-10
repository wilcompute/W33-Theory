"use strict";
function verify(){
const I=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},pc=x=>{let n=0;while(x){x&=x-1;n++}return n},mod=x=>(x%3+3)%3;
let P=[];for(let k=1;k<81;k++){let x=I(4).map(i=>Math.floor(k/3**i)%3),j=x.findIndex(y=>y);if(x[j]===1)P.push(x)}let sp=(x,y)=>mod(x[0]*y[2]+x[1]*y[3]-x[2]*y[0]-x[3]*y[1]),lines=new Map();
for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(sp(P[i],P[j])===0){let a=I(40).filter(k=>I(3).some(s=>I(3).some(t=>(s||t)&&P[k].every((x,l)=>x===mod(s*P[i][l]+t*P[j][l])))));ck(a.length===4,"line");lines.set(a.join(),a)}
let L=[...lines.values()],C=L.flatMap((l,j)=>l.map(i=>[i,j])),N=C.length;ck(P.length===40&&L.length===40&&N===160,"GQ");
let adj=C.map(([i,j],v)=>C.flatMap(([a,b],w)=>w!==v&&i===a?[[w,0]]:w!==v&&j===b?[[w,1]]:[]));
let one=[0,1,2,3],s=[[1,0,3,2],[0,3,2,1]],comp=(a,b)=>b.map(x=>a[x]),W=[one],ix=new Map([[one.join(),0]]),length=[0];for(let p of W)for(let j=0;j<2;j++){let q=comp(p,s[j]);if(!ix.has(q.join())){ix.set(q.join(),W.length);length.push(length[W.indexOf(p)]+1);W.push(q)}}ck(W.length===8,"D8");let mul=W.map(p=>s.map(a=>ix.get(comp(p,a).join()))),v=Array(N).fill(-1),d=Array(N).fill(-1),q=[0];v[0]=0;d[0]=0;for(let a of q)for(let [b,t] of adj[a]){if(d[b]<0){d[b]=d[a]+1;v[b]=mul[v[a]][t];q.push(b)}else if(d[b]===d[a]+1)ck(v[b]===mul[v[a]][t],"reduced retraction")}
let count=I(8).map(i=>v.filter(j=>j===i).length),fold=[0,0],cross=[0,0],edges=0,tri=0,flat=0,triangleType={};for(let a of I(N))for(let [b,t] of adj[a])if(a<b){edges++;if(v[a]===v[b])fold[t]++;else{ck(mul[v[a]][t]===v[b],"edge");cross[t]++}}
for(let a=0;a<N;a++)for(let [b,t] of adj[a])if(a<b)for(let [c,u] of adj[b])if(b<c&&u===t&&adj[a].some(([j,k])=>j===c&&k===t)){tri++;let e=+(v[a]!==v[b])+ +(v[b]!==v[c])+ +(v[c]!==v[a]);ck(e%2===0,"flat");flat++;triangleType[e]=(triangleType[e]||0)+1}
let pe=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pe.push([i,j]);let tm=I(4).map(i=>pe.reduce((s,[a,b],j)=>a!==i&&b!==i?s|1<<j:s,0)),stars=I(4).map(i=>pe.reduce((s,[a,b],j)=>a===i||b===i?s|1<<j:s,0)),states=I(64).map(x=>({x,negative:pc(x),bad:tm.reduce((s,t)=>s+pc(x&t)%2,0)}));
let flatStates=states.filter(a=>!a.bad),hist={};for(let a of flatStates)hist[a.negative]=(hist[a.negative]||0)+1;
let classical=[];for(let K of [0,.1,.25,.49,.5,.51,1,2]){let E=states.map(a=>-K*(4-2*a.bad)+(6-2*a.negative)),min=Math.min(...E);classical.push({K,E:min,ground:states.filter((a,i)=>Math.abs(E[i]-min)<1e-9).map(a=>[a.negative,a.bad])})}
let comm=stars.every(x=>tm.every(y=>!(pc(x&y)%2))),rank=a=>{let p=Array(6).fill(0),r=0;for(let x of a)for(let i=5;i>=0;i--)if(x>>i&1){if(p[i])x^=p[i];else{p[i]=x;r++;break}}return r};ck(comm&&rank(tm)===3&&rank(stars)===3,"local CSS");
return {GQ:{points:P.length,lines:L.length,chambers:N,edges,weylDistanceFibers:count,weylLengths:length,fold,cross,triangles:tri,flatTriangles:flat,triangleType},panel:{edges:pe,triangleMasks:tm,starMasks:stars,flatStates:flatStates.length,flatNegativeHistogram:hist,nearestAllNegativeDistance:6-Math.max(...flatStates.map(x=>x.negative)),classical,cssRankX:rank(stars),cssRankZ:rank(tm),logicalQubits:0}};
}
console.log(JSON.stringify(verify(),null,2));
