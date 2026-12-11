const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_exchange_phase_dynamics/exchange_topology.js","analysis/2026-12-11_toe_exchange_phase_dynamics/exchange_topology_results.json","analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json","analysis/2026-12-10_toe_projective_vacuum_defects/projective_lift_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},P=JSON.parse(d[2]).edgeToConjugatePair,g=JSON.parse(d[3]).outerPermutation,stars=R(57).map(i=>R(171).filter(j=>P[j].edge.split(",").includes(String(i)))),opp=stars.map(a=>a.map(i=>g[i])),inc=stars.map(a=>opp.map(b=>a.some(i=>b.includes(i)))),edges=[],ix=new Map();
for(let i of R(57))for(let j of R(57))if(inc[i][j]){ix.set(i+","+j,edges.length);edges.push([i,57+j])}
const face=(a,b,c,e)=>[ix.get(a+","+c),ix.get(b+","+c),ix.get(b+","+e),ix.get(a+","+e)],mask=w=>w.reduce((s,x)=>s|1n<<BigInt(x),0n),key=w=>w.slice().sort((a,b)=>a-b).join(),pop=x=>{let n=0;while(x){x&=x-1n;n++}return n};
let native=R(171).map(k=>face(...R(57).filter(i=>stars[i].includes(k)),...R(57).filter(i=>opp[i].includes(k)))),ns=new Set(native.map(key)),extra=[];for(let i of R(57))for(let j of R(i)){let L=R(57).filter(k=>inc[i][k]&&inc[j][k]);for(let a of R(L.length))for(let b of R(a)){let w=face(i,j,L[a],L[b]);if(!ns.has(key(w)))extra.push(w)}}
let chosen=JSON.parse(d[1]).minimalSimplyConnected.chosen,chosenSet=new Set(chosen),base=native.concat(chosen.map(i=>extra[i])).map(mask),full=native.concat(extra).map(mask),Fset=new Set(full),tri=0; // exact all pairs of faces whose XOR is another face via shared pair of edges
let bins=new Map();for(let [i,w] of native.concat(extra).entries())for(let a of R(4))for(let b of R(a)){let k=[w[a],w[b]].sort((x,y)=>x-y).join();if(!bins.has(k))bins.set(k,[]);bins.get(k).push(i)}
for(let a of bins.values())for(let i of R(a.length))for(let j of R(i))if(Fset.has(full[a[i]]^full[a[j]]))tri++;ck(tri%3===0,"triples");tri/=3;
let B=new Map();for(let [i,w] of base.entries()){let x=w,y=1n<<BigInt(i);while(x){let k=x.toString(2).length-1;if(B.has(k)){let [u,v]=B.get(k);x^=u;y^=v}else{B.set(k,[x,y]);break}}ck(x,"basis")}
let residual=extra.map((w,i)=>({i,w:mask(w)})).filter(x=>!chosenSet.has(x.i)).map(({i,w})=>{let y=0n;while(w){let k=w.toString(2).length-1,[a,b]=B.get(k);w^=a;y^=b}return {i,y,wt:pop(y)}}).sort((a,b)=>a.wt-b.wt||a.i-b.i);
let histogram={};for(let r of residual)histogram[r.wt]=(histogram[r.wt]||0)+1;
// Enumerate all weight-four cycles. Each contains a pair sharing at least one edge.
let eb=R(684).map(()=>[]);for(let [i,w] of native.concat(extra).entries())for(let e of w)eb[e].push(i);
let pairSeen=new Set(),byXor=new Map();for(let a of eb)for(let i of R(a.length))for(let j of R(i)){let b=Math.min(a[i],a[j]),c=Math.max(a[i],a[j]),k=b*2736+c;if(pairSeen.has(k))continue;pairSeen.add(k);let x=full[b]^full[c];if(!byXor.has(x))byXor.set(x,[]);byXor.get(x).push([b,c])}
let four=new Set();for(let a of byXor.values())for(let i of R(a.length))for(let j of R(i)){let b=a[i].concat(a[j]).sort((x,y)=>x-y);ck(new Set(b).size===4,"four distinct");four.add(b.join())}
let subset=residual.slice(0,16),cycles=subset.map(({y},i)=>y|(1n<<BigInt(571+i))),max=0,best=0;for(let i of R(571)){let n=cycles.filter(x=>x>>BigInt(i)&1n).length;if(n>max){max=n;best=i}}
let A=Array(588).fill(0),B0=Array(588).fill(0),B1=Array(588).fill(0),x=0n,prev=0,w0=1n<<BigInt(best),w1=1n<<571n;
for(let j=0;j<65536;j++){let g=j^(j>>1);if(j)x^=cycles[31-Math.clz32(g^prev)];prev=g;A[pop(x)]++;B0[pop(x^w0)]++;B1[pop(x^w1)]++}
const evalp=(A,t)=>A.reduce((s,x,i)=>s+x*t**i,0);
let thermo=[.1,.3,.5,1,2].map(K=>{let t=Math.tanh(K),a=evalp(A,t);return {K,independent:t,correlatedBase:evalp(B0,t)/a,dependentFace:evalp(B1,t)/a}});
return {fullWeightEnumeratorPrefix:[1,0,0,tri,four.size],overlappingPairs:pairSeen.size,correlatedBaseIndex:best,cycleBasisIncidence:max,correlatedCosetEnumerator:B0.map((n,w)=>[w,n]).filter(x=>x[1]),extraCosetEnumerator:B1.map((n,w)=>[w,n]).filter(x=>x[1]),thermo};}

const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
