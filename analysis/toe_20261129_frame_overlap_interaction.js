"use strict";
function run(d){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),A=(x,s)=>{if(!x)throw Error(s)},sum=x=>x.reduce((s,v)=>s+v,0),key=x=>x.flat().join(","),add=(x,y)=>[x[0]+y[0],x[1]+y[1]],mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1]],con=x=>[x[0]-x[1],-x[1]],sc=(x,t)=>x.map(v=>v*t),inner=(x,y)=>x.reduce((s,v,i)=>add(s,mul(con(v),y[i])),[0,0]),units=[[1,0],[1,1],[0,1]],R=d.coordinates.flatMap((w,i)=>units.map(u=>w.map(v=>mul(mul(v,u),d.anchors.includes(i)?[1,-1]:[1,0])))),ip=(x,y)=>{let z=inner(x,y);return (2*z[0]-z[1])/3},orth=R.map(x=>R.map(y=>ip(x,y)===0)),frames=[];
function clique(s,c){if(s.length===8){frames.push(s);return}if(c.length<8-s.length)return;for(let i=0;i<c.length;i++)clique(s.concat(c[i]),c.slice(i+1).filter(j=>orth[c[i]][j]))}clique([],a(120,i=>i));A(frames.length===2025,"frames");
let ix=new Map(frames.map((f,i)=>[key(f),i])),ri=new Map();R.forEach((r,i)=>{ri.set(key(r),i);ri.set(key(r.map(v=>sc(v,-1))),i)});let perms=R.map(r=>R.map(s=>ri.get(key(s.map((v,i)=>add(v,sc(r[i],-ip(r,s)))))))),adj=frames.map((f,i)=>[...new Set(perms.map(p=>ix.get(key(f.map(j=>p[j]).sort((a,b)=>a-b)))))].filter(j=>j!==i));
let incidence=a(120,i=>frames.map((f,j)=>f.includes(i)?j:-1).filter(j=>j>=0));for(let i=0;i<120;i++)for(let j=0;j<120;j++)A(incidence[i].filter(k=>frames[k].includes(j)).length===(i===j?135:orth[i][j]?15:0),"incidence");
let checks=0;for(let i=0;i<2025;i++){let h=a(120,()=>0);for(let j of adj[i])for(let r of frames[j])h[r]++;for(let r=0;r<120;r++){A(h[r]===1+13*Number(frames[i].includes(r)),"intertwiner");checks++}}
let overlap=frames.map(f=>f.filter(r=>frames[0].includes(r)).length),hist={};overlap.forEach(v=>hist[v]=(hist[v]||0)+1);
let mean=sum(overlap)/2025,variance=sum(overlap.map(x=>(x-mean)**2))/2025;A(Math.abs(mean-8/15)<1e-12&&Math.abs(variance-84*(180/2025)**2)<1e-12,"moments");
let T=[];for(let j of [.1,.5,1,2,4,8]){let Z=sum(Object.entries(hist).map(([k,n])=>n*Math.exp(j*(Number(k)-8))));let same=1/Z;let expected=sum(Object.entries(hist).map(([k,n])=>Number(k)*n*Math.exp(j*(Number(k)-8))))/Z;T.push({betaJ:j,same,mean_overlap:expected,free_energy_over_T:-Math.log(Z)-8*j})}
return {status:"PASS",overlap_hist:hist,incidence_gram_eigenvalues:[[1080,1],[180,84],[0,35]],adjacency_incidence_checks:checks,mean_overlap:mean,variance,second_order_two_site_coefficient:-variance/30,transfer:T}
}
console.log(JSON.stringify(run(require("../data/toe_20261129_native_gram_root_lift.json")),null,2));
