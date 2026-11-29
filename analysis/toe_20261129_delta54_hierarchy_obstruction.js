"use strict";
function run(){
const data={up:[6.09e-6,.00304,.8472],down:[1.33e-5,.000266,.01373],lepton:[2.828e-6,.00059576,.010119]},bound=19/144;
let ratios=Object.fromEntries(Object.entries(data).map(([k,v])=>[k,v[1]/v[2]]));if(!Object.values(ratios).every(x=>x<bound))throw Error("benchmark");let min=1,xmin=0;for(let i=0;i<=10000;i++){let x=i/10000,L=Math.max(x-x*x/4,1/4-x*x)/(1+x)**2;if(L<min){min=L;xmin=x}if(L+1e-12<bound)throw Error("bound")}
return {status:"PASS",ratio_b_over_a_abs:0.5,certified_lower_bound_s2_over_s1:bound,stronger_numerical_bound:min,at_x:xmin,observed_second_over_third:ratios,minimum_shortfall_factors:Object.fromEntries(Object.entries(ratios).map(([k,v])=>[k,bound/v])),scope:"Single Delta54 texture with fixed ratio magnitude1/2, arbitrary complex nonzero h; no extra matrices, RG thresholds or heavy mixing."}}
console.log(JSON.stringify(run(),null,2));
