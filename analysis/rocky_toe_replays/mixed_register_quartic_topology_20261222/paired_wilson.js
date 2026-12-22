// Comparative benchmark, not a native interlayer coupling or fault-tolerant gate.
// Run with: node paired_wilson.js
// Δ3=Δ4=1. Blocks have 144 relative pair-syndrome coordinates. The central
// (+++) translation acts as W=z4*z3; its phase is attached to one translation.
// Every off-diagonal block term has norm <=6t in total, so gap >=4-12t by Weyl.
// The printed residual is the Euclidean norm of the residual of the approximate
// eigenvector; with <1e-12 residual and the a priori gap it labels the lowest branch.
// Harmonic is the Fourier coefficient of W. Contrast cancels all additive fields.
// Ground branch in each exact paired-syndrome block, by resolvent iteration.
const N=12, n=N*N, idx=(u,v)=>((u+N)%N)*N+((v+N)%N);
const near = Array.from({length:n},(_,j)=>{let u=j/N|0,v=j%N;return [idx(u+1,v),idx(u-1,v),idx(u,v+1),idx(u,v-1),idx(u+1,v+1),idx(u-1,v-1)];});
const D=Array.from({length:n},(_,j)=>{let u=j/N|0,v=j%N;return 2*((u!==0)+(v!==0)+(u!==v));});
function energy(a,b,t){
  const q=2*Math.PI*(a/4+b/3), c=Math.cos(q),s=Math.sin(q);
  const R=new Float64Array(n),I=new Float64Array(n);
  let e=0;
  function adjacent(j){
    const [k,l,m,p,u,v]=near[j];
    return [R[k]+R[l]+R[m]+R[p]+c*(R[u]+R[v])-s*(I[u]-I[v]),
      I[k]+I[l]+I[m]+I[p]+c*(I[u]+I[v])+s*(R[u]-R[v])];
  }
  for(let j=0;j<70;j++){
    R[0]=1;
    for(let k=1;k<n;k++){
      const [r,i]=adjacent(k);
      R[k]=t*r/(D[k]-e); I[k]=t*i/(D[k]-e);
    }
    e=-t*adjacent(0)[0];
  }
  const res=Math.hypot(...R.map((r,k)=>{
    const [x,y]=adjacent(k);return Math.hypot((D[k]-e)*r-t*x,(D[k]-e)*I[k]-t*y);
  }));
  if(res>1e-12) throw new Error(String(res));
  return [e,res];
}
for(const t of [.12,.08,.04,.02,.01,.005]){
  const E=Array.from({length:4},(_,a)=>Array.from({length:3},(_,b)=>energy(a,b,t)));
  const e=(a,b)=>E[a][b][0], residual=Math.max(...E.flat().map(x=>x[1]));
  let harmonic=0;
  for(let a=0;a<4;a++)for(let b=0;b<3;b++)harmonic+=e(a,b)*Math.cos(2*Math.PI*(a/4+b/3))/12;
  const contrast=e(1,1)-e(1,2)-e(3,1)+e(3,2);
  const result={t, residual, harmonicOverT3:harmonic/t**3,contrastOverT3:contrast/t**3,gapLowerBound:4-12*t};
  if(typeof text==="function")text(result);else console.log(result);
}
for(let k=0;k<12;k++){
  const bound=3*Math.min(k,12-k);
  const model={r:k, shortestSteps:bound,ququartPower:k%4,qutritPower:k%3};
  if(typeof text==="function")text(model);else console.log(model);
}
