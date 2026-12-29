// dec29a_gravity.js -- standalone Node.js; no dependencies.
'use strict';
const assert=require('node:assert/strict');
const dot=(a,b)=>a.reduce((q,x,i)=>q+x*b[i],0);
const scale=(c,a)=>a.map(x=>c*x), add=(a,b)=>a.map((x,i)=>x+b[i]);
const mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j)));
const outer=(a,b)=>mat(a.length,b.length,(i,j)=>a[i]*b[j]);
const plus=(a,b)=>a.map((r,i)=>add(r,b[i]));
const times=(c,a)=>a.map(r=>scale(c,r));
const trace=a=>a.reduce((s,r,i)=>s+r[i],0);
const frob=(a,b)=>a.reduce((s,r,i)=>s+dot(r,b[i]),0);
const norm=a=>Math.sqrt(dot(a,a));
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const apply=(a,b)=>a.map(r=>dot(r,b));
const id=n=>mat(n,n,(i,j)=>+(i===j));
const maxAbs=a=>Math.max(...a.flat(Infinity).map(Math.abs));
let seed=13929;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296*2-1;}
function calc(kv,w,g,rho,j1,j2,s1,s2,s3){
 const k=norm(kv),n=scale(1/k,kv),helper=Math.abs(n[0])<.8?[1,0,0]:[0,1,0];
 let e=cross(n,helper); e=scale(1/norm(e),e);const f=cross(n,e);
 const j=add(scale(j1,e),scale(j2,f));
 const S=plus(plus(times(s1,outer(e,e)),times(s2,outer(f,f))),times(s3,plus(outer(e,f),outer(f,e))));
 const P=plus(id(3),times(-1,outer(n,n))), s=trace(S), STT=plus(S,times(-s/2,P)), u=w/k;
 const h=times(g*rho/k**2,P); // constrained scalar metric only
 const p=times(g/k,plus(plus(outer(n,j),outer(j,n)),times(u*rho,outer(n,n))));
 // minus-sine quadrature for p relative to cosine source: i*k*p_complex=-g*J
 const c=frob(p,p)-trace(p)**2/2+k*k*(frob(h,h)-trace(h)**2)/4-g*frob(h,S);
 const C=-g*g/(k*k)*((1-u*u)*rho*rho/2+rho*s-2*dot(j,j));
 const TT=-g*g*frob(STT,STT)/(k*k-w*w);
 // covariant conserved source built independently in global coordinates, eta=(-1,1,1,1)
 const J=add(j,scale(u*rho,n));
 const fullS=plus(plus(S,times(u,plus(outer(n,j),outer(j,n)))),times(u*u*rho,outer(n,n)));
 const T=mat(4,4,(i,j)=>i===0?(j===0?rho:J[j-1]):j===0?J[i-1]:fullS[i-1][j-1]);
 const eta=[-1,1,1,1], tr=T.reduce((q,r,i)=>q+eta[i]*r[i],0);
 let tn=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++)tn+=eta[i]*eta[j]*T[i][j]**2;
 const cov=-g*g*(tn-tr*tr/2)/(k*k-w*w);
 const ward=apply(T,[-w,...kv]);
 const hGauge=apply(h,n),pTrace=trace(p)-dot(n,apply(p,n));
 const constraint=[k*k*trace(h)-2*g*rho,...add(scale(k,apply(p,n)),scale(-g,J))];
 return {cov,computed:c+TT,C,TT,checks:[maxAbs(ward),maxAbs(hGauge),Math.abs(pTrace),maxAbs(constraint),Math.abs(c-C),Math.abs(c+TT-cov)]};
}
const maxErr=Array(6).fill(0), gaugeMax=Array(3).fill(0); let accepted=0;
for(let a=0;a<2048;a++){
 const k=[rand()+.4,rand()+.3,rand()+.1]; if(norm(k)<.1)k[0]+=1;
 const w=norm(k)*(.15+rand()*1.9); if(Math.abs(w*w/norm(k)**2-1)<.05)continue;
 accepted++; const out=calc(k,w,.7,...Array.from({length:6},()=>rand()*2));
 const h=mat(3,3,(i,j)=>0);for(let i=0;i<3;i++)for(let j=i;j<3;j++)h[i][j]=h[j][i]=rand();
 const hk=apply(h,k),kk=dot(k,k),tr=trace(h);
 const gradient=times(.5,plus(plus(times(kk,plus(h,times(-tr,id(3)))),times(-1,plus(outer(hk,k),outer(k,hk)))),plus(times(dot(k,hk),id(3)),times(tr,outer(k,k)))));
 const Rgrad=plus(times(kk,id(3)),times(-1,outer(k,k)));
 const p=mat(3,3,(i,j)=>0);for(let i=0;i<3;i++)for(let j=i;j<3;j++)p[i][j]=p[j][i]=rand();
 const hdot=plus(times(2,p),times(-trace(p),id(3)));
 const checks=[maxAbs(apply(gradient,k)),maxAbs(apply(Rgrad,k)),Math.abs(frob(Rgrad,hdot)+2*dot(k,apply(p,k)))];
 checks.forEach((x,i)=>gaugeMax[i]=Math.max(gaugeMax[i],x));
 out.checks.forEach((x,i)=>maxErr[i]=Math.max(maxErr[i],x));
}
assert(maxAbs(maxErr)<1e-10&&maxAbs(gaugeMax)<1e-10);
const axis=[0,0,2], staticBasis=id(6), kernel=mat(6,6,(i,j)=>{
 const f=x=>calc(axis,0,1,...x).computed;
 return (f(add(staticBasis[i],staticBasis[j]))-f(staticBasis[i])-f(staticBasis[j]))/2;
});
const expected=mat(6,6,(i,j)=>{
 // six basis ordering rho,jx,jy,Sxx,Syy,Sxy; multiply by -g²/k² afterwards.
 const K=[[.5,0,0,.5,.5,0],[0,-2,0,0,0,0],[0,0,-2,0,0,0],[.5,0,0,.5,-.5,0],[.5,0,0,-.5,.5,0],[0,0,0,0,0,2]];
 return -K[i][j]/4;
});
assert(maxAbs(plus(kernel,times(-1,expected)))<1e-13);
// static six-channel echo using finite-dimensional oscillator Hilbert-space RK4 replay
// H=p²+k²q²/4-g q S, q=(a+a†)/sqrt(k), vacuum energy k/2 subtracted,
// beta=g*S/k^(3/2); C fixed by the constraints, not fit.
function echo(k,g,source,C,t,N=22,steps=4096){
 let re=Array(N).fill(0),im=Array(N).fill(0);re[0]=1;
 const dt=t/steps, b=-g*source/Math.sqrt(k);
 const rhs=(r,i)=>{
  let R=Array(N).fill(0),I=Array(N).fill(0);
  for(let a=0;a<N;a++){
   const d=k*a+C;
   R[a]=d*i[a]+(a?b*Math.sqrt(a)*i[a-1]:0)+(a<N-1?b*Math.sqrt(a+1)*i[a+1]:0);
   I[a]=-d*r[a]-(a?b*Math.sqrt(a)*r[a-1]:0)-(a<N-1?b*Math.sqrt(a+1)*r[a+1]:0);
  }return [R,I];
 };
 for(let s=0;s<steps;s++){
  let [a,b1]=rhs(re,im),[c,d]=rhs(add(re,scale(dt/2,a)),add(im,scale(dt/2,b1)));
  let [e,f]=rhs(add(re,scale(dt/2,c)),add(im,scale(dt/2,d)));
  let [h,j]=rhs(add(re,scale(dt,e)),add(im,scale(dt,f)));
  re=add(re,scale(dt/6,add(add(a,scale(2,c)),add(scale(2,e),h))));
  im=add(im,scale(dt/6,add(add(b1,scale(2,d)),add(scale(2,f),j))));
 }
 const B=g*g*source*source/k**3, mag=Math.exp(-B*(1-Math.cos(k*t))),phase=-C*t+k*B*t-B*Math.sin(k*t);
 const exact=[mag*Math.cos(phase),mag*Math.sin(phase)];
 return {observed:[re[0],im[0]],exact,err:Math.hypot(re[0]-exact[0],im[0]-exact[1]),normError:Math.abs(dot(re,re)+dot(im,im)-1)};
}
const echoCases=[];
for(const C of [-.25,0,.4])for(const t of [.13,Math.PI/2,Math.PI]){
 const ans=echo(2,1,.9,C,t);assert(ans.err<1e-8&&ans.normError<1e-8);echoCases.push({C,t,...ans});
}
// Controlled phase reciprocity: two coherent binary static source labels, at one recurrence.
// A=mass, B=trace-stress; contact cross phase survives with zero visibility loss.
const r=calc(axis,0,.1,1,0,0,0,0,0).computed;
const z=calc(axis,0,.1,0,0,0,.5,.5,0).computed;
const rz=calc(axis,0,.1,1,0,0,.5,.5,0).computed;
const delta=rz-r-z, phase=-Math.PI*delta;
const entanglementConcurrence=Math.abs(Math.sin(phase/2));
assert(Math.abs(delta+.01/4)<1e-14&&entanglementConcurrence>0);
// Laurent lattice scalar-charge locality: exact translation moments and local generators.
const poly=(entries)=>{const m=new Map();for(const [r,v] of entries){const k=r.join(',');m.set(k,(m.get(k)||0)+v);}return [...m].filter(([k,v])=>v).map(([k,v])=>[k.split(',').map(Number),v]);}
const mulPoly=(a,b)=>poly(a.flatMap(([r,v])=>b.map(([s,w])=>[add(r,s),v*w])));
const moment=P=>P.reduce((acc,[r,v])=>add(acc,[v,...scale(v,r)]),[0,0,0,0]);
const Ds=id(3).map(e=>[[e,1],[[0,0,0],-1]]);
const hopMoments=Ds.map(moment),localGenerators=Ds.flatMap(a=>Ds.map(b=>mulPoly(a,b)));
assert(hopMoments.every((m,i)=>m[0]===0&&m[i+1]===1));
assert(localGenerators.every(x=>moment(x).every(v=>v===0)));
console.log(JSON.stringify({locality:{hopMoments,localGeneratorMoments:localGenerators.map(moment)},randomSourceAttempts:2048,randomSourceTests:accepted,maxErr,gaugeMax,kernel,covarianceKernel:times(-4,kernel),echoCases,controlledPhase:{delta,phase,entanglementConcurrence}},null,2));

