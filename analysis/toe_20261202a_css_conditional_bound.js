"use strict";
const calc=function calc(code,cd){
 const mod=x=>(x%3+3)%3, dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)); const n=code.n;
 if(n!==7||code.k!==1||!code.X.every(x=>code.Z.every(z=>dot(x,z)===0)))throw Error("CSS");
 const errs=[];for(let j=0;j<n;j++)for(let x=0;x<3;x++)for(let z=0;z<3;z++)if(x||z)errs.push([...code.Z.map(a=>mod(x*a[j])),...code.X.map(a=>mod(z*a[j]))]);
 if(new Set(errs.map(x=>x.join(""))).size!==56||errs.some(x=>x.every(v=>v===0)))throw Error("distance");
 const fact=n=>{let f=1;for(let i=2;i<=n;i++)f*=i;return f};
 const rows=[];
 for(const r of cd.rows)for(const [j,m] of r.noisy.entries()){
   const pb=m.twirl_error, pe=m.average_leakage;
   const noer=Math.exp(3*Math.log1p(-pe)),good=Math.exp(3*Math.log1p(-pb)),er=-Math.expm1(3*Math.log1p(-pe)),un=Math.max(0,noer-good);
   let fail=0,ordinary=0;
   for(let u=0;u<=n;u++)for(let e=0;e<=n-u;e++){
     let p=fact(n)/fact(u)/fact(e)/fact(n-u-e)*un**u*er**e*good**(n-u-e);
     if(2*u+e>=3)fail+=p;if(u+e>=2)ordinary+=p;
   }
   rows.push({g:r.g,ramp:r.ramp,order:r.order,amplitude_error:j===0?-.001:.001,primitive_bad:pb,primitive_erasure:pe,pair_good:good,pair_unknown:un,pair_erasure:er,ideal_CSS_failure_upper:fail,all_bad_pairs_union_bound:ordinary})
 }
 return {syndromes:errs.length,rows,scope:"Conditional stochastic upper bound: three independent mathematically Pauli-twirled, leakage-flagged selective primitives per pair, seven independent pair locations conditional on fixed static amplitude offset, ideal locals/recovery; not physical fault-tolerant SUM."}
};
const code=require("../data/toe_20261201b_outer_css_block_fault.json");
const cd=require("../data/toe_20261202a_counterdiabatic_exchange.json");
console.log(JSON.stringify(calc(code,cd),null,2));
