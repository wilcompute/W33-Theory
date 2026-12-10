"use strict";
const A=[11415553,14442498,1503236,3006472,6012944,10072096,11755584,15122560,6533376,15290880,8164352,14096384,7973,8559,17118,34236,68472,133589,265359,525883,1051766,2099145,4198290,8391395];
function verify(A){
const ck=(a,m)=>{if(!a)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n},I=n=>Array.from({length:n},(_,i)=>i),compose=(a,b)=>b.map(i=>a[i]),perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(b=>[x,...b])):[[]],mp=(x,g)=>g.reduce((a,j,i)=>a|((x>>i&1)<<j),0);
let P=A.slice(0,12).map(x=>x>>>12),Q=I(12).map(i=>P.reduce((s,x,j)=>s|((x>>i&1)<<j),0)),pair=R=>I(12).flatMap(i=>I(12).filter(j=>j>i&&pop(R[i]&R[j])===2).map(j=>[i,j])),pr=pair(P),pc=pair(Q);ck(pr.length===6&&pc.length===6,"pair");
let G=[];for(let sw=0;sw<2;sw++)for(let q of perms(I(6)))for(let m=0;m<64;m++){let g=Array(12),pairs=sw?pc:pr;for(let i=0;i<6;i++)for(let j=0;j<2;j++)g[pr[i][j]]=pairs[q[i]][j^(m>>i&1)];let h=Q.map(x=>(sw?P:Q).indexOf(mp(x,g)));if(h.every(x=>x>=0)){let z=sw?[...g.map(x=>x+12),...h]:[...g,...h.map(x=>x+12)];ck(A.every((x,i)=>mp(x,z)===A[z[i]]),"incidence");G.push(z)}}
let edges=[];for(let i=0;i<24;i++)for(let j=0;j<24;j++)if(A[i]>>j&1)edges.push(24*i+j);let orb=[];for(let e of edges){if(orb.some(o=>o.includes(e)))continue;let i=Math.floor(e/24),j=e%24;orb.push([...new Set(G.flatMap(g=>[24*g[i]+g[j],24*g[j]+g[i]]))])}
let trans=(pairs)=>{let g=I(12);for(let [i,j] of pairs){g[i-1]=j-1;g[j-1]=i-1}return g},gens=[trans([[5,10],[6,9],[7,12],[8,11]]),trans([[1,6],[2,5],[3,8],[4,7]]),trans([[5,9],[6,10],[7,11],[8,12]]),trans([[5,8],[6,7],[9,12],[10,11]])],T=[I(12)],seen=new Set([I(12).join()]);
for(let g of T)for(let h of gens){let v=compose(h,g),k=v.join();if(!seen.has(k)){seen.add(k);T.push(v)}}ck(T.length===96,"tomo group");
let pairOrbs=[];for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){let k=12*i+j;if(pairOrbs.some(a=>a.includes(k)))continue;let o=[...new Set(T.map(g=>12*Math.min(g[i],g[j])+Math.max(g[i],g[j])))];ck(96%o.length===0,"orbit");pairOrbs.push(o)}
let roots=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let s of [-1,1])for(let t of [-1,1])roots.push(I(4).map(k=>k===i?s:k===j?t:0));
let dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0),R=roots.map(x=>roots.reduce((s,y,i)=>s|((dot(x,y)===1?1:0)<<i),0)),F=roots.map(x=>roots.reduce((s,y,i)=>s|((dot(x,y)%2===0?1:0)<<i),0));
function rank(a){let p=Array(24).fill(0),r=0;for(let x of a)while(x){let i=31-Math.clz32(x);if(p[i])x^=p[i];else{p[i]=x;r++;break}}return r}
function code(a){let S=new Set([0]);for(let x of a)for(let y of [...S])S.add(x^y);let hist={};for(let x of S)hist[pop(x)]=(hist[pop(x)]||0)+1;return {rank:rank(a),hist,d:Math.min(...[...S].filter(Boolean).map(pop)),n:a.reduce((s,x)=>s+pop(x),0)}}
let W=[];for(let p of perms(I(4)))for(let m=0;m<16;m++)if(pop(m)%2===0)W.push(roots.map(x=>roots.findIndex(y=>y.every((z,i)=>z===x[p[i]]*((m>>i&1)?-1:1)))));
let r=0,s=R[0].toString(2).length-1,orbit=new Set(W.map(g=>24*g[r]+g[s]));ck(orbit.size===192,"regular D4");
let central=roots.map(x=>roots.findIndex(y=>dot(x,y)===-2));let rootPairs=roots.map((x,i)=>Math.min(i,central[i]));let distinct=[...new Set(rootPairs)];let proj= W.map(g=>distinct.map(i=>distinct.indexOf(rootPairs[g[i]])));let distinctProj=[...new Set(proj.map(g=>g.join()))];ck(distinctProj.length===96,"quotient");
let match=Array(12).fill(-1),conjugator=null;
let projG=distinctProj.map(s=>s.split(",").map(Number));let pairMap=(G)=>{let a=[];for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){let k=12*i+j;if(a.some(o=>o.includes(k)))continue;a.push([...new Set(G.map(g=>12*Math.min(g[i],g[j])+Math.max(g[i],g[j])))])}return a.map(o=>o.length).sort((a,b)=>a-b)};
return {P,Q,pr,pc,coordinateGroup:G.length,halfPreserving:G.filter(g=>g[0]<12).length,halfSwapping:G.filter(g=>g[0]>=12).length,fullGaugeGraphGroup:2*G.length,carrierOrbits:orb.map(o=>o.length),tomoPairOrbits:pairOrbs.map(o=>o.length),rootPairOrbits:pairMap(projG),D4:{roots:24,order:W.length,regularRootArcOrbit:orbit.size,centralQuotient:distinctProj.length,adjacencyCode:code(R),orthogonalFrameCode:code(F),adjacency:R,frames:F},group:G};
}
console.log(JSON.stringify(verify(A),null,2));
