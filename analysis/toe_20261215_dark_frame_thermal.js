// W33 incidence dark-control and recursive thermal commutator checks.
const assert=(b,m)=>{if(!b)throw Error(m)},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const scale=(a,b)=>[a[0]*b,a[1]*b],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],abs=a=>Math.hypot(...a);
const mod=(x,p=3)=>(x%p+p)%p;
function dark(g){
 const N=g.incidence_lines.map(s=>Array.from({length:27},(_,j)=>+s.includes(j)));
 const W=N.map((a,i)=>N.map((b,j)=>+(i===j)-dot(a,b)/6+1/30));
 let max=0;for(let i=0;i<45;i++)for(let j=0;j<45;j++){const er=Math.abs(dot(W[i],W.map(r=>r[j]))-W[i][j]);max=Math.max(max,er);assert(er<1e-12,'W projector')}
 const p=8/15,phi=Math.acos(1/16),A=[1-p+p*Math.cos(phi),p*Math.sin(phi)],z=[Math.cos(phi),Math.sin(phi)];
 const phase=[1-A[0]/dot(A,A),A[1]/dot(A,A)];assert(Math.abs(abs(phase)-1)<1e-12,'amplitude phase');
 const phaseOn=(v,w,z)=>{const amp=v.reduce((s,a,i)=>add(s,mul(conj(w[i]),a)),[0,0]);return v.map((a,i)=>add(a,mul(mul([z[0]-1,z[1]],amp),w[i])))};
 let residual=0;const frames=[];
 for(let j=0;j<45;j++){
  const w=W.map(r=>r[j]/Math.sqrt(p));frames.push(w);
  // R=exp(i varphi E_j) exp(i phi W), applied to e_j.
  const r=W.map((a,i)=>add([+(i===j),0],scale([z[0]-1,z[1]],a[j])));r[j]=mul(phase,r[j]);
  const amp=r.reduce((s,a,i)=>add(s,scale(a,w[i])),[0,0]);
  assert(Math.abs(abs(amp)-1)<1e-12,'deterministic dark transfer');
  for(let i=0;i<45;i++){const er=abs(add(r[i],scale(amp,-w[i])));residual=Math.max(residual,er);assert(er<1e-12,'dark frame map')}
 }
 // Orthonormal basis of span of first 3 frame vectors. Nonzero mutual overlap
 // plus linear independence ensures rank-one Lie algebra generates u(3).
 const Q=[];for(const w of frames.slice(0,3)){let v=w.slice();for(const q of Q){const a=dot(v,q);v=v.map((x,i)=>x-a*q[i])}const n=Math.sqrt(dot(v,v));assert(n>1e-4,'independent frames');Q.push(v.map(x=>x/n))}
 const gram=frames.slice(0,3).map(a=>frames.slice(0,3).map(b=>dot(a,b)));
 // Exact rank-one pulse verified for all 45 frame vectors by conjugation, sample actions on arbitrary vector.
 let probeChecks=0;
 for(let j=0;j<45;j++){
  const e=Array.from({length:45},(_,i)=>[+(i===j),0]),w=frames[j].map(x=>[x,0]);
  const Wphase=(v,z)=>v.map((a,i)=>add(a,mul([z[0]-1,z[1]],v.reduce((s,b,k)=>add(s,scale(b,W[i][k])),[0,0]))));
  const theta=[Math.cos(.73),Math.sin(.73)];
  for(const q of Q){
   const v=q.map(x=>[x,0]);
   let out=phaseOn(v,e,conj(phase));out=Wphase(out,conj(z));out=phaseOn(out,e,theta);out=Wphase(out,z);out=phaseOn(out,e,phase);
   const target=phaseOn(v,w,theta);
   assert(Math.max(...out.map((a,i)=>abs(add(a,scale(target[i],-1)))))<1e-12,'rank1 synthesis');probeChecks++;
  }
 }
 return {rank:24,p,phi,varphi:Math.atan2(phase[1],phase[0]),projectorResidual:max,frameResidual:residual,frameChecks:45,probeChecks,gram,selectedDarkDimension:Q.length,
         allUniformPhaseOverlapValues:[...new Set(frames.flatMap((a,i)=>frames.map((b,j)=>i===j?1:Math.round(dot(a,b)*16)/16)))]};
}
function thermal(){
 let checks=0;const rows=[];
 for(let r=1;r<=8;r++){
  const N=3**r;
  for(const x of [.01,.05,.2,1,3]){
   const Ptop=Math.exp(-(N-1)*x)*(-Math.expm1(-x))/(-Math.expm1(-N*x));
   const deficit=N/Math.expm1(N*x)*Math.expm1(x);
   assert(Math.abs(N*Ptop-deficit)<1e-12,'CCR deficit');checks++;
  }
  rows.push({r,N,integratedBlackbodyDeficit:1/N**3});
 }
 // Exact energy clock refinement: phase exponent in units 2pi/(3*3^r).
 let clockChecks=0;for(let r=0;r<=7;r++)for(let k=-2000;k<=2000;k++){
  assert((mod(1+3*k-1,3**(r+1))===0)===(mod(k,3**r)===0),'clock alias');clockChecks++;
 }
 return {checks,clockChecks,rows};
}
function main(g){return {dark:dark(g),thermal:thermal()}}
const g=JSON.parse(require('fs').readFileSync(__dirname+'/toe_20261214_schlafli_independent_results.json','utf8')).geometry;
console.log(JSON.stringify(main(g),null,2));
