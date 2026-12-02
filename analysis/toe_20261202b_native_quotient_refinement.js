"use strict";
const calc=function calc(D,W){
 const table=new Map(D.rows.map(x=>[`${x.q},${x.p}`,x]));const co=[];for(let i=0;i<3;i++)for(let j=0;j<2;j++)for(const s of [1,-1])co.push({i,j,s,m:[...[[4,2],[-2,2],[-2,-4]][i],j===0?-3:3,-1].map(x=>x*s)});
 const dot=(a,b)=>a.reduce((t,x,i)=>t+x*b[i],0);const names={"-1":"Q","4":"uc","-2":"dc","3":"L","-6":"ec","0":"nc"};
 let count=0,nonzero=0,minGap=1e10;const hist={},samples=[];
 for(const a of co)for(const b of co){
  const k=a.s*b.s,n3=-(a.i!==b.i)*k,n2=-(a.j!==b.j)*k;
  const expect={Q:2*n3+3*n2+3*k,uc:n3+2*k,dc:n3+k,L:n2+k,ec:k,nc:0};
  const obs={Q:0,uc:0,dc:0,L:0,ec:0,nc:0},an=[0,0,0,0];let nonzeroHere=0;
  for(const w of W.weights){const q=dot(w,a.m)/6,p=dot(w,b.m)/6,r=table.get(`${q},${p}`);if(!r||r.fine_index!==-q*p||r.primitive_index!==r.fine_index||r.spectator_index!==0)throw Error("index mismatch");
    count++;if(r.fine_index!==0){nonzero++;nonzeroHere++}obs[names[w[3]]]-=r.fine_index;w.forEach((v,j)=>an[j]+=v*r.fine_index);minGap=Math.min(minGap,r.covered_path_schur_lower)}
  if(Object.keys(expect).some(x=>expect[x]!==obs[x])||an.some(x=>x))throw Error("anomaly");
  hist[nonzeroHere]=(hist[nonzeroHere]||0)+1;
  if(a.i===0&&a.j===0&&a.s===1&&b.s===1)samples.push({a:[a.i,a.j],b:[b.i,b.j],n3,n2,k,index:obs,anomaly:an})
 }
 return {backgrounds:co.length**2,component_lookups:count,nonzero_index_lookups:nonzero,nonzero_index_histogram:hist,min_path_schur_lower:minGap,samples,scope:"Direct sum of measured actual 2^4 finite U1 flux refinement blocks; no new eigensolves, not a full local non-Abelian SM measure."}
};
console.log(JSON.stringify(calc(require("../data/toe_20261202b_native_fourD_flux_rotation.json"),require("../data/toe_20261201_native_cartan_anomaly_index.json")),null,2));
