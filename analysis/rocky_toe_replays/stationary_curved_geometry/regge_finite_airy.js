// Standalone Node.js, ~20 seconds. All integrals remove exp(i*S(x_center)/h) and scale by h^(-1/3).

const pi=Math.PI,sqrt=Math.sqrt;
const eq=[[1,0,0],[0,1,0],[0,0,1],[-1/3,-2/3,-2/3]];
const dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0);
function inv3(A){
const [a,b,c]=A[0],[d,e,f]=A[1],[g,h,i]=A[2];
const j=e*i-f*h,k=c*h-b*i,l=b*f-c*e,n=f*g-d*i,o=a*i-c*g,p=c*d-a*f,q=d*h-e*g,r=b*g-a*h,s=a*e-b*d;
const D=a*j+b*n+c*q;
return [[j,k,l],[n,o,p],[q,r,s]].map(row=>row.map(x=>x/D));
}
const triples=eq.map((_,i)=>eq.filter((_,j)=>j!==i)).map(P=>{
 const Q=inv3(P.map(v=>P.map(w=>dot(v,w))));
 const qc=Q.map(r=>r.reduce((a,b)=>a+b,0));return [Q,qc,qc.reduce((a,b)=>a+b,0)];
});
const cmax=1+1/Math.max(...triples.map(T=>T[2]));
function setup(r){
 const d=1-r*r,k=cmax, root=2*sqrt(k*(k-d)), hi=2*k-d+root, lo=d*d/hi;
 const m=(r*r+r+2);
 function Sx(x){
  const t2=x===0?0:(x+d)*(x+d)/(4*x), a=t2-1;
  let eps=8*pi;
  for(const [Q,q,f] of triples){
   // Keep exact rank-1 inverse and a stable scaled form at singular boundary.
   const g=Math.max(0,1-a*f);
   const M=(i,j)=>g*Q[i][j]+a*q[i]*q[j];
   for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
    let c=-M(i,j)/sqrt(M(i,i)*M(j,j));c=Math.max(-1,Math.min(1,c));
    eps-=Math.acos(c);
   }
  }
  return (r*r+3-x)*eps/(8*sqrt(x*Math.max(1e-100,2-t2)));
 }
 return {r,d,lo,hi,m,Sx};
}
console.log('gram rates, interval cap t²:',triples.map(x=>x[2]),cmax);


function Cmul(a,b){return [a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]]}
function Cexp(a){const r=Math.exp(a[0]);return [r*Math.cos(a[1]),r*Math.sin(a[1])]}
function airyRay(angle,a,N=3200){
 const Z=[Math.cos(angle),Math.sin(angle)], z3=Cmul(Cmul(Z,Z),Z), f=r=>Cmul(Z,Cexp([-(z3[1]*r*r*r/3-a*a*Z[1]*r),z3[0]*r*r*r/3-a*a*Z[0]*r]));
 let sum=[0,0], d=8/N;
 for(let i=0;i<=N;i++){let c=i===0||i===N?1:i%2?4:2,F=f(i*d);sum[0]+=c*F[0];sum[1]+=c*F[1];}
 return sum.map(x=>x*d/3);
}
function airy(a,left=5*pi/6,right=pi/6){
 const L=airyRay(left,a), R=airyRay(right,a);return R.map((x,i)=>x-L[i]);
}
function realInt(H,a,N,window=0){
 const eta=Math.cbrt(H),r=1+a*eta,p=setup(r),width=p.hi-p.lo,t0=2*Math.asin(sqrt((p.m-p.lo)/width));
 const point=t=>{
  const xx=p.lo+width*Math.sin(t/2)**2,jac=.5*width*Math.sin(t);
  const x0=(t===0&&r===1),sx=p.Sx(x0?1e-14:xx);
  let f=x0?sx*sqrt(width)*1e-7:sx*jac;
  let w=1;
  if(window){const u=Math.abs(xx-p.m)/window;w=u>=1?0:u<.5?1:(1+Math.cos(2*pi*(u-.5)))/2;}
  return [f,w*jac,x0?0:w/sx];
 };
 function side(T){
  let hc=(T-t0)/N, v=point(t0),S=0,I=[0,0];
  for(let j=0;j<N;j++){
   const x=point(t0+hc*(j+.5)),w=point(t0+hc*(j+1));
   const Sm=S+hc*(5*v[0]+8*x[0]-w[0])/24, E=S+hc*(v[0]+4*x[0]+w[0])/6;
   let z=(E-S)/(2*H), sig=(S+E)/(2*H), fre,fim;
   if(Math.abs(z)>.45 && Number.isFinite(v[2])&&Number.isFinite(w[2])){
    const sn=Math.sin(z),co=Math.cos(z);
    fre=H*(v[2]+w[2])*sn;
    fim=H*(w[2]-v[2])*(sn/z-co);
    I[0]+=fre*Math.cos(sig)-fim*Math.sin(sig);
    I[1]+=fre*Math.sin(sig)+fim*Math.cos(sig);
   }else{
    I[0]+=hc/6*(v[1]*Math.cos(S/H)+4*x[1]*Math.cos(Sm/H)+w[1]*Math.cos(E/H));
    I[1]+=hc/6*(v[1]*Math.sin(S/H)+4*x[1]*Math.sin(Sm/H)+w[1]*Math.sin(E/H));
   }
   S=E;v=w;
  }
  return I;
 }
 let R=side(pi),L=side(0);return R.map((x,i)=>(x-L[i])/eta);
}

const addc=(a,b)=>[a[0]+b[0],a[1]+b[1]], scale=(a,s)=>[a[0]*s,a[1]*s], subc=(a,b)=>addc(a,scale(b,-1));
function divc(a,b){return scale(Cmul(a,[b[0],-b[1]]),1/(b[0]**2+b[1]**2));}
function sqrtc(a){
 let v=Math.hypot(...a), u=sqrt((v+a[0])/2);
 return u===0?[0,Math.sqrt(Math.max(0,-a[0]))]:[u,a[1]/(2*u)];
}
function acosC(a){
 let b=addc(sqrtc(subc([1,0],Cmul(a,a))),[-a[1],a[0]]);
 return [pi/2-Math.atan2(b[1],b[0]),Math.log(Math.hypot(...b))];
}
function derivativeC(x,r){
 const d=1-r*r, g=addc(x,[d,0]),t2=scale(divc(Cmul(g,g),x),.25), a=addc(t2,[-1,0]);
 let eps=[8*pi,0];
 for(const [Q,q,f] of triples){
  const g=addc([1,0],scale(a,-f));
  const M=(i,j)=>addc(scale(g,Q[i][j]),scale(a,q[i]*q[j]));
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)
   eps=subc(eps,acosC(scale(divc(M(i,j),sqrtc(Cmul(M(i,i),M(j,j)))),-1)));
 }
 return scale(divc(Cmul(addc([r*r+3,0],scale(x,-1)),eps),sqrtc(Cmul(x,subc([2,0],t2)))),1/8);
}
function reggeRay(H,a,theta,R=.04,N=2048){
 const r=1+a*Math.cbrt(H),p=setup(r),z=[Math.cos(theta),Math.sin(theta)],zero=[p.m,0],dt=R/N;
 const f=t=>Cmul(z,derivativeC(addc(zero,scale(z,t)),r));
 const exp=w=>Cexp([-w[1]/H,w[0]/H]);
 let g=f(0),S=[0,0],I=[0,0];
 for(let j=0;j<N;j++){
  const b=f((j+.5)*dt),c=f((j+1)*dt);
  let Sm=addc(S,scale(addc(addc(scale(g,5),scale(b,8)),scale(c,-1)),dt/24)),
      E=addc(S,scale(addc(addc(g,scale(b,4)),c),dt/6));
  I=addc(I,scale(addc(addc(exp(S),scale(exp(Sm),4)),exp(E)),dt/6));S=E;g=c;
 }
 return [scale(Cmul(z,I),1/Math.cbrt(H)),S[1]/H];
}
function closedReggeContour(H,a,L,R=.04,N=2048){
 let l=reggeRay(H,a,L,R,N),r=reggeRay(H,a,pi/6,R,N);
 return [subc(r[0],l[0]),[l[1],r[1]]];
}

function line(H,r,z0,z1,S,N=2048){
 const exp=w=>Cexp([-w[1]/H,w[0]/H]), dz=subc(z1,z0);
 const f=t=>Cmul(dz,derivativeC(addc(z0,scale(dz,t)),r));
 const dt=1/N;
 let g=f(0),I=[0,0];
 for(let j=0;j<N;j++){
  const b=f((j+.5)*dt),c=f((j+1)*dt);
  let Sm=addc(S,scale(addc(addc(scale(g,5),scale(b,8)),scale(c,-1)),dt/24)),
      E=addc(S,scale(addc(addc(g,scale(b,4)),c),dt/6));
  I=addc(I,scale(addc(addc(exp(S),scale(exp(Sm),4)),exp(E)),dt/6));S=E;g=c;
 }
 return [Cmul(dz,I),S];
}
function matchedPaths(H,a,R=.04,N=2048){
 const eta=Math.cbrt(H),r=1+a*eta,m=setup(r).m;
 function branch(sign,angle){
   let start=[m,0],end=[m+sign*R,0],rot=[m+R*Math.cos(angle),R*Math.sin(angle)];
   let [I,S]=line(H,r,start,rot,[0,0],N);
   let [J]=line(H,r,rot,end,S,N);
   return [line(H,r,start,end,[0,0],N)[0],addc(I,J)];
 }
 let L=branch(-1,5*pi/6),Rr=branch(1,pi/6);
 return Rr.map((r,i)=>scale(subc(r,L[i]),1/eta));
}
console.log('same-endpoint connected contour',matchedPaths(1e-5,.75,.04,1024),matchedPaths(1e-5,.75,.04,2048));

for(let [a,H,N] of [[0,1e-9,35000],[.75,1e-9,35000],[1.25,1e-9,35000]]){
 console.log('refined finite integral',a,H,N,realInt(H,a,N),realInt(H,a,N,.055));
}

for(let a of [0,.75,1.25]){
 console.log('canonical full and other cycle',a,airy(a),airy(a,-pi/2));
 for(let H of [1e-7,1e-9]) console.log('exact-hinge complex cycles',a,H,closedReggeContour(H,a,5*pi/6),closedReggeContour(H,a,-pi/2));
}
for(let r of [1.005,1.02]) {
 const s=setup(r),lo=(r-1)**2,hi=(r+1)**2,m=r*r+3;
 if(!(s.lo<lo&&lo<m&&m<hi&&hi<s.hi))throw Error('actual domain stationary ordering');
 const h=lo*1e-6, second=(s.Sx(lo+h)-s.Sx(lo-h))/(2*h), exact=16*r*(r+1)/(r-1)**3;
 if(Math.abs(second/exact-1)>1e-6)throw Error('small stationary Hessian');
 console.log('finite domain plus three actual stationary quantities',[s.lo,s.hi],[lo,m,hi],[second,exact]);
}

