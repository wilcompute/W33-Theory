"use strict";
const calc=function calc(){
const assert=(x,m)=>{if(!x)throw Error(m)};
const roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(const a of [-2,2])for(const b of [-2,2]){let x=Array(8).fill(0);x[i]=a;x[j]=b;roots.push(x)}
for(let m=0;m<256;m++){let x=Array.from({length:8},(_,j)=>(m>>j&1)?-1:1);if(x.filter(a=>a<0).length%2===0)roots.push(x)}
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0)/4,sub=(a,b)=>a.map((x,i)=>x-b[i]),key=a=>a.join(",");
const alpha=[2,-2,0,0,0,0,0,0],beta=[0,2,-2,0,0,0,0,0],u=alpha.map((x,i)=>x+2*beta[i]);
const E6=roots.filter(r=>dot(r,alpha)===0&&dot(r,beta)===0),e6=new Set(E6.map(key));const grades={};for(const r of roots){let j=dot(r,alpha);grades[j]=(grades[j]||0)+1}
const G=roots.filter(r=>dot(r,alpha)===1);const groups=[];const seen=new Set();
for(let i=0;i<G.length;i++)if(!seen.has(i)){const stack=[i],comp=[];seen.add(i);while(stack.length){let j=stack.pop();comp.push(G[j]);for(let k=0;k<G.length;k++)if(!seen.has(k)&&e6.has(key(sub(G[j],G[k])))){seen.add(k);stack.push(k)}}groups.push({dim:comp.length,charges:[...new Set(comp.map(r=>dot(r,u)))],roots:comp})}
groups.sort((a,b)=>a.dim-b.dim||a.charges[0]-b.charges[0]);assert(roots.length===240&&E6.length===72,"root counts");assert(JSON.stringify(groups.map(x=>[x.dim,x.charges]))===JSON.stringify([[1,[-3]],[1,[3]],[27,[-1]],[27,[1]]]),"branching");
const rootkeys=new Set(roots.map(key));assert(G.every(r=>rootkeys.has(key(sub(r,alpha)))),"image of ad e");
assert(E6.every(r=>dot(r,alpha)===0&&!rootkeys.has(key(r.map((x,i)=>x+alpha[i])))),"E6 centralizer");
const grade1=groups.map(({dim,charges})=>({dim,charges}));
return {roots:roots.length,E6_roots:E6.length,grades,grade1_components:grade1,complex_orbit_tangent_dim:G.length+2,neutral_complex_tangent_dim:4,charged_complex_tangent_dim:54,hyper_dim:29,E6_hyper_27_count:1,neutral_hyper_count:2,delta_a_numerator_over_24:66,E6_gauge_beta_cost:6,scope:"Root-space tangent at nonzero minimal nilpotent E8 root inside commuting A2. Ungauged rank-one MN Higgs branch, or weak E6 gauging preserving this locus. Vectorlike, no chiral vacuum."}
};
console.log(JSON.stringify(calc(),null,2));
