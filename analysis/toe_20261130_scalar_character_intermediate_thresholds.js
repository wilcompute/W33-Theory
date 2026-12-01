"use strict";
function threshold(X,F,RG){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),A=(x,s)=>{if(!x)throw Error(s)},diff=x=>[x[0]-x[1],x[1]-x[2]],p=F.threshold,ini=RG.SM_one_loop.rows[0].g.map(g=>4*Math.PI/g**2),b=[4.1,-19/6,-7],vF=b.map(v=>-v/(2*Math.PI)),vG=p.vector_indices.map(v=>-21*v/(12*Math.PI)),C=ini.map((v,i)=>v+(p.vector_indices[i]-21*p.vector_logs[i]+p.scalar_logs_with_spectator[i]+8*p.Dirac_fermion_logs[i])/(12*Math.PI));
let types=new Map();const conj=c=>({"3":"bar3","bar3":"3","6":"bar6","bar6":"6","8":"8","1":"1"}[c]);let all=[];
for(let e of X.characters)for(let r of e.irreps){let k=[r.color,r.weak,r.Y6].join(","),kc=[conj(r.color),r.weak,-r.Y6].join(",");if(k>kc)continue;let self=k===kc,idx=r.index.map(v=>v*(self?1:2));if(idx.every(v=>v<1e-9))continue;let label=k;if(!types.has(label))types.set(label,{label,conjugate:kc,multiplicity:0,index:idx,levels:[]});let t=types.get(label);t.multiplicity+=r.multiplicity;t.levels.push([e.m2,r.multiplicity]);for(let i=0;i<r.multiplicity;i++)all.push({label,m2:e.m2,index:idx})}
let tot=a(3,i=>sum(all.map(x=>x.index[i])));A(tot.every((v,i)=>Math.abs(v-[168,170,171][i])<1e-7),"index sum");
let cat=[...types.values()],rows=[];const v=x=>x.index.map(t=>t/(12*Math.PI));
function solve(i,j,logf,grouped){
let S=grouped?cat:all,L=S[i],R=S[j],l=v(L).map(v=>v*(grouped?L.multiplicity:1)),r=v(R).map(v=>v*(grouped?R.multiplicity:1)),[a,b]=diff(l),[c,d]=diff(r),det=a*d-b*c;if(Math.abs(det)<1e-12)return null;
function at(z){let B=C.map((v,i)=>v+vF[i]*logf+vG[i]*z),[u,w]=diff(B),x=(-u*d+c*w)/det,y=(-a*w+b*u)/det;return {x,y,al:sum(B.map((v,i)=>v+x*l[i]+y*r[i]))/3}}
let A0=at(0).al,B0=at(1).al-A0,fun=z=>4*Math.PI*Math.exp(-2*z)-A0-B0*z,lo=-2,hi=0;if(fun(lo)*fun(hi)>0)return null;for(let k=0;k<60;k++){let m=(lo+hi)/2;if(fun(lo)*fun(m)<=0)hi=m;else lo=m}let z=(lo+hi)/2,t=at(z);return {L:L.label,R:R.label,Lmass2:L.m2,Rmass2:R.m2,log_shifts:[t.x,t.y],g:Math.exp(z),alpha:t.al,max_log:Math.max(Math.abs(t.x),Math.abs(t.y)),light_only:t.x<=0&&t.y<=0}}
for(let f of [10**15.6,1e16,1e17])for(let grouped of [false,true]){let S=grouped?cat:all,solutions=[];for(let i=0;i<S.length;i++)for(let j=i+1;j<S.length;j++){let r=solve(i,j,Math.log(f/1000),grouped);if(r)solutions.push(r)}solutions.sort((a,b)=>a.max_log-b.max_log);let light=solutions.filter(x=>x.light_only);rows.push({f,grouped,solutions:solutions.length,best:solutions[0],best_light_only:light[0]||null})}
return {status:"PASS",physical_indices:tot,nontrivial_multiplets:all.length,types:cat,rows}
}
console.log(JSON.stringify(threshold(...["toe_20261130_composite_351_and_scalar_characters","toe_20261130_parent_EW_unification","toe_20261130_clockwork_and_SM_flavor_RG"].map(p=>require("../data/"+p+".json"))),null,2));
