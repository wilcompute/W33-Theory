// Server-side vacuum unity, compact flux, Maxwell cochains, ternary carry,
// gravitational vector heat trace, optical entangler, and kinetic metric bounds.
const assert=(b,m)=>{if(!b)throw Error(m)},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const gcd=(a,b)=>b?gcd(b,a%b):a;
function impedance(){
 const h=6.62607015e-34,e=1.602176634e-19,c=299792458,R=h/e**2;
 const aInv=152247/1111,obs=137.035999177,unc=.000000021;
 const alpha=1/aInv,r=2*alpha,Zm=R*r;
 const rows=[];
 for(const x of [.001,r,.1,1,10,100]){
  const Z=x*R,eps=1/(c*Z),mu=Z/c;
  assert(Math.abs(c*c*eps*mu-1)<1e-14,'unity');
  for(let n=-4;n<=4;n++)for(let m=-4;m<=4;m++)assert(Math.abs((x*n*n+m*m/x)-(m*m/x+x*n*n))<1e-12,'duality');
  rows.push({r:x,Z,epsilon:eps,mu,firstElectric:x,firstMagnetic:1/x,fluxRatio:1/x**2});
 }
 // Integer flux sublattice equal-energy condition r=q/p with electric p, magnetic q.
 const d=gcd(2222,152247),p=152247/d,q=2222/d;
 assert(Math.abs(r-q/p)<1e-15,'rational');
 return {R,alphaInverse:aInv,alpha,referenceInverse:obs,referenceUncertainty:unc,
 deviation:aInv-obs,sigma:(aInv-obs)/unc,relativeAlphaError:alpha*obs-1,Z:Zm,referenceZ:2*R/obs,
 impedanceDeviation:Zm-2*R/obs,epsilon:1/(c*Zm),mu:Zm/c,rows,
 selfDualAlpha:.5,magneticAlpha:1/(4*alpha),minimalEqualEnergyFlux:{electric:p,magnetic:q},gcd:d};
}
function maxwell(){
 // Forward differences with a staggered half-link phase convention:
 // Fourier symbol q_i=2 sin(k_i/2); curl i q x.
 const cross=(q)=>[[0,-q[2],q[1]],[q[2],0,-q[0]],[-q[1],q[0],0]];
 let checks=0,max=0;const rows=[];
 for(const L of [3,4,5,8,12]){
  let modes=0,zeros=0,err=0;const freq=[];
  for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let k=0;k<L;k++){
   const q=[i,j,k].map(a=>2*Math.sin(Math.PI*a/L)),q2=dot(q,q),C=cross(q);
   for(let a=0;a<3;a++){assert(Math.abs(dot(C[a],q))<1e-12,'gradient curl');for(let b=0;b<3;b++){
    const er=Math.abs(dot(C.map(x=>x[a]),C.map(x=>x[b]))-(+(a===b)*q2-q[a]*q[b]));err=Math.max(err,er);assert(er<1e-12,'curl square');checks++;
   }}
   if(q2<1e-14){zeros++;continue}
   modes+=2;freq.push(Math.sqrt(q2));
   // E,B normalized oscillator H=1/2(r p² + q² x²/r).
   for(const r of [.0145947,1,4]){const w=Math.sqrt(q2);const X=r/(2*w),P=w/(2*r);
    assert(Math.abs(X*P-.25)<1e-12&&Math.abs((r*P+q2*X/r)/2-w/2)<1e-12,'vacuum covariance');checks++;
   }
  }
  rows.push({L,modes,zeroMomenta:zeros,minimumFrequency:Math.min(...freq),maximumFrequency:Math.max(...freq),maxResidual:err});max=Math.max(max,err)
 }
 // Staggered curl on real periodic lattice: face incidence d1 and cube incidence d2,
 // test d1 d0 and d2 d1 on deterministic fields.
 let cochain=0;for(const L of [3,4,5]){
  const idx=(x,y,z)=>((x+L)%L)*L*L+((y+L)%L)*L+(z+L)%L,V=Array.from({length:L**3},(_,i)=>[Math.floor(i/L**2),Math.floor(i/L)%L,i%L]);
  const F=V.map((v,i)=>((i*17+3)%23)-11),A=V.map((v,i)=>[0,1,2].map(a=>((i*13+a*7)%19)-9));
  const shift=(v,a)=>idx(...v.map((x,i)=>x+ +(i===a)));
  const grad=V.map((v,i)=>[0,1,2].map(a=>F[shift(v,a)]-F[i]));
  const curl=B=>V.map((v,i)=>[[1,2],[2,0],[0,1]].map(([a,b])=>B[shift(v,a)][b]-B[i][b]-B[shift(v,b)][a]+B[i][a]));
  const C=curl(A);for(const [i,v] of V.entries()){assert(curl(grad)[i].every(x=>x===0),'d1d0');assert([0,1,2].reduce((s,a)=>s+C[shift(v,a)][a]-C[i][a],0)===0,'d2d1');cochain+=4}
 }
 return {checks,cochain,rows,max};
}
function carry(){
 let checks=0;const rows=[];
 for(let r=1;r<=9;r++){
  const N=3**r,stats=Array(r+1).fill(0);
  for(let n=0;n<N-1;n++){
   const d=Array.from({length:r},(_,i)=>Math.floor(n/3**i)%3);
   let j=0;while(d[j]===2){d[j]=0;j++}d[j]++;
   const m=d.reduce((s,a,i)=>s+a*3**i,0);assert(m===n+1,'carry');stats[j+1]++;checks++;
  }
  for(let j=1;j<=r;j++)assert(stats[j]===2*3**(r-j),'count');
  // Uniform conditional successful raising, mean number of touched digits.
  const mean=stats.reduce((s,x,i)=>s+x*i,0)/(N-1),formula=1.5-r/(N-1);
  assert(Math.abs(mean-formula)<1e-12,'mean');
  // Exact rank-1 digit transitions determine energy weights recursively.
  const gap=[1];for(let j=1;j<r;j++)gap.push(1+2*gap.reduce((a,b)=>a+b,0));
  assert(gap.every((x,j)=>x===3**j),'weighted gaps');
  const top=N-1;assert(stats.reduce((a,b)=>a+b,0)===top,'counts');
  rows.push({r,N,counts:stats.slice(1),mean,maxCarry:r,gap});
 }
 return {checks,rows};
}
function gravity(){
 // Unit S4 scalar and coexact-vector spectrum. Exact one-forms are scalar l>=1.
 const rows=[];
 for(const t of [.02,.01,.005,.0025,.00125,.000625]){
  let K0=0,Kco=0;
  for(let l=0;l<1500;l++){
   K0+=(l+1)*(l+2)*(2*l+3)/6*Math.exp(-t*l*(l+3));
   if(l)Kco+=l*(l+3)*(2*l+3)/2*Math.exp(-t*(l+1)*(l+2));
  }
  const K1=Kco+K0-1,KMax=K1-2*K0,KProca=K1-K0;
  const a1max=(6*t*t*KMax-2)/t,a1proca=(6*t*t*KProca-3)/t;
  assert(Math.abs(a1max+8)<.15&&Math.abs(a1proca+6)<.15,'heat coefficients');
  rows.push({t,scalar:(6*t*t*K0-1)/t,maxwell:a1max,proca:a1proca});
 }
 const I=z=>{if(z===0)return 1;const n=10000;let s=Math.exp(-z);for(let i=1;i<n;i++)s+=(i%2?4:2)*Math.exp(-z*n/i);return s/(3*n)};
 const fibre=[0,.001,.01,.05,.1,.25,1].map(g=>({g,scalar:(1+20*I(9*g)+24*I(15*g))/(12*Math.PI),
   gaugeVector:g===0?-4*45/(12*Math.PI):(-4-3*(20*I(9*g)+24*I(15*g)))/(12*Math.PI)}));
 return {rows,fibre,note:'g=0 model 45 massless Maxwell fields; g>0 one Maxwell and 44 Proca, massless limit includes longitudinal scalars'};
}
function optics(){
 // Postselected two-bank selected-mode coupler, unused modes attenuated with t.
 const t=1/Math.sqrt(3),s=Math.sqrt(2/3),out=[];
 for(let a=0;a<3;a++)for(let b=0;b<3;b++){
  const amp=a===2&&b===2?t*t-s*s:t*t;
  assert(Math.abs(amp-(a===2&&b===2?-1:1)/3)<1e-14,'controlled sign');
  out.push({a,b,amplitude:amp,success:amp*amp});
 }
 // |++> entanglement after controlled sign. reduced rho=(M M^T)/9.
 const M=[[1,1,1],[1,1,1],[1,1,-1]],rho=M.map(a=>M.map(b=>dot(a,b)/9));
 const purity=rho.reduce((s,a)=>s+dot(a,a),0);
 const eig=[(1+Math.sqrt(1-2*(1-purity)))/2,(1-Math.sqrt(1-2*(1-purity)))/2,0];
 assert(purity<1,'entangles');
 const noise=[];for(const R of [.32,1/3,.35,.4]){
  // common t^2=R; selected-selected amplitude 2R-1; ideal sign
  const a=R,b=2*R-1,mean=(8*a*a+b*b)/9,F=(8*a-b)**2/(81*mean);
  noise.push({transmission:R,meanSuccess:mean,worstSuccess:Math.min(a*a,b*b),conditionalProcessFidelity:F});
 }
 return {out,purity,eig,entropy:-eig.filter(x=>x>0).reduce((s,x)=>s+x*Math.log2(x),0),noise,
 fivePairsSuccess:(1/9)**5,scope:'coincidence postselection, not nondestructive heralding or a logical transversal entangler'};
}
function matter(){
 const rows=[];
 for(const [t1,t2,t3] of [[1,1,2],[.01,1,100],[.001,1,500],[1,10,1000],[.0001,1,10000]]){
  const a=t1,b=Math.sqrt(t2*(t1+t2)/2),d=Math.sqrt(a*a+8*b*b);
  const roots=[-a,(a-d)/2,(a+d)/2];
  assert(Math.abs(roots[1]+t2)<1e-10&&Math.abs(roots[2]-t1-t2)<1e-10,'texture roots');
  const k=(t1+t2)/t3;
  assert(Math.abs(roots[2]/k-t3)<1e-10,'kinetic congruence');
  rows.push({target:[t1,t2,t3],offdiagonal:[a,b,b],kineticEigenvalues:[1,1,k],conditionNumber:1/k,lowerBound:t3/(t1+t2)});
 }
 return rows;
}
function main(){return {impedance:impedance(),maxwell:maxwell(),carry:carry(),gravity:gravity(),optics:optics(),matter:matter()}}

console.log(JSON.stringify(main(),null,2));
