"use strict";
const calc=function calc(W){
 const co=[];for(let i=0;i<3;i++)for(let j=0;j<2;j++)co.push({i,j,m:[...[[4,2],[-2,2],[-2,-4]][i],j===0?-3:3,-1]});
 const dot=(a,b)=>a.reduce((t,x,i)=>t+x*b[i],0);
 const hist={},examples={};let failures=0,passes=0;
 for(let mask=1;mask<64;mask++){
  let subset=co.filter((_,i)=>mask>>i&1),counts={},par=[0,1,2,3,4],find=i=>{while(i!==par[i])i=par[i];return i};
  for(let a of subset)par[find(a.i)]=find(3+a.j);
  let cc={};for(let i=0;i<5;i++){let k=find(i);cc[k]=(cc[k]||0)+1}
  let part=Object.values(cc).sort((a,b)=>b-a),label=part.join("+");
  for(let w of W){let q=subset.map(a=>dot(w,a.m)/6);if(q.some(v=>!Number.isInteger(v)))throw Error("charge");let k=q.join(",");counts[k]=(counts[k]||0)+1}
  let unmatched=Object.entries(counts).filter(([k,n])=>n!==(counts[k.split(",").map(x=>-Number(x)).join(",")]||0));
  let sym=unmatched.length===0,isolated=part.includes(1);
  if(sym!==isolated)throw Error("classification");if(sym)passes++;else failures++;
  let key=[subset.length,label,sym].join(",");hist[key]=(hist[key]||0)+1;
  if(!examples[label])examples[label]={edges:subset.map(a=>[a.i,a.j]),counts,unmatched};
 }
 // all signed ordered pairs including repeated, exhaustive weight symmetry.
 let pairCount=0;for(let a of co)for(let b of co)for(let sa of [-1,1])for(let sb of [-1,1]){
  let c={};for(let w of W){let k=[sa*dot(w,a.m)/6,sb*dot(w,b.m)/6].join(",");c[k]=(c[k]||0)+1}
  if(Object.entries(c).some(([k,n])=>n!==(c[k.split(",").map(x=>-Number(x)).join(",")]||0)))throw Error("pair");pairCount++;
 }
 return {subsets:63,passes,failures,signed_ordered_pairs:pairCount,partition_histogram:hist,examples,scope:"Exact central symmetry of signed surviving weight census on primitive cocharacter subsets. If an SU5 fundamental direction is fixed, restriction to SU4 is vectorlike plus real 6. Not global measure on full SM gauge group."}
};
console.log(JSON.stringify(calc(require("../data/toe_20261201_native_cartan_anomaly_index.json").weights),null,2));
