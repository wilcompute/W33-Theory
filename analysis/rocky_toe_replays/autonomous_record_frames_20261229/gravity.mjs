// Fixed-chart isotropic TT response and canonical constraint hierarchy.
// Standalone Node: node gravity.mjs
const fail=(x,m)=>{if(!x)throw Error(m)};
const dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0);
const mat=(a,b,c,d,e,f)=>[a,d,e,d,b,f,e,f,c];
const mv=(A,v)=>[dot(A.slice(0,3),v),dot(A.slice(3,6),v),dot(A.slice(6,9),v)];
const outer=(u,v)=>u.flatMap(a=>v.map(b=>a*b));
const add=(u,v)=>u.map((x,i)=>x+v[i]);
const sub=(u,v)=>u.map((x,i)=>x-v[i]);
const scl=(u,a)=>u.map(x=>x*a);
const norm=v=>Math.sqrt(dot(v,v));
const unit=v=>scl(v,1/norm(v));
const tr=A=>A[0]+A[4]+A[8];
const I=mat(1,1,1,0,0,0);
const mod=(x,p)=>((x%p)+p)%p;
function rankMod(A,p=101) {
 const M=A.map(r=>r.map(x=>mod(x,p)));let i=0;
 for(let j=0;j<M[0].length&&i<M.length;j++){
 let k=i;while(k<M.length&&M[k][j]===0)k++;if(k===M.length)continue;
 [M[k],M[i]]=[M[i],M[k]];let inv=1;while(mod(inv*M[i][j],p)!==1)inv++;
 M[i]=M[i].map(x=>mod(x*inv,p));
 for(let l=0;l<M.length;l++)if(l!==i){let v=M[l][j];M[l]=M[l].map((x,h)=>mod(x-v*M[i][h],p))}
 i++;
 }
 return i;
}
function bareiss(A) {
 let M=A.map(r=>r.map(BigInt));let den=1n,sgn=1n;const n=M.length;
 for(let k=0;k<n-1;k++){
 let i=k;while(i<n&&M[i][k]===0n)i++;if(i===n)return 0n;
 if(i!==k){[M[i],M[k]]=[M[k],M[i]];sgn=-sgn}
 let p=M[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
 const v=p*M[i][j]-M[i][k]*M[k][j];fail(v%den===0n,"Bareiss division");M[i][j]=v/den;
 }
 for(let i=k+1;i<n;i++)M[i][k]=0n;den=p;
 }
 return sgn*M[n-1][n-1];
}
function tuples(v,d){if(!d)return [[]];return tuples(v,d-1).flatMap(a=>v.map(x=>[...a,x]))}
const dirs=tuples([-1,0,1],3).filter(v=>norm(v)>0);
const dirs2=tuples([-2,-1,0,1,2],3).filter(v=>norm(v)>0);
// Each integer TT tensor is uv^T+vu^T, u and v perpendicular.
// Coordinates (T11,T22,T12,T13,T23), T33=−T11−T22.
const monomials=x=>x.flatMap((v,i)=>x.slice(i).map(w=>v*w));
const cert=[],certRows=[];
let singularCandidates=0;
for(const u of dirs2)for(const v of dirs2){
 if(dot(u,v)!==0)continue;singularCandidates++;
 const T=add(outer(u,v),outer(v,u));
 const x=[T[0],T[4],T[1],T[2],T[5]],r=monomials(x);
 fail(tr(T)===0,"trace");
 fail(mv(T,[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]).every(a=>a===0),"TT");
 if(certRows.length<15&&rankMod([...certRows,r])>certRows.length){
  certRows.push(r);cert.push({u,v,coords:x});
 }
}
const det=bareiss(certRows);fail(cert.length===15&&det!==0n,"TT quadratic unisolvence");
// Explicit kernel B in the 2D diagonal plane; arbitrary positive quadratic form on B-perp.
let state=20261229;const rnd=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296;};
const basis=[unit(mat(1,-1,0,0,0,0)),unit(mat(1,1,-2,0,0,0)),unit(mat(0,0,0,1,0,0)),unit(mat(0,0,0,0,1,0)),unit(mat(0,0,0,0,0,1))];
const coords=T=>basis.map(B=>dot(B,T));
const diagonalSing=[unit(mat(1,-1,0,0,0,0)),unit(mat(1,0,-1,0,0,0)),unit(mat(0,1,-1,0,0,0))].map(coords);
let randomMinSpread=Infinity,minSample=Infinity,maxSample=0;
for(let trial=0;trial<2000;trial++){
 const angle=2*Math.PI*rnd(),B=[Math.cos(angle),Math.sin(angle),0,0,0],R=Array.from({length:5},()=>Array.from({length:5},()=>2*rnd()-1));
 const residue=T=>{const v=sub(T,scl(B,dot(B,T)));return dot(v,v)+R.reduce((s,row)=>s+dot(row,v)**2,0)};
 const values=diagonalSing.map(residue),lo=Math.min(...values),hi=Math.max(...values);
 fail(hi/lo>=4-1e-10,"rank four spread");randomMinSpread=Math.min(randomMinSpread,hi/lo);
}
// Attainment with B=diag(1,1,-2)/sqrt6 and Q=I−BB^T, any TT direction.
const B=basis[1];
const cross=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
for(let i=0;i<20000;i++){
 const k=unit([2*rnd()-1,2*rnd()-1,2*rnd()-1]),u=unit(cross(k,Math.abs(k[0])<.8?[1,0,0]:[0,1,0])),v=cross(k,u);
 const Tp=scl(sub(outer(u,u),outer(v,v)),1/Math.sqrt(2)),Tx=scl(add(outer(u,v),outer(v,u)),1/Math.sqrt(2));
 const a=dot(B,Tp),b=dot(B,Tx),lo=1-a*a-b*b;
 fail(lo>=.25-1e-12&&lo<=1+1e-12,"optimal projector");
 minSample=Math.min(minSample,lo);maxSample=Math.max(maxSample,lo);
}
const exactAxis=1-dot(B,unit(mat(0,1,-1,0,0,0)))**2;fail(Math.abs(exactAxis-.25)<1e-14,"exact axis attainment");
// Dirac/Poisson constraints C=(kk^T−|k|² I):h, D=p k.
// For codim-one metric omission B, bracket times ||B||² = −(C:B) Bk.
let omissionCases=0,omissionWitnesses=0,tracefreeCases=0,fullCases=0;
for(const z of tuples([-1,0,1],6)){
 if(z.every(x=>x===0))continue;
 const B=mat(...z),b2=dot(B,B);let found=false;
 for(const k of dirs2){
  const C=sub(outer(k,k),scl(I,dot(k,k)));
  const projectedScaled=sub(scl(C,b2),scl(B,dot(B,C)));
  const actual=mv(projectedScaled,k),expected=scl(mv(B,k),-dot(B,C));
  fail(actual.every((x,i)=>x===expected[i]),"general omitted metric bracket");
  if(actual.some(x=>x!==0))found=true;
  omissionCases++;
 }
 fail(found,"missing-direction nonclosure");omissionWitnesses++;
}
for(const k of dirs2){
 const q=dot(k,k),C=sub(outer(k,k),scl(I,q));
 fail(mv(C,k).every(x=>x===0),"full bracket");
 const Ctf3=sub(scl(outer(k,k),3),scl(I,q));
 fail(mv(Ctf3,k).every((x,i)=>x===2*q*k[i]),"tracefree bracket");
 tracefreeCases++;fullCases++;
}
// Unique trace coefficient from scalar constraint conservation on D=0.
// H_K = 1/2(a tr p²+b(tr p)²). Choose a=2 and integer b.
let conservationCases=0,nonzeroControls=0;
for(const k of dirs2){
 const q=dot(k,k),C=sub(outer(k,k),scl(I,q));
 for(const P0 of dirs){ // P=u u^T with u=k×v makes p k=0.
  const u=cross(k,P0);if(u.every(x=>x===0))continue;
  const P=outer(u,u);
  for(const b of [-3,-2,-1,0,1,2]){
   const dC=dot(C,add(scl(P,2),scl(I,b*tr(P))));
   fail(dC===-(2+2*b)*q*tr(P),"scalar kinetic conservation");
   fail((b===-1)===(dC===0),"uniqueness");
   if(b!==-1)nonzeroControls++;conservationCases++;
  }
 }
}
// Six icosahedral unoriented axes: (0,±1,phi), (±1,phi,0), (phi,0,±1).
const phi=(1+Math.sqrt(5))/2, axes=[[0,1,phi],[0,-1,phi],[1,phi,0],[-1,phi,0],[phi,0,1],[phi,0,-1]].map(unit);
const missing=axes.map(n=>scl(sub(outer(n,n),scl(I,1/3)),Math.sqrt(1.5))).map(coords);
let simplexErr=0,tightErr=0;
for(let i=0;i<6;i++)for(let j=0;j<6;j++){
 simplexErr=Math.max(simplexErr,Math.abs(dot(missing[i],missing[j])-(i===j?1:-.2)));
}
for(let i=0;i<5;i++)for(let j=0;j<5;j++){
 const z=missing.reduce((s,b)=>s+b[i]*b[j],0);
 tightErr=Math.max(tightErr,Math.abs(z-(i===j?1.2:0)));
}
fail(simplexErr<1e-13&&tightErr<1e-13,"six simplex");
let aggregateErr=0;
for(let i=0;i<4000;i++){
 const k=unit([2*rnd()-1,2*rnd()-1,2*rnd()-1]),u=unit(cross(k,Math.abs(k[0])<.8?[1,0,0]:[0,1,0])),v=cross(k,u);
 const pp=[scl(sub(outer(u,u),outer(v,v)),1/Math.sqrt(2)),scl(add(outer(u,v),outer(v,u)),1/Math.sqrt(2))].map(coords);
 for(let i=0;i<2;i++)for(let j=0;j<2;j++){
  const R=pp[i].reduce((s,x,t)=>s+x*pp[j][t],0)-missing.reduce((s,b)=>s+dot(pp[i],b)*dot(pp[j],b),0)/6;
  aggregateErr=Math.max(aggregateErr,Math.abs(R-(i===j?.8:0)));
 }
}
fail(aggregateErr<1e-13,"all-axis aggregate");
const n=6,N=n*n,idx=(i,j)=>i*n+j;
// Exact local lock energy scaled by four.
function lock4(F){
 let a=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const diff=[];for(let k=0;k<n;k++)if(k!==i&&k!==j)diff.push(F[idx(i,k)]-F[idx(j,k)]);
  a+=4*dot(diff,diff)-diff.reduce((s,x)=>s+x,0)**2;
 }
 return a;
}
function lockFormula4(F){
 const cols=Array.from({length:n},(_,j)=>Array.from({length:n},(_,i)=>F[idx(i,j)]).reduce((s,x)=>s+x,0));
 let as=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)as+=(F[idx(i,j)]-F[idx(j,i)])**2;
 return 20*dot(F,F)-4*dot(cols,cols)-as;
}
let lockRandom=0;const Fb=[];
for(let i=0;i<n;i++){
 const kept=Array.from({length:n},(_,k)=>k).filter(k=>k!==i);const anchor=kept.pop();
 for(const j of kept){
  const F=Array(N).fill(0);F[idx(i,j)]=1;F[idx(i,anchor)]=-1;Fb.push(F);
 }
}
fail(Fb.length===24,"lock dimension");
for(let z=0;z<1000;z++){
 const c=Fb.map(_=>Math.floor(rnd()*21)-10);
 const F=Fb.reduce((s,b,i)=>add(s,scl(b,c[i])),Array(N).fill(0));
 fail(lock4(F)===lockFormula4(F),"pairwise vs global lock algebra");lockRandom++;
}
const G=Fb.map(A=>Fb.map(B=>dot(A,B)));
const K4=Fb.map(A=>Fb.map(B=>(lock4(add(A,B))-lock4(A)-lock4(B))/2));
const nullities=[0,18,20].map(mu=>24-rankMod(K4.map((r,i)=>r.map((x,j)=>x-mu*G[i][j]))));
fail(nullities.join(",")==="5,10,9","exact lock generalized eigenvalues");
// Five compatibility generators, h row sum0, F_i=P_i h, use integer 5*P_i h.
for(let a=0;a<5;a++){
 let h=Array(6).fill(0);h[a]=1;h[5]=-1;
 let F=Array(N).fill(0);
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j)F[idx(i,j)]=5*h[j]+h[i];
 fail(lock4(F)===0,"compatibility");
 fail(dot(F,F)===120*dot(h,h),"compatibility norm");
}
// Strong shift invariance of isotropic two-derivative potential fixes b,c,d.
let potentialChecks=0,failedAnisotropicControls=0;
for(const k of dirs2)for(const h0 of dirs){
 const h=outer(h0,h0),hk=mv(h,k),q=dot(k,k),z=dot(k,hk),t=tr(h);
 for(const xi of dirs){
  const s=dot(k,xi),a=2,b=-4,c=4,d=-2;
  const variation=(2*a+b)*q*dot(xi,hk)+(b+c)*s*z+(c+2*d)*q*s*t;
  fail(variation===0,"strong shift invariance");
  const bad=(2*a+b+1)*q*dot(xi,hk)+(b+1+c)*s*z+(c+2*d)*q*s*t;
  if(bad!==0)failedAnisotropicControls++;
  potentialChecks++;
 }
}
const result={simplexErr,tightErr,aggregateErr,aggregateDirections:4000,lockRandom,lockNullities:nullities,potentialChecks,failedAnisotropicControls,singularCandidates,quadraticCertificate:cert,determinant:det.toString(),rank:15,rank4RandomForms:2000,randomMinSpread,optimalDirectionTests:20000,optimalRandomMin:minSample,optimalRandomMax:maxSample,optimalExactAxis:exactAxis,omissionCases,omissionWitnesses,tracefreeCases,fullCases,conservationCases,nonzeroControls};
console.log(JSON.stringify(result,null,2));
