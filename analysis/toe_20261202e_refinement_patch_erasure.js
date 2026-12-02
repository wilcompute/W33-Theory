"use strict";
const calc=function calc(D){
 const n=20,m=x=>(x%3+3)%3,zero=()=>Array(n).fill(0),dot=(a,b)=>m(a.reduce((s,x,i)=>s+x*b[i],0)),key=x=>x.join("");
 const syn=(x,z)=>[...D.refinedZ.map(r=>dot(r,x)),...D.refinedX.map(r=>dot(r,z))],logical=(x,z)=>[...D.logicalZ.map(r=>dot(r,x)),...D.logicalX.map(r=>dot(r,z))];
 const patch=[0,7,18,19],T=new Map();let nulls=0;
 for(let j=0;j<3**8;j++){let x=zero(),z=zero(),v=j;for(let k of patch){x[k]=v%3;v=Math.floor(v/3);z[k]=v%3;v=Math.floor(v/3)}
  let s=key(syn(x,z)),l=key(logical(x,z));if(T.has(s)&&T.get(s)!==l)throw Error("uncorrectable patch");T.set(s,l);if(!s.includes("1")&&!s.includes("2"))nulls++;
 }
 const gates=[[18,0],[0,19],[18,19],[7,19]];
 function prop(x,z,i){
  if(i===0){x[18]=m(-x[18]);z[18]=m(-z[18])}
  for(let j=i+1;j<gates.length;j++){let [c,t]=gates[j];x[t]=m(x[t]+x[c]);z[c]=m(z[c]-z[t])}
 }
 let cnt=0,sy=new Map(),maxw=0;
 for(let i=0;i<4;i++)for(let j=1;j<81;j++){let x=zero(),z=zero(),v=j,[c,t]=gates[i];x[c]=v%3;v=Math.floor(v/3);z[c]=v%3;v=Math.floor(v/3);x[t]=v%3;v=Math.floor(v/3);z[t]=v%3;prop(x,z,i);let s=key(syn(x,z)),l=key(logical(x,z));if(sy.has(s)&&sy.get(s)!==l)throw Error("syndrome ambiguity");sy.set(s,l);if(T.get(s)!==l)throw Error("patch lookup");cnt++;maxw=Math.max(maxw,x.filter((a,i)=>a||z[i]).length)}
 return {patch,all_patch_paulis:3**8,distinct_patch_syndromes:T.size,zero_syndrome_patch_paulis:nulls,gate_faults:cnt,gate_fault_syndromes:sy.size,max_propagated_weight:maxw,correctable:true,scope:"Exact KL erasure condition for four-edge support of the two ideal ternary toric-code refinement moves. Arbitrary channel confined to this known patch (with local leakage replacement) correctable by ideal erasure recovery on output code; not physical recovery circuit or chiral E8 phase."}
};
console.log(JSON.stringify(calc(require("../data/toe_20261202c_ternary_cell_RG.json")),null,2));
