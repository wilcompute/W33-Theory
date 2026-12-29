// Weak-measurement recovery: continuum optimum, finite adaptive tests, exact collinear sum.
const assert=(x,m)=>{if(!x)throw Error(m)};
const cosh=Math.cosh,sinh=Math.sinh,acosh=x=>Math.acosh(Math.max(1,x)),exp=Math.exp;
const a0=Math.sqrt(2/Math.PI);
function erfc(x){ // Numerical Recipes rational exponential approximation, <=~1.2e-7 relative
 if(x<0)return 2-erfc(-x);
 const t=1/(1+.5*x);
 return t*exp(-x*x-1.26551223+t*(1.00002368+t*(.37409196+t*(.09678418+t*(-.18628806+t*(.27886807+t*(-1.13520398+t*(1.48851587+t*(-.82215223+t*.17087277)))))))));
}
const Phi=x=>.5*erfc(-x/Math.SQRT2);
function v(t,r){
 if(t===0)return exp(-Math.abs(r));
 r=Math.abs(r);const q=Math.sqrt(t);
 return exp(t/2-r)*Phi((r-t)/q)+exp(t/2+r)*Phi((-r-t)/q);
}
function step(r,eta,u){
 if(Math.abs(u-1)<1e-14)return [Math.abs(r-eta),r+eta];
 const x=cosh(r)*cosh(eta),d=sinh(r)*sinh(eta)*u;
 return [acosh(x-d),acosh(x+d)];
}
let seed=20261229;
const rnd=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/4294967296};
let maxConvexViolation=0,maxTaylorExcess=0,maxRadialLipschitz=0,maxAngularLipschitz=0;
for(let j=0;j<10000;j++){
 const t=10**(-2+3*rnd()),r=5*rnd(),eta=Math.sqrt(t)*(.01+.8*rnd()),u=rnd();
 const a=step(r,eta,u),b=step(r,eta,1),sm=z=>(v(t,z[0])+v(t,z[1]))/2;
 maxConvexViolation=Math.max(maxConvexViolation,sm(a)-sm(b));
 maxTaylorExcess=Math.max(maxTaylorExcess,Math.abs(sm(b)-v(t+eta*eta,r))-Math.sqrt(6)*eta**4/(6*t**1.5));
 const r2=r+.01*rnd(),p2=step(r2,eta,u),th=Math.acos(u),th2=Math.min(Math.PI/2,th+.01*rnd()),p3=step(r,eta,Math.cos(th2));
 for(let k=0;k<2;k++){
  maxRadialLipschitz=Math.max(maxRadialLipschitz,Math.abs(p2[k]-a[k])-Math.abs(r2-r));
  maxAngularLipschitz=Math.max(maxAngularLipschitz,Math.abs(p3[k]-a[k])-sinh(eta)*Math.abs(th2-th));
 }
}
assert(maxConvexViolation<7e-7 && maxTaylorExcess<7e-7 && maxRadialLipschitz<1e-8 && maxAngularLipschitz<1e-8,"heat control");
function collinear(m,eta){ // exact binomial sum, weights normalized around mode
 let mid=Math.floor(m/2),num=exp(-eta*Math.abs(2*mid-m)),den=1,w=1;
 for(let k=mid+1;k<=m;k++){w*=(m-k+1)/k;den+=w;num+=w*exp(-eta*Math.abs(2*k-m))}
 w=1;for(let k=mid-1;k>=0;k--){w*=(k+1)/(m-k);den+=w;num+=w*exp(-eta*Math.abs(2*k-m))}
 return num/den/Math.pow(cosh(eta),m);
}
function dp(m,eta,R,A){
 // Approximate Bellman control on radial lattice; exact outer value e^-r cosh(eta)^k for r>=k eta.
 const dr=eta/R, Kmax=m*R, nAngles=A+1,sz=(Kmax+1)*nAngles*2;
 const pos=new Float64Array(sz),ev=new Float64Array(sz);
 for(let i=0;i<=Kmax;i++)for(let j=0;j<=A;j++){
  const p=step(i*dr,eta,Math.cos((Math.PI/2)*j/A)),b=2*(i*nAngles+j);
  for(let z=0;z<2;z++){pos[b+z]=p[z]/dr;ev[b+z]=exp(-p[z]);}
 }
 let prev=new Float64Array(1);prev[0]=1;let factor=1;
 for(let k=1;k<=m;k++){
  const next=new Float64Array(k*R+1),bound=(k-1)*R;
  const get=p=>{const x=pos[p];if(x>=bound)return ev[p]*factor;const i=Math.floor(x),f=x-i;return (1-f)*prev[i]+f*prev[i+1]};
  for(let i=0;i<next.length;i++){
   let best=-1;for(let j=0;j<=A;j++){const b=2*(i*nAngles+j);best=Math.max(best,(get(b)+get(b+1))/2)}next[i]=best;
  }
  prev=next;factor*=cosh(eta);
 }
 // 1-Lipschitz value, piecewise-linear interpolation err <=dr/2; nearest angle grid <=π/(4A)*sinhη.
 const err=m*(dr/2+sinh(eta)*Math.PI/(4*A))/factor;
 return {recovery:prev[0]/factor,gridErrorBound:err,gridSteps:R,angles:A+1};
}
const dpRows=[],colRows=[];
for(const T of [.25,1,4,9]){
 const limit=erfc(Math.sqrt(T/2));
 for(const m of [4,8,16,32,64,128]){
  const eta=Math.sqrt(T/m);
  const y=dp(m,eta,m<=32?64:32,80),c=collinear(m,eta);
  assert(y.recovery>=c-1e-8 && y.recovery<=Math.pow(cosh(eta),-m)+1e-9,"DP bounds");
  assert(y.recovery<=limit+4*eta+1e-7,"refinement error");
  dpRows.push({T,m,eta,limit,collinear:c,...y,gain:y.recovery-c});
 }
 for(const m of [2,3,8,9,32,33,128,129,512,513,2048,2049,8192]){
  const eta=Math.sqrt(T/m),c=collinear(m,eta);
  assert(Math.abs(c-limit)<4*eta+T*eta*eta/12+1e-7,"collinear refinement");
  colRows.push({T,m,eta,limit,collinear:c,error:c-limit,scaledError:(c-limit)/eta});
 }
}
const refine=[];
for(const [T,m] of [[1,8],[1,32],[4,8],[4,32]]){
 const eta=Math.sqrt(T/m),lo=dp(m,eta,32,40),hi=dp(m,eta,128,160);
 refine.push({T,m,lo:lo.recovery,hi:hi.recovery,delta:hi.recovery-lo.recovery});
}
const adapt=[];
for(const T of [.25,1,4])for(const B of [12,18,24,30]){
 let leaves=0,qmass=0,pmass=0,rec=0,meanC=0,maxBudget=0,maxStrength=0,minM=Infinity,maxM=0;
 const visit=(r,M,left,hist,depth,p)=>{
   if(left===0){leaves++;qmass+=p;pmass+=p*cosh(r)/M;rec+=p*exp(-r)/M;meanC+=p/M;minM=Math.min(minM,M);maxM=Math.max(maxM,M);return;}
   let k=Math.min(left,1+((hist+depth*7)%4));const eta=Math.sqrt(T*k/B),u=.5+.5*Math.cos(hist%13+depth*.7),z=step(r,eta,u);
   maxStrength=Math.max(maxStrength,eta);
   visit(z[0],M*cosh(eta),left-k,(hist*2)%65521,depth+1,p/2);
   visit(z[1],M*cosh(eta),left-k,(hist*2+1)%65521,depth+1,p/2);
 };
 visit(0,1,B,0,0,1);
 assert(Math.abs(qmass-1)<1e-8&&Math.abs(pmass-1)<1e-8,"variable schedule measures");
 assert(minM>=exp(T/2-maxStrength**2*T/12)-1e-11 &&maxM<=exp(T/2)+1e-11,"M path bounds");
 adapt.push({T,B,leaves,qmass,pmass,rec,meanC,minM,maxM,maxStrength,limit:erfc(Math.sqrt(T/2))});
}
const out={heatChecks:{samples:10000,maxConvexViolation,maxTaylorExcess,maxRadialLipschitz,maxAngularLipschitz},dpRows,colRows,refine,adapt,variableLeaves:adapt.reduce((x,y)=>x+y.leaves,0)};
if(typeof console!=="undefined")console.log(JSON.stringify(out,null,2));
