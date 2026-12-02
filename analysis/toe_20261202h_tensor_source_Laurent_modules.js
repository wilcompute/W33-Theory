"use strict";
const calc=function calc(){
 const pairs=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]],zero=[0,0,0],unit=i=>zero.map((_,j)=>+(i===j)),key=k=>k.join(","),addK=(a,b)=>a.map((x,i)=>x+b[i]),negK=a=>a.map(x=>-x);
 const out=[];let seed=20261202;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 for(const p of [3,5,7]){
  const m=x=>(x%p+p)%p,iv=(p+1)/2,P=(k=zero,c=1)=>new Map([[key(k),m(c)]]),add=(a,b)=>{let r=new Map(a);for(let [k,c] of b){let x=m((r.get(k)||0)+c);if(x)r.set(k,x);else r.delete(k)}return r},scale=(a,c)=>{let r=new Map;for(let [k,v] of a)if(m(v*c))r.set(k,m(v*c));return r},mul=(a,b)=>{let r=new Map;for(let [k,c] of a)for(let [l,d] of b)r=add(r,P(addK(k.split(",").map(Number),l.split(",").map(Number)),c*d));return r},eq=(a,b)=>!add(a,scale(b,-1)).size,ds=unit(0).map((_,i)=>add(P(unit(i)),P(zero,-1))),C=pairs.map(([i,j])=>i===j?mul(P(unit(i)),ds.reduce((s,d,k)=>k===i?s:add(s,scale(mul(P(negK(unit(k))),mul(d,d)),-1)),new Map)):scale(mul(ds[i],ds[j]),2)),R=pairs.map(([i,j])=>zero.map((_,a)=>add(a===j?ds[i]:new Map,a===i?ds[j]:new Map))),idx=(i,j)=>pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j));
  const empty=()=>pairs.map(()=>new Map),applyC=h=>h.reduce((s,a,i)=>add(s,mul(C[i],a)),new Map),applyR=h=>zero.map((_,a)=>h.reduce((s,b,i)=>add(s,mul(R[i][a],b)),new Map)),addAt=(h,i,v)=>h[i]=add(h[i],v);
  function scalarGen(i,j){let h=empty();if(i!==j){h[idx(i,j)]=P(zero,iv);return h}
   for(let a=0;a<3;a++){let c=m(a===i?iv:-iv);h[idx(a,a)]=P(addK(unit(i),negK(unit(a))),c)}return h
  }
  function momentumGen(i,j,k){let h=empty();addAt(h,idx(j,k),scale(ds[i],iv));addAt(h,idx(i,k),scale(ds[j],iv));addAt(h,idx(i,j),scale(ds[k],-iv));return h}
  let identities=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++){if(!eq(applyC(scalarGen(i,j)),mul(ds[i],ds[j])))throw Error("scalar");identities++;for(let k=0;k<3;k++){let y=applyR(momentumGen(i,j,k));if(y.some((a,b)=>!eq(a,b===k?mul(ds[i],ds[j]):new Map)))throw Error("momentum");identities++}}
  function jets(a){let s=[0,0,0,0];for(let [k,c] of a){s[0]=m(s[0]+c);k.split(",").map(Number).forEach((x,i)=>s[i+1]=m(s[i+1]+c*x))}return s}
  let maxSupport=0;
  for(let trial=0;trial<50;trial++){let h=empty(),v=empty(),rho=new Map,j=zero.map(()=>new Map);
   for(let t=0;t<15;t++){let i=rand(3),l=rand(3),k=rand(3),a=P(zero.map(()=>rand(7)-3),1+rand(p-1));let sg=scalarGen(i,l),mg=momentumGen(i,l,k);
    rho=add(rho,mul(a,mul(ds[i],ds[l])));j[k]=add(j[k],mul(a,mul(ds[i],ds[l])));
    for(let b=0;b<6;b++){addAt(h,b,mul(a,sg[b]));addAt(v,b,mul(a,mg[b]))}
   }
   // Include symmetric first jet momentum terms.
   for(let b=0;b<6;b++){let c=1+rand(p-1);addAt(v,b,P(zero,c));for(let a=0;a<3;a++)j[a]=add(j[a],scale(R[b][a],c))}
   if(!eq(applyC(h),rho)||applyR(v).some((a,b)=>!eq(a,j[b])))throw Error("reconstruct");
   if(jets(rho).some(Boolean))throw Error("scalar jets");
   let J=j.map(jets);if(J.some(x=>x[0])||[0,1,2].some(a=>[0,1,2].some(b=>J[a][b+1]!==J[b][a+1])))throw Error("momentum jets");
   maxSupport=Math.max(maxSupport,rho.size,j.reduce((s,a)=>s+a.size,0))
  }
  const periods=[2,3,4,5,6,7,8,9,12].map(L=>({L,V:L**3,scalar_charge_dimension:L%p?1:4,momentum_charge_dimension:L%p?3:6,logical_pairs:2*L**3+(L%p?4:10)}));
  out.push({p,identities,random_reconstructions:50,max_source_support:maxSupport,periods,monopole_jet:jets(P()),dipole_jet:jets(ds[0]),quadrupole_jet:jets(mul(ds[0],ds[1]))})
 }
 return {out,scope:"Exact odd-prime Laurent module certificates and finite-support source reconstruction. Scalar source cokernel R/m²; momentum cokernel translations and antisymmetric first jets. Periodic ranks derived from specialization. Not physical mass quantization or dynamical gravity."}
};
console.log(JSON.stringify(calc(),null,2));
