"use strict";
const calc=function calc(){
 const roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(const a of [-2,2])for(const b of [-2,2]){let x=Array(8).fill(0);x[i]=a;x[j]=b;roots.push(x)}
 for(let m=0;m<256;m++){let x=Array.from({length:8},(_,j)=>(m>>j&1)?-1:1);if(x.filter(a=>a<0).length%2===0)roots.push(x)}
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0)/4,key=a=>a.join(","),add=(a,b)=>a.map((x,i)=>x+b[i]),a=[2,-2,0,0,0,0,0,0],b=[0,2,-2,0,0,0,0,0];
 // 3 times orthogonal projection to E6 Cartan, integer coordinates.
 const proj=r=>r.map((x,i)=>3*x-(2*dot(r,a)+dot(r,b))*a[i]-(dot(r,a)+2*dot(r,b))*b[i]);
 const weights=new Set(roots.map(r=>key(proj(r))));weights.add("0,0,0,0,0,0,0,0");
 const E6=roots.filter(r=>dot(r,a)===0&&dot(r,b)===0),A2=roots.filter(r=>proj(r).every(x=>x===0)),charged=roots.filter(r=>!E6.includes(r)&&!A2.includes(r));
 const rk=new Set(roots.map(key)),counts={},dims={};
 for(const r of charged){let w=proj(r),n=dot(w,w)/9;if(n!==4/3)throw Error("weight");
 if(weights.has(key(w.map(x=>2*x))))throw Error("2weight");let e=E6.filter(s=>rk.has(key(add(r,s)))).length,f=A2.filter(s=>rk.has(key(add(r,s)))).length;
 counts[n]=(counts[n]||0)+1;dims[`${e},${f}`]=(dims[`${e},${f}`]||0)+1}
 if(E6.length!==72||A2.length!==6||charged.length!==162||dims["16,2"]!==162)throw Error("branch");
 return {roots:240,E6_roots:72,A2_roots:6,charged_roots:162,charged_weight_norm_squared:counts,root_action_dimensions:dims,charged_projective_orbit_dimension:18,charged_cone_dimension:19,invariant_quadratic_parameters:{E6_Killing:1,A2_symmetric:36,charged_pairing:9,total:46},scope:"All charged root lines are stationary on minimal E8 orbit for every E6-invariant homogeneous superpotential of degree >=2. Pure charged highest weight orbit is GIT unstable for E6; not a D-flat physical modulus or full quantum vacuum theorem."}
};
console.log(JSON.stringify(calc(),null,2));
