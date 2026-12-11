const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_radical_gauge_optics/radical_incidence_results.json","analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json","analysis/2026-12-10_toe_orientation_quantum/geometry_results.json","analysis/2026-12-10_toe_projective_vacuum_defects/projective_lift_results.json","analysis/2026-12-11_toe_exchange_phase_dynamics/quaternary_cubic_results.json","analysis/2026-12-10_toe_hidden_graph_recoupling/quadratic_pencil_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},D=JSON.parse(d[0]),P=JSON.parse(d[1]),C=JSON.parse(d[4]),Q=JSON.parse(d[5]),E=P.edgeToConjugatePair.map(x=>BigInt("0x"+x.vector)),G=JSON.parse(d[2]).cohomology_symmetry.find(x=>x.label==="57").generators.map(g=>g.map(x=>BigInt("0x"+x))).concat([JSON.parse(d[3]).outerOn56.map(x=>BigInt("0x"+x))]),mul=(a,b)=>{let z=(b&1?a:0)^(b&2?a<<1:0);return z&4?z^7:z},sq=x=>mul(x,x),unpack=x=>R(18).map(i=>Number(BigInt("0x"+x)>>BigInt(2*i)&3n)),N=D.radicals.map(b=>b.map(unpack));
function add(P,v){v=v.slice();for(let j of R(18))if(v[j]){if(P[j]){let a=v[j];for(let k=j;k<18;k++)v[k]^=mul(a,P[j][k])}else{let a=sq(v[j]);for(let k=j;k<18;k++)v[k]=mul(a,v[k]);P[j]=v;return 1}}return 0}
const p=N0=>{let P=Array(18).fill(null);N0.forEach(v=>add(P,v));return P},rank=P=>P.filter(Boolean).length;
let P0=p(N[0]),hist={},witnesses=[],total=0;for(let i=1;i<171;i++){let A=P0.slice();N[i].forEach(v=>add(A,v));ck(rank(A)===8,"pair");for(let j=i+1;j<171;j++){let B=A.slice();N[j].forEach(v=>add(B,v));let r=rank(B);hist[r]=(hist[r]||0)+1;if(r<12&&witnesses.length<50)witnesses.push([0,i,j,r]);total++}}
let all=p(N.flat());const bit=(x,i)=>Number(x>>BigInt(i)&1n),col=(A,x)=>A.reduce((s,v,i)=>bit(x,i)?s^v:s,0n),basis=C.basisF4.flat().concat(Q.basis20).map(x=>BigInt("0x"+x)),piv=new Map();for(let [i,b] of basis.entries()){let x=b,y=1n<<BigInt(i);while(x){let k=x.toString(2).length-1;if(piv.has(k)){let [a,c]=piv.get(k);x^=a;y^=c}else{piv.set(k,[x,y]);break}}ck(x,"basis")}
function coords(x){let y=0n;while(x){let k=x.toString(2).length-1,[a,b]=piv.get(k);x^=a;y^=b}return y}
let ix=new Map(E.map((x,i)=>[x,i])),checks=0,permG=[],conjugateChoice=[];
for(let g of G){let perm=E.map(x=>ix.get(col(g,x)));ck(new Set(perm).size===171&&!perm.includes(undefined),"permutation");permG.push(perm);
let U=R(18).map(i=>{let x=coords(col(g,basis[2*i])),y=coords(col(g,basis[2*i+1]));ck((x>>36n)===0n&&(y>>36n)===0n,"preserve sector");let a=R(18).map(j=>Number(x>>BigInt(2*j)&3n)),b=R(18).map(j=>Number(y>>BigInt(2*j)&3n));ck(a.every((v,j)=>mul(v,2)===b[j]),"F4 linear");return a});
function check(conj){for(let i of R(171)){let B=p(N[perm[i]]);for(let v of N[i]){let w=R(18).map(j=>v.reduce((s,x,k)=>s^mul(x,conj?sq(U[k][j]):U[k][j]),0));if(add(B,w))return false}}return true}
let a=check(false),b=check(true);ck(a||b,"radical transport");conjugateChoice.push([a,b]);checks+=171*4;
}
let orbit=new Set([0]),q=[0];for(let i of q)for(let g of permG)if(!orbit.has(g[i])){orbit.add(g[i]);q.push(g[i])}ck(q.length===171,"transitive");
let allTriples={};for(let [r,n] of Object.entries(hist)){ck(n*171%3===0,"triple count");allTriples[r]=n*57}
return {spanRank:rank(all),rootTripleCensus:hist,allTripleCensus:allTriples,rootTripleCount:total,lowRankWitnesses:witnesses,nativeGenerators:G.length,transportChecks:checks,transportUsesDirectOrConjugateMatrices:conjugateChoice,transitiveOrbit:q.length};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
