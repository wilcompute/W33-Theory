const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_phase_defect_gravity/results.json","analysis/2026-12-10_toe_glue_dynamics/perkel_edge_results.json","analysis/2026-12-10_toe_glue_dynamics/perkel_sylow_results.json","analysis/2026-12-10_toe_supertrace_defect_flux/results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},hist=(h,k)=>h[k]=(h[k]||0)+1,par=x=>{let z=0;while(x){x&=x-1n;z^=1}return z},bit=(x,i)=>Number(x>>BigInt(i)&1n);
let sel=JSON.parse(d[0]).selection.find(x=>x.label==="57"),edge=JSON.parse(d[1]).perkel_rank_eight[0].edgeIntertwiner,E=edge.map(x=>BigInt("0x"+x[0])),sy=JSON.parse(d[2]),res=JSON.parse(d[3]),mon=R(56).map(i=>[i,i]).concat(R(56).flatMap(j=>R(j).map(i=>[i,j]))),K=sel.kernelHex.map(x=>BigInt("0x"+x)),Q=K[1],ev=x=>mon.reduce((s,[i,j],k)=>bit(x,i)&&bit(x,j)?s|(1n<<BigInt(k)):s,0n),v=x=>par(ev(x)&Q);
const P=[BigInt("0x"+sy.perkel_sylow_lines[0].rank10Vectors[0]),BigInt("0x"+sy.perkel_rank_ten[0].orbs.find(x=>x.rank===14).rep),BigInt("0x"+res.hidden.witness)],M=P.map(x=>K.map(k=>par(ev(x)&k)));let signatures=R(8).map(i=>M.map(row=>row.reduce((s,k,j)=>s^(k*(i>>j&1)),0)).join(""));ck(new Set(signatures).size===8,"all phases distinguished");
let A=E.map(a=>E.map(b=>v(a^b))),degree=A.map(r=>r.reduce((s,x)=>s+x,0)),common={},edgeDistance={},pairCount=0;
let graph=R(57).map(()=>[]);for(let [,s] of edge){let [a,b]=s.split(",").map(Number);graph[a].push(b);graph[b].push(a)}
let dist=graph.map((_,i)=>{let D=Array(57).fill(-1),Q=[i];D[i]=0;for(let j of Q)for(let k of graph[j])if(D[k]<0){D[k]=D[j]+1;Q.push(k)}return D});
for(let i of R(171))for(let j of R(i)){let commonN=A[i].reduce((s,x,k)=>s+x*A[j][k],0);hist(common,A[i][j]+":"+commonN);let [a,b]=edge[i][1].split(",").map(Number),[c,e]=edge[j][1].split(",").map(Number),dd=Math.min(dist[a][c],dist[a][e],dist[b][c],dist[b][e]);hist(edgeDistance,dd+":"+A[i][j]);pairCount++}
let rank=0,B=new Map();for(let a of A){let x=a.reduce((s,v,i)=>s|(BigInt(v)<<BigInt(i)),0n);while(x){let k=x.toString(2).length-1;if(B.has(k))x^=B.get(k);else{B.set(k,x);rank++;break}}}
let degreeCensus={};degree.forEach(x=>hist(degreeCensus,x));return {probeMatrix:M,signatures,uniqueSignatures:new Set(signatures).size,pairCount,degreeCensus,commonNeighborCensus:common,minimumEndpointDistanceVsHidden:edgeDistance,binaryAdjacencyRank:rank};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
