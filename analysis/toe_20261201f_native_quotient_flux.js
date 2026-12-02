'use strict';
function quotientNative(D){
 const assert=x=>{if(!x)throw Error('verification failed')};
 const names={"-1":"Q","4":"uc","-2":"dc","3":"L","-6":"ec","0":"nc"};
 const co=[];for(let i=0;i<3;i++)for(let j=0;j<2;j++)for(const s of [1,-1])co.push({i,j,s,m:[...[ [4,2],[-2,2],[-2,-4] ][i],j===0?-3:3,-1].map(x=>x*s)});
 const dot=(a,b)=>a.reduce((t,x,i)=>t+x*b[i],0);
 const T=new Map(D.table.map(x=>[`${x.q},${x.p}`,x]));
 let minSchur=Infinity,minInterior=Infinity,maxPlaquette=0;const groups={},samples=[];
 for(const a of co)for(const b of co){
  const k=a.s*b.s,n3=-(a.i!==b.i)*k,n2=-(a.j!==b.j)*k;
  const expect={Q:2*n3+3*n2+3*k,uc:n3+2*k,dc:n3+k,L:n2+k,ec:k,nc:0};
  const obs={Q:0,uc:0,dc:0,L:0,ec:0,nc:0};const an=[0,0,0,0];
  for(const w of D.weights){
   const q=dot(w,a.m)/6,p=dot(w,b.m)/6;
   assert(Number.isInteger(q)&&Number.isInteger(p)&&Math.abs(q)<=1&&Math.abs(p)<=1);
   const r=T.get(`${q},${p}`);assert(!!r);assert(r.index===-q*p);
   obs[names[w[3]]]-=r.index;w.forEach((x,j)=>an[j]+=x*r.index);
   minSchur=Math.min(minSchur,r.schur_gap);minInterior=Math.min(minInterior,r.interior_gap);maxPlaquette=Math.max(maxPlaquette,r.plaquette_error);
  }
  assert(Object.keys(expect).every(x=>expect[x]===obs[x]));assert(an.every(x=>x===0));
  assert(obs.Q-obs.uc-obs.dc===3*n2&&obs.L-obs.ec-obs.nc===n2);
  const key=[n3,n2,k].join(',');groups[key]=(groups[key]||0)+1;
  if(a.s===1&&b.s===1&&a.i===0&&a.j===0)samples.push({first:[a.i,a.j],second:[b.i,b.j],n3,n2,k,index:obs});
 }
 return {cases:co.length**2,component_lookups:co.length**2*D.weights.length,source_weight_count:D.weights.length,topology_profiles:groups,min_cached_schur_gap:minSchur,min_cached_interior_gap:minInterior,max_cached_plaquette_error:maxPlaquette,samples,scope:"Direct sum assembly using previously measured native U(1) blocks on a commuting split H=S(U3xU2) torus background, no new eigensolves, offdiagonal non-Abelian background or determinant-line measure. Native index convention is negative of ch2. Two neutral singlets in source weight census contribute zero on flat torus."}
}
console.log(JSON.stringify(quotientNative(require('../data/toe_20261201_native_cartan_anomaly_index.json')),null,2));
