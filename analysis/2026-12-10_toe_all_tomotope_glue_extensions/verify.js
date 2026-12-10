"use strict";
const SB=[7973,8559,117786,1884576,10748325,4653488],G=[11415553,14442498,1503236,3006472,6012944,10072096,11755584,15122560,6533376,15290880,8164352,14096384,7973,8559,17118,34236,68472,133589,265359,525883,1051766,2099145,4198290,8391395];
function verify(SB,G){
const I=n=>Array.from({length:n},(_,i)=>i),pc=x=>{let n=0;while(x){x&=x-1;n++}return n},dot=(a,b)=>pc(a&b)&1,ck=(x,m)=>{if(!x)throw Error(m)},words=A=>{let W=[0];for(let x of A)W.push(...W.map(y=>y^x));return W};
let S=words(SB),piv=new Map();for(let x of SB){while(x){let k=31-Math.clz32(x);if(piv.has(k))x^=piv.get(k);else{piv.set(k,x);break}}}
let keys=[...piv.keys()].sort((a,b)=>b-a),red=x=>{for(let k of keys)if(x>>k&1)x^=piv.get(k);return x},free=I(24).filter(i=>!piv.has(i)),D=[];
for(let k=0;k<1<<18;k++){let x=free.reduce((s,i,j)=>s|((k>>j&1)<<i),0);if(SB.every(y=>!dot(x,y)))D.push(x)}
ck(D.length===4096,"disc");let e=[],span=new Set([0]);for(let x of G){x=red(x);if(!span.has(x)){e.push(x);span=new Set(words(e))}}ck(e.length===6,"E");
let f=[];for(let i=0;i<6;i++){let x=D.find(y=>e.every((z,j)=>dot(y,z)===+(i===j)));for(let j=0;j<i;j++)if(dot(x,f[j]))x^=e[j];if(pc(x)%4===2)x^=e[i];ck(pc(x)%4===0&&f.every(y=>!dot(x,y)),"F");f.push(x)}
let Dmap=words([...e,...f]);ck(new Set(Dmap).size===4096,"coordinates");let weights=Dmap.map(x=>S.reduce((n,s)=>n+ +(pc(x^s)===4),0));
let subs=[];function make(rows,p){subs.push(rows.slice());for(let k=p;k<6;k++){let allow=I(k).filter(i=>!rows.some(x=>(31-Math.clz32(x))===i));for(let v=0;v<1<<allow.length;v++){let x=1<<k;allow.forEach((i,j)=>{if(v>>j&1)x|=1<<i});make([...rows,x],k+1)}}}make([],0); // lower triangular echelon, earlier pivots zero, but earlier rows have no later pivot by construction
let hist={},dimHist={},good=0,total=0,goodByDim={},sample=[];
for(let A of subs){let k=A.length,W=I(64).filter(x=>A.every(y=>!dot(x,y))),duals=A.map((_,i)=>I(64).find(x=>A.every((y,j)=>dot(x,y)===+(i===j)))),edges=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)edges.push([i,j]);let base=words(A),fw=W.map(x=>x<<6);
for(let m=0;m<2**edges.length;m++){let F=Array(k).fill(0);for(let b=0;b<edges.length;b++)if(m>>b&1){let [i,j]=edges[b];F[i]^=duals[j];F[j]^=duals[i]}let V=words(A.map((x,i)=>x|(F[i]<<6)));let n=0;for(let x of V)for(let y of fw)n+=weights[x^y];hist[n]=(hist[n]||0)+1;dimHist[k]=(dimHist[k]||0)+1;total++;if(n===0){good++;goodByDim[k]=(goodByDim[k]||0)+1;if(sample.length<5)sample.push([...A,...F])}}}
ck(total===151470,"total");return {subspaces:subs.length,total,weight4Histogram:hist,byProjectionDimension:dimHist,golayExtensions:good,golayByProjectionDimension:goodByDim,knownCoordinateOrbitSize:1572864/1536,allGolayExtensionsOneOrbit:good===1572864/1536,hyperbolicBasis:{e,f},sample};
}
console.log(JSON.stringify(verify(SB,G),null,2));
