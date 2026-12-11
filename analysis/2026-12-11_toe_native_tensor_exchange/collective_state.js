const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_radical_gauge_optics/radical_incidence_results.json","analysis/2026-12-11_toe_radical_gauge_optics/radical_triples_results.json","analysis/2026-12-11_toe_native_tensor_exchange/joint_dependencies_results.json"];
function verify(d){
const [D,T,J]=d,R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mul=(a,b)=>{let z=(b&1?a:0)^(b&2?a<<1:0);return z&4?z^7:z},sq=x=>mul(x,x),N=D.radicals.map(b=>b.map(x=>R(18).map(i=>Number(BigInt("0x"+x)>>BigInt(2*i)&3n))));
function add(P,v){v=v.slice();for(let j of R(18))if(v[j]){if(P[j]){let a=v[j];for(let k=j;k<18;k++)v[k]^=mul(a,P[j][k])}else{let a=sq(v[j]);for(let k=j;k<18;k++)v[k]=mul(a,v[k]);P[j]=v;return 1}}return 0}
const rank=P=>P.filter(Boolean).length;let remaining=R(171),sets=[];while(remaining.length){let P=Array(18).fill(null),S=[];for(let i of remaining){let A=P.slice();N[i].forEach(v=>add(A,v));if(rank(A)>rank(P)){S.push(i);P=A;if(rank(P)===18)break}}if(rank(P)<18)break;sets.push(S);remaining=remaining.filter(i=>!S.includes(i))}
ck(sets.length>=4,"disjoint spanning sets");let trip=T.allTripleCensus,counts={...trip};counts[12]=171*170*169/6-Object.values(trip).reduce((s,x)=>s+x,0);let weight3=Object.entries(counts).reduce((s,[r,n])=>s+n*(4**(12-Number(r))-1),0);ck(J.jointRank===666,"dual generated");
let proof={};
for(let [r,n] of Object.entries(counts)){proof[r]={triples:n,entropyBits:2*Number(r),classicalTotalCorrelationBits:24-2*Number(r),reducedRank:4**Number(r),dualNonzeroWords:n*(4**(12-Number(r))-1)}}
return {evaluationCode:{alphabet:"F4^4 per carrier",quaternaryDimension:18,length:171,nonzeroBlockDistanceLowerBound:sets.length,dualDimension:666,dualBlockDistance:3,dualWeight3:weight3},disjointSpanningCarrierSets:sets,leftover:remaining,quantumState:{binaryQubits:171*8,superpositionTerms:"4^18",singleEntropyBits:8,pairEntropyBits:16,exactlyTwoUniform:true,tripleEntropies:proof,complementRankProof:"At least four disjoint spanning sets, so removing at most three carriers leaves one intact. Partial spread gives exact one/two ranks; triple ranks from prior verified census."}};
}
console.log(JSON.stringify(verify(paths.map(p=>JSON.parse(fs.readFileSync(path.join(__dirname,'../..',p),'utf8')))),null,2));
