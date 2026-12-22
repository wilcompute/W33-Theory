console.log(JSON.stringify((()=>{
// Lorentzian four-simplex timelike hinge, reduced to its Euclidean normal plane.
let maxAngle=0,maxSlope=0,maxSource=0,tests=0,example;
function geom(r,T,L){
 const rho2=r*r-T*T+L*L/4,rho=Math.sqrt(rho2),xi=1-4*r*r/(3*rho2);
 const x=rho*xi,y=rho*Math.sqrt(1-xi*xi),z=(rho2*xi-x*x)/y,w=Math.sqrt(rho2-x*x-z*z);
 const d1=Math.acos((y*z)/(y*Math.hypot(z,w))),d2=Math.acos(xi/(1+xi));
 maxAngle=Math.max(maxAngle,Math.abs(d1-d2));
 return {eps:2*Math.PI-3*d1,Ap:.5*rho+L*L/(8*rho)};
}
for(const r of [.4,1,2])for(const frac of [.2,.45,.7,.9]){
 const T=r*frac,L0=2*T,e=1e-5*r,C=1;
 const f=L=>{const a=geom(r,T,L);return 4*C*a.Ap*a.eps;};
 const target=4*C*(r*r+T*T)/(2*r)*(6*Math.sqrt(3)*T/(r*r));
 maxSlope=Math.max(maxSlope,Math.abs((f(L0+e)-f(L0-e))/(2*e)/target-1));
 for(const ratio of [1e-3,.03,.1]){
  const m=f(L0*(1+ratio));
  let lo=L0,hi=1.2*L0;
  for(let i=0;i<60;i++){let c=(lo+hi)/2;if(f(c)<m)lo=c;else hi=c;}
  const d=(hi+lo)/2;
  maxSource=Math.max(maxSource,Math.abs(d/L0-1-ratio),Math.abs(f(d)-m));
  if(r===1&&frac===.45&&ratio===.03)example={r,T,L0,m,L:d,deficit:geom(r,T,d).eps};
  tests++;
 }
}
if(maxAngle>1e-12||maxSlope>1e-7||maxSource>1e-12)throw Error('lorentzian hinge');
return {tests,maxAngle,maxSlope,maxSource,example};
})(),null,2));
