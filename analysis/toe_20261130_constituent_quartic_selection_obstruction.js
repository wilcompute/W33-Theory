"use strict";
function run(T,V,F,GA,N){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),A=(x,s)=>{if(!x)throw Error(s)},act=[...V.A5,...V.B5],set=new Set(act),pairs=[];
for(let [i,j,k,s] of T.terms)for(let [p,q,r] of [[i,j,k],[j,i,k],[k,i,j]])if(set.has(q)&&set.has(r))pairs.push({p,q,r,s});
A(pairs.length===5&&pairs.every(x=>x.p===4),"only w slice");
let col=V.A5.map(i=>F.fields[i].name==="D"?0:1),pos=col.map((v,i)=>v===0?i:-1).filter(i=>i>=0),neg=col.map((v,i)=>v===1?i:-1).filter(i=>i>=0);A(pos.length===3&&neg.length===2,"3+2");
function calc(l,phase){
let trace=sum(l)*2,trace2=2*sum(l.map(x=>x*x)),re=sum(l.map((v,i)=>v*Math.cos(phase[i]))),im=sum(l.map((v,i)=>v*Math.sin(phase[i])));A(Math.hypot(re,im)<1e-9,"trace");let wt=a(27,()=>0);for(let i=0;i<5;i++)wt[V.A5[i]]=wt[V.B5[i]]=l[i];let dproj=2*sum(pairs.map(({q,r})=>wt[q]*wt[r]))/10;A(Math.abs(dproj-trace2/10)<1e-10,"cubic projection");let SS=(trace*trace+trace2)/2,AA=(trace*trace-trace2)/2,soTrace=trace2/10;return {trace,trace2,invariants:[0,soTrace,dproj,SS-soTrace-dproj,AA],l,phase}
}
let base=calc(col.map(i=>i?3:2),col.map(i=>i?Math.PI:0)),lower=[],upper=[];
for(let th of [.01,.05,.1,.2,.5]){let c=1+2*Math.cos(th),u=12/(3+c),v=u*c/2,ph=col.map(i=>i?Math.PI:0);ph[pos[0]]=th;ph[pos[1]]=-th;let z=calc(col.map(i=>i?v:u),ph);A(z.trace2<base.trace2,"decrease");lower.push({theta:th,...z});let l=col.map(i=>i?3:2);l[pos[0]]+=th;l[pos[1]]-=th;let zz=calc(l,col.map(i=>i?Math.PI:0));A(zz.trace2>base.trace2,"increase");upper.push({theta:th,...zz})}
let invariantSlopes=[0,.1,.1,.3,-.5];for(let x of [...lower,...upper])A(x.invariants.every((v,i)=>Math.abs(v-base.invariants[i]-(x.trace2-base.trace2)*invariantSlopes[i])<1e-9),"linear invariant slice");
let f=1e16,g=.664,scale=(b,g)=>f*Math.exp(-8*Math.PI**2/(b*g*g)),transmutation=[{model:"E6xSO12",E6_b:24,SO_b:83/3},{model:"E6xSO10",E6_b:26,SO_b:61/3}].map(x=>({...x,formal_lower_E6:scale(x.E6_b,g),formal_lower_SO:scale(x.SO_b,g),SO_coupling_required_for_PeV:Math.sqrt(8*Math.PI**2/(x.SO_b*Math.log(f/N.sterile.M)))}));
let beta=GA.gauge.map(x=>({r:x.ratio,pure_vector_radial_quartic_beta_over_g4:3/(32*Math.PI**2)*sum(x.hist.map(h=>h.mult*h.m2*h.m2)),pure_vector_portal_beta_over_g4:2*x.CW_log_shift}));return {status:"PASS",active_cubic_pairs:pairs,base,lower,upper,invariantSlopes,transmutation,beta}
}
console.log(JSON.stringify(run(...["toe_20261129_native_E6_cubic_tensor","toe_20261130_stable_native_SM_effective_vacuum","toe_20261129_native_E6_mass_derivation","toe_20261130_constituent_gauge_Higgs_portal","toe_20261130_rank10_two_scale_sterile"].map(p=>require("../data/"+p+".json"))),null,2));
