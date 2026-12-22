const assert=require('node:assert/strict');
const perm=(a)=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>j!==i)).map(y=>[x,...y])):[[]];
const G=perm([0,1,2,3]).filter(p=>p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0)%2===0),R=[...G.keys()], N=R.length;
const M=G.map(p=>G.map(q=>G.findIndex(s=>s.every((v,i)=>v===p[q[i]])))),m=(a,b)=>M[a][b],inv=R.map(i=>M[i].indexOf(0));
const T=R.flatMap(x=>R.flatMap(y=>R.map(z=>[x,y,z]))), product=([x,y,z])=>m(m(x,y),z);
const move=(t,i,g)=>t.map((x,j)=>j===i?m(x,g):j===i+1?m(inv[g],x):x);
const qc=(g,a)=>m(m(g,a),inv[g]);
const rec=(t,i,u)=>{const v=t.slice();v[i]=u;if(i<2)v[i+1]=m(inv[u],m(t[i],t[i+1]));else v[1]=m(m(t[1],t[2]),inv[u]);return v;};
let commutes=0, syndrome=0, recoveries=0, equivariance=0,aliases=0;
for(const t of T)for(const g of R)for(const h of R){const a=move(move(t,0,g),1,h),b=move(move(t,1,h),0,g);assert.equal(String(a),String(b));assert.equal(product(a),product(t));commutes++;}
for(const t of T)for(let i=0;i<3;i++)for(const u of R){
 const v=rec(t,i,u),b=rec(v,i,t[i]);assert.equal(String(b),String(t));assert.equal(product(v),product(t));recoveries++;
 for(const g of R){assert.equal(String(rec(t.map(x=>qc(g,x)),i,qc(g,u))),String(v.map(x=>qc(g,x))));equivariance++;}
}
const f=x=>N*Number(x===0)-1;
for(const t of T){
 for(let i=0;i<3;i++)for(let k=0;k<2;k++)for(let a=1;a<N;a++){
  const F=x=>Number(x===a)-Number(x===0);
  assert.equal(R.reduce((s,g)=>s+F(move(t,k,g)[i]),0),(i===k||i===k+1)?0:N*F(t[i]));syndrome++;
 }
 const s=R.reduce((acc,g)=>{const v=move(t,0,g);return acc+f(v[0])*f(v[1]);},0);
 assert.equal(s,N*f(m(t[0],t[1])));aliases++;
}
for(const p of [0,.01,.1,.5,1]){let e=0;for(let z=0;z<8;z++){const w=z.toString(2).replace(/0/g,'').length;if(w>=2)e+=p**w*(1-p)**(3-w);}assert.ok(Math.abs(e-(3*p*p-2*p**3))<1e-12);}
console.log(JSON.stringify({commutes,syndrome,recoveries,equivariance,aliases,readoutFailureAtOnePercent:1-(1-.000298)**2}));
