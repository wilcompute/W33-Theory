'use strict';
function composition(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},pairs=[[0,2],[0,3],[1,2],[1,3]],target=[0,0,0,1],cost=(i,x)=>Number(((x[pairs[i][0]]^x[pairs[i][1]])&1)!==target[i]),states=R(256).map(x=>R(4).map(i=>x>>2*i&3)),hist={};
for(let x of states){let v=pairs.reduce((s,_,i)=>s+cost(i,x),-1);ck(v===0||v===2,"frustration");hist[v]=(hist[v]||0)+1}
let marginal=pairs.map((_,i)=>R(4).map(a=>R(4).map(b=>((a^b)&1)===target[i]?1/8:0)));
ck(marginal.every(M=>R(4).every(i=>M[i].reduce((s,x)=>s+x,0)===1/4&&M.reduce((s,r)=>s+r[i],0)===1/4)),"consistent");
let witness=marginal.reduce((s,M,i)=>s+M.reduce((t,r,a)=>t+r.reduce((u,x,b)=>u+x*Number(((a^b)&1)!==target[i]),0),0),-1);
ck(witness===-1,"negative dual");
let dualEigenvalues=[100,-50,25];return {localLinearDimension:31,productLinearDimension:961,traceNormalizedAffineDimension:960,dualEigenvalues,theta:100,operatorEigenvalueCounts:hist,operatorRank:hist[2],orientationPairMarginals:marginal,separationFunctional:witness}
}
console.log(JSON.stringify(composition(),null,2));
