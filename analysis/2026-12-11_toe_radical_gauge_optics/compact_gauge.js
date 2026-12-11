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
let subset=residual.slice(0,16),cycles=subset.map(({y},i)=>y|(1n<<BigInt(571+i))),A=Array(588).fill(0),coset=Array(588).fill(0),x=0n,previous=0,wilson=1n<<BigInt(base.length-1);
for(let j=0;j<65536;j++){let gray=j^(j>>1);if(j){let bit=31-Math.clz32(gray^previous);x^=cycles[bit]}A[pop(x)]++;coset[pop(x^wilson)]++;previous=gray}ck(A.reduce((s,x)=>s+x,0)===65536,"enumerator");
const evalp=(A,t)=>A.reduce((s,x,i)=>s+x*t**i,0),thermo=[.1,.3,.5,1,2].map(K=>{let t=Math.tanh(K),w=evalp(A,t);return {K,logZBase:571*Math.log(2)+571*Math.log(Math.cosh(K)),logZExtended:571*Math.log(2)+587*Math.log(Math.cosh(K))+Math.log(w),WilsonLastBaseFace:evalp(coset,t)/w}});
return {fullWeightEnumeratorPrefix:[1,0,0,tri],residualBasisWeights:histogram,selectedExtraIndices:subset.map(x=>x.i),cycleEnumerator:A.map((n,w)=>[w,n]).filter(x=>x[1]),wilsonCosetEnumerator:coset.map((n,w)=>[w,n]).filter(x=>x[1]),thermo};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
