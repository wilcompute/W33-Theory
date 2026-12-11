const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_radical_gauge_optics/radical_incidence_results.json","analysis/2026-12-11_toe_radical_gauge_optics/radical_hypergraph_results.json","analysis/2026-12-11_toe_collective_curvature/radical_processor_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mul=(a,b)=>{let z=(b&1?a:0)^(b&2?a<<1:0);return z&4?z^7:z},sq=x=>mul(x,x),N=d[0].radicals.map(b=>b.map(x=>R(18).map(i=>Number(BigInt("0x"+x)>>BigInt(2*i)&3n)))),M=d[2].groupLiftMatrices,pack=v=>v.reduce((s,x,i)=>s|(BigInt(x)<<BigInt(2*i)),0n).toString(16),apply=(M,v)=>R(18).map(j=>v.reduce((s,x,k)=>s^mul(x,M[k][j]),0));
function add(P,v,c){v=v.slice();c=c.slice();for(let j of R(v.length))if(v[j]){if(P[j]){let a=v[j];for(let k=j;k<v.length;k++)v[k]^=mul(a,P[j].v[k]);for(let k of R(c.length))c[k]^=mul(a,P[j].c[k])}else{let a=sq(v[j]);for(let k=j;k<v.length;k++)v[k]=mul(a,v[k]);P[j]={v,c:c.map(x=>mul(a,x))};return null}}return c}
function kernel(t){let P=Array(18).fill(null),K=[];t.flatMap(i=>N[i]).forEach((v,i)=>{let c=add(P,v,R(12).map(j=>Number(i===j)));if(c)K.push(c)});return K}
const span=(b,n)=>{let A=[];for(let i=0;i<4**b.length;i++){let v=R(n).map(j=>b.reduce((s,r,k)=>s^mul(i>>(2*k)&3,r[j]),0));A.push(v)}return A},vec=(a,c)=>R(18).map(j=>c.reduce((s,x,i)=>s^mul(x,N[a][i][j]),0));
let root={9:[],10:[],11:[]};for(let i=1;i<171;i++)for(let j=i+1;j<171;j++){let t=[0,i,j],K=kernel(t),r=12-K.length;if(r<12)root[r].push({t,K})}
let out={};for(let r of [9,10,11]){let L=root[r].map(({t,K})=>{let S=span(K.map(v=>v.slice(0,4)),4);return {t,subspace:S.map(pack).sort(),basis:K.map(v=>v.slice(0,4))}}),pointMult={},pairInter={},distinct=new Set(L.map(x=>x.subspace.join())).size;
let points=new Map();for(let x of L)for(let s of x.subspace){if(s==="0")continue;let v=R(4).map(i=>Number(BigInt("0x"+s)>>BigInt(2*i)&3n)),a=sq(v.find(Boolean)),k=pack(v.map(x=>mul(a,x)));if(!points.has(k))points.set(k,new Set());points.get(k).add(x.t.join())}
for(let s of points.values())pointMult[s.size]=(pointMult[s.size]||0)+1;
for(let i of R(L.length))for(let j of R(i)){let s=L[i].subspace.filter(x=>L[j].subspace.includes(x)).length,k=Math.round(Math.log(s)/Math.log(4));ck(s===4**k,"intersection");pairInter[k]=(pairInter[k]||0)+1}
out[r]={rootIncidence:L.length,distinctPayloadSubspaces:distinct,projectivePointMultiplicity:pointMult,pairIntersectionDimensions:pairInter,rootSubspaces:L.map(x=>({triple:x.t,basis:x.basis.map(pack)}))}}
let mixed={};for(let a of root[9])for(let b of root[10]){let A=new Set(span(a.K.map(v=>v.slice(0,4)),4).map(pack)),n=span(b.K.map(v=>v.slice(0,4)),4).filter(v=>A.has(pack(v))).length,k=Math.round(Math.log(n)/Math.log(4));mixed[k]=(mixed[k]||0)+1}
let stabilizerActions={};for(let r of [9,10]){let {t,K}=root[r][0],A=span(K,12),payload=A.map(v=>t.map((a,i)=>vec(a,v.slice(4*i,4*i+4)))),key=w=>w.map(pack).join(),idx=new Map(payload.map((w,i)=>[key(w),i]));let perms=t.map(a=>payload.map(w=>{let z=w.map(v=>apply(M[a],v)),out=R(3).map(()=>null);for(let i of R(3)){let v=z[i];if(v.every(x=>!x)){// zero payload only occurs for all-zero relation, as projections injective
return 0}
let hits=t.map((b,j)=>({j,yes:span(N[b],18).some(x=>pack(x)===pack(v))})).filter(x=>x.yes);ck(hits.length===1,"address");out[hits[0].j]=v}let j=idx.get(key(out));ck(j!==undefined,"dependency action");return j}));let fixed=perms.map(p=>p.filter((j,i)=>i===j).length),G=[R(A.length)],seen=new Set([G[0].join()]);for(let g of G)for(let p of perms){let z=g.map(x=>p[x]),k=z.join();if(!seen.has(k)){seen.add(k);G.push(z)}}stabilizerActions[r]={triple:t,dependencyDimension:K.length,dependencyStates:A.length,generatorFixedStates:fixed,imageOrder:G.length};
}
return {rootPayloadGeometry:out,rank9Rank10Intersection:mixed,dependencyActions:stabilizerActions};
}
console.log(JSON.stringify(verify(paths.map(p=>JSON.parse(fs.readFileSync(path.join(__dirname,'../..',p),'utf8')))),null,2));
