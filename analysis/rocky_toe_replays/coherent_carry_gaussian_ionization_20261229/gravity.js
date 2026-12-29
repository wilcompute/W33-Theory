// Holonomy curvature and canonical HKT residual on diagonal y,z-invariant spatial metrics.
const assert=(x,m)=>{if(!x)throw Error(m)};
const pi=Math.PI;
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0)));
const add=(A,B)=>A.map((r,i)=>r.map((v,j)=>v+B[i][j]));
const scale=(A,s)=>A.map(r=>r.map(v=>s*v));
const E=[[0,-1,0],[1,0,0],[0,0,0]],F=[[0,0,-1],[0,0,0],[1,0,0]];
const R=(a,b)=>a===0?[[Math.cos(b),-Math.sin(b),0],[Math.sin(b),Math.cos(b),0],[0,0,1]]:[[Math.cos(b),0,-Math.sin(b)],[0,1,0],[Math.sin(b),0,Math.cos(b)]];
function yz(a,b){
 let T=[R(0,a),R(1,b),R(0,-a),R(1,-b)];
 const pr=A=>(A[2][1]-A[1][2])/2;
 let C=T.reduce(mul),der=[0,0];
 for(let i=0;i<4;i++){
  let S=T.slice();S[i]=scale(mul(i%2?F:E,S[i]),i>=2?-1:1);
  der[i%2]+=pr(S.reduce(mul))
 }
 return [pr(C),...der];
}
function geo(u,v,w,a,lapse){
 let n=u.length,at=i=>(i+n)%n,D=(f,i)=>(f[at(i+1)]-f[at(i-1)])/(2*a);
 let A=u.map((x,i)=>a*Math.exp(v[i]-x)*D(v,i)),B=u.map((x,i)=>a*Math.exp(w[i]-x)*D(w,i));
 let g=[u,v,w].map(t=>t.map(()=>0)),gA=A.map(()=>0),gB=gA.slice(),V=[];
 const t=-2/(a*a);
 for(let i=0;i<n;i++){
  let j=at(i+1),k=at(i-1),x=A[j]-A[k],y=B[j]-B[k],[z,za,zb]=yz(A[i],B[i]);
  let eu=Math.exp(u[i]),ev=Math.exp(v[i]),ew=Math.exp(w[i]),l=lapse[i]*t;
  V[i]=t*(ew*Math.sin(x)/2+ev*Math.sin(y)/2+eu*z);
  g[0][i]+=l*eu*z;g[1][i]+=l*ev*Math.sin(y)/2;g[2][i]+=l*ew*Math.sin(x)/2;
  gA[i]+=l*eu*za;gB[i]+=l*eu*zb;
  gA[j]+=l*ew*Math.cos(x)/2;gA[k]-=l*ew*Math.cos(x)/2;
  gB[j]+=l*ev*Math.cos(y)/2;gB[k]-=l*ev*Math.cos(y)/2;
 }
 for(let i=0;i<n;i++){
  g[0][i]-=gA[i]*A[i]+gB[i]*B[i];
  g[1][i]+=gA[i]*A[i];g[2][i]+=gB[i]*B[i];
  let c=gA[i]*Math.exp(v[i]-u[i])/2,d=gB[i]*Math.exp(w[i]-u[i])/2;
  g[1][at(i+1)]+=c;g[1][at(i-1)]-=c;g[2][at(i+1)]+=d;g[2][at(i-1)]-=d;
 }
 return {V,g};
}
function bracket(u,v,w,p,N,M,a){
 let gn=geo(u,v,w,a,N).g,gm=geo(u,v,w,a,M).g,br=0;
 for(let i=0;i<u.length;i++){
  let V=Math.exp(u[i]+v[i]+w[i]),sum=p.reduce((s,r)=>s+r[i],0);
  for(let k=0;k<3;k++){let Kp=(2*p[k][i]-sum)/(4*V);br-=a*Kp*(M[i]*gn[k][i]-N[i]*gm[k][i])}
 }
 return br;
}
function fun(x,s){
 let uvw=[.1*s*Math.sin(x)+.06*s*Math.cos(2*x),.2*s*Math.cos(x)+.05*s*Math.sin(3*x),.13*s*Math.sin(2*x)-.08*s*Math.cos(x)];
 let d=[.1*s*Math.cos(x)-.12*s*Math.sin(2*x),-.2*s*Math.sin(x)+.15*s*Math.cos(3*x),.26*s*Math.cos(2*x)+.08*s*Math.sin(x)];
 let dd=[-.1*s*Math.sin(x)-.24*s*Math.cos(2*x),-.2*s*Math.cos(x)-.45*s*Math.sin(3*x),-.52*s*Math.sin(2*x)+.08*s*Math.cos(x)];
 let p=[.4+.3*Math.cos(x)+.1*Math.sin(3*x),.5*Math.sin(x)-.2*Math.cos(2*x),.7*Math.cos(2*x)+.1*Math.sin(x)];
 let puprime=-.3*Math.sin(x)+.3*Math.cos(3*x);
 let N=1+.3*Math.sin(x)+.2*Math.cos(2*x), M=.4+.6*Math.cos(x)+.1*Math.sin(3*x),dN=.3*Math.cos(x)-.4*Math.sin(2*x),dM=-.6*Math.sin(x)+.3*Math.cos(3*x);
 let [u,v,w]=uvw,[du,dv,dw]=d;
 let curvature=-2*Math.exp(-2*u)*(dd[1]+dd[2]+dv*dv+dw*dw-du*(dv+dw)+dv*dw);
 let target=Math.exp(-2*u)*(N*dM-M*dN)*(p.reduce((z,pk,i)=>z+pk*d[i],0)-puprime);
 return {uvw,p,N,M,curvature,target};
}
let convergence=[];
for(let s of [.5,1,2])for(let n of [16,32,64,128,256]){
 let a=2*pi/n,fs=Array.from({length:n},(_,i)=>fun(i*a,s)),[u,v,w]=[0,1,2].map(j=>fs.map(f=>f.uvw[j])),p=[0,1,2].map(j=>fs.map(f=>f.p[j])),N=fs.map(f=>f.N),M=fs.map(f=>f.M);
 let vlat=geo(u,v,w,a,N).V,err=Math.sqrt(vlat.reduce((z,V,i)=>z+(V/Math.exp(u[i]+v[i]+w[i])-fs[i].curvature)**2,0)/n);
 let br=bracket(u,v,w,p,N,M,a),target=a*fs.reduce((v,f)=>v+f.target,0);
 convergence.push({s,n,curvatureRMS:err,bracket:br,target,anomaly:Math.abs(br-target),anomalyOverA2:Math.abs(br-target)/(a*a)});
}
let witness;
{
 let n=12,a=1,u=Array(n).fill(0),v=u.slice(),w=u.slice(),p=[u.slice(),u.slice(),u.slice()],N=u.slice(),M=u.slice();
 N[0]=1;M[2]=1;p[0][2]=1;
 let br=bracket(u,v,w,p,N,M,a);assert(Math.abs(br+.25)<1e-12,'lapse anomaly');
 witness={n,a,bracket:br,nearestHKT:0};
}
// verify analytic gradient independently by finite perturbation on random smooth field
let gradError=0;
{
 let n=16,a=2*pi/n,fs=Array.from({length:n},(_,i)=>fun(i*a,1)),q=[0,1,2].map(j=>fs.map(f=>f.uvw[j])),N=fs.map(f=>f.N),G=geo(...q,a,N).g;
 function val(){return geo(...q,a,N).V.reduce((s,v,i)=>s+N[i]*v,0)}
 for(let k=0;k<3;k++)for(let i=0;i<n;i++){let old=q[k][i],h=1e-6;q[k][i]=old+h;let x=val();q[k][i]=old-h;let y=val();q[k][i]=old;gradError=Math.max(gradError,Math.abs((x-y)/(2*h)-G[k][i]));}
 assert(gradError<1e-7,'curvature gradient');
}

// Midpoint connection comparator (staggered transverse connection and nearest stencil).
function midGeo(u,v,w,a,lapse){
 let n=u.length,at=i=>(i+n)%n;
 let K=u.map((x,i)=>Math.exp((v[i]+v[at(i+1)]-x-u[at(i+1)])/2)),L=u.map((x,i)=>Math.exp((w[i]+w[at(i+1)]-x-u[at(i+1)])/2));
 let A=K.map((x,i)=>x*(v[at(i+1)]-v[i])),B=L.map((x,i)=>x*(w[at(i+1)]-w[i]));
 let g=[u,v,w].map(t=>t.map(()=>0)),gA=A.map(()=>0),gB=gA.slice(),V=[],t=-2/a**2;
 for(let i=0;i<n;i++){
  let j=at(i-1),x=A[i]-A[j],y=B[i]-B[j],[z,za,zb]=yz((A[i]+A[j])/2,(B[i]+B[j])/2);
  let eu=Math.exp(u[i]),ev=Math.exp(v[i]),ew=Math.exp(w[i]),l=lapse[i]*t;
  V[i]=t*(ew*Math.sin(x)+ev*Math.sin(y)+eu*z);
  g[0][i]+=l*eu*z;g[1][i]+=l*ev*Math.sin(y);g[2][i]+=l*ew*Math.sin(x);
  gA[i]+=l*(eu*za/2+ew*Math.cos(x));gA[j]+=l*(eu*za/2-ew*Math.cos(x));
  gB[i]+=l*(eu*zb/2+ev*Math.cos(y));gB[j]+=l*(eu*zb/2-ev*Math.cos(y));
 }
 for(let i=0;i<n;i++){
  let j=at(i+1),c=gA[i],d=gB[i];
  for(let k of [i,j]){g[0][k]-=(c*A[i]+d*B[i])/2;g[1][k]+=c*A[i]/2;g[2][k]+=d*B[i]/2}
  g[1][j]+=c*K[i];g[1][i]-=c*K[i];g[2][j]+=d*L[i];g[2][i]-=d*L[i];
 }
 return {V,g};
}
function midBracket(u,v,w,p,N,M,a){
 let gn=midGeo(u,v,w,a,N).g,gm=midGeo(u,v,w,a,M).g,br=0;
 for(let i=0;i<u.length;i++){
  let V=Math.exp(u[i]+v[i]+w[i]),sum=p.reduce((s,r)=>s+r[i],0);
  for(let k=0;k<3;k++)br-=a*(2*p[k][i]-sum)/(4*V)*(M[i]*gn[k][i]-N[i]*gm[k][i]);
 }
 return br;
}
function edgeTarget(q,p,N,M,a){
 let n=N.length,s=0;
 for(let i=0;i<n;i++){let j=(i+1)%n,shift=(N[i]*M[j]-M[i]*N[j])/a*Math.exp(-q[0][i]-q[0][j]);
  let tang=- (p[0][j]-p[0][i])/a;
  for(let k=0;k<3;k++)tang+=(p[k][i]+p[k][j])/2*(q[k][j]-q[k][i])/a;
  s+=a*shift*tang;
 }return s;
}
let midpoint=[];
for(let n of [16,32,64,128,256]){
 let a=2*pi/n,fs=Array.from({length:n},(_,i)=>fun(i*a,1)),q=[0,1,2].map(j=>fs.map(f=>f.uvw[j])),p=[0,1,2].map(j=>fs.map(f=>f.p[j])),N=fs.map(f=>f.N),M=fs.map(f=>f.M);
 let V=midGeo(...q,a,N).V,err=Math.sqrt(V.reduce((z,v,i)=>z+(v/Math.exp(q[0][i]+q[1][i]+q[2][i])-fs[i].curvature)**2,0)/n);
 let br=midBracket(...q,p,N,M,a),t=edgeTarget(q,p,N,M,a),target=a*fs.reduce((z,f)=>z+f.target,0);
 midpoint.push({n,curvatureRMS:err,bracket:br,edgeHKT:t,edgeAnomaly:Math.abs(br-t),continuumAnomaly:Math.abs(br-target)});
}
let midpointWitness=[];
{
 let n=12,a=1,q=[0,1,2].map(()=>Array(n).fill(0)),p=q.map(r=>r.slice()),N=q[0].slice(),M=N.slice();
 N[0]=1;M[1]=1;p[0][1]=1;
 let br=midBracket(...q,p,N,M,a),t=edgeTarget(q,p,N,M,a);
 assert(Math.abs(br-t)<1e-12&&Math.abs(br+1)<1e-12,'flat nearest comparator');
 midpointWitness.push({flat:true,bracket:br,edgeHKT:t});
 q[0][1]=Math.log(2);
 br=midBracket(...q,p,N,M,a);t=edgeTarget(q,p,N,M,a);
 midpointWitness.push({flat:false,u1:'log(2)',bracket:br,edgeHKT:t,anomaly:br-t});
}

// One diagonal TT polarization v=f,w=-f,u=0: quadratic energy from actual holonomies.
let tt=[];
for(let k of [1,2,8,16]){
 let n=32,a=2*pi/n,amp=1e-4,f=Array.from({length:n},(_,i)=>amp*Math.cos(k*i*a)),u=f.map(()=>0),w=f.map(v=>-v),N=f.map(()=>1);
 let first=-a*geo(u,f,w,a,N).V.reduce((s,v)=>s+v,0),mid=-a*midGeo(u,f,w,a,N).V.reduce((s,v)=>s+v,0);
 let norm=a*f.reduce((s,v)=>s+v*v,0),kc=Math.sin(k*a)/a,kf=2*Math.sin(k*a/2)/a;
 let predFirst=2*kc*kc*norm,predMid=(4*kf*kf-2*kc*kc)*norm;
 assert(Math.abs(first-predFirst)<1e-10&&Math.abs(mid-predMid)<1e-10,'TT quadratic');
 tt.push({k,n,firstEnergy:first,firstPred:predFirst,midEnergy:mid,midPred:predMid,firstOmega2:kc*kc,midOmega2:2*kf*kf-kc*kc});
}
// Exact Leibniz failure for a site idempotent e^2=e: D e -2 e D e = D e outside base site.
console.log(JSON.stringify({convergence,witness,gradError,midpoint,midpointWitness,tt},null,2));

