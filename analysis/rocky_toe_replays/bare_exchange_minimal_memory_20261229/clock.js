// Node replay: shared-bus projector-controlled phase gate.
const assert=require('assert');
const g=1, delta=g/Math.sqrt(2), Omega=Math.hypot(delta,2*g), T=2*Math.PI/Omega, w=[-.5,Math.sqrt(3)/2];
function zadd(a,b){return [a[0]+b[0],a[1]+b[1]]}
function zmul(a,b){return [a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]]}
function zscale(a,s){return [a[0]*s,a[1]*s]}
function abs(a){return Math.hypot(...a)}
function phase(x){return [Math.cos(x),Math.sin(x)]}
function err(a,b){return abs(zadd(a,zscale(b,-1)))}
function pulse(A,g,delta,t){
 const Om=Math.hypot(delta,2*g*abs(A)), s=Math.sin(Om*t/2), c=Math.cos(Om*t/2);
 const e=phase(-delta*t/2);
 return [zmul(e,[c,delta/Om*s]),zmul(zmul(e,A),[0,-2*g/Om*s])];
}
let maxerr=0,count=0;
for(let a=0;a<3;a++)for(let b=0;b<3;b++){
 let ret=[1,0];
 for(let i=1;i<=2;i++)for(let j=1;j<=2;j++){
  const p=+(a===i),q=+(b===j),A=zadd([p,0],zscale(w,q));
  assert(Math.abs(abs(A)**2-(p+q-p*q))<1e-12);
  const [f,l]=pulse(A,g,delta,T),active=p+q-p*q;
  maxerr=Math.max(maxerr,err(f,phase(2*Math.PI*active/3)),abs(l));
  assert(Math.abs(abs(f)**2+abs(l)**2-1)<1e-12);
  const local=zmul(f,phase(-2*Math.PI*(p+q)/3));
  for(let k=0;k<((3-i*j)%3+3)%3;k++)ret=zmul(ret,local);
  count++;
 }
 maxerr=Math.max(maxerr,err(ret,phase(2*Math.PI*a*b/3)));
}
assert(maxerr<1e-12);
const timing=[];
for(const h of [.01,.001,.0001]){
 const [f,l]=pulse([1,0],g,delta,T+h);
 timing.push({h,leakOverh2:abs(l)**2/h**2,phaseOverh3:Math.atan2(...zmul(f,phase(-2*Math.PI/3)).slice().reverse())/h**3});
}
const deriv=[];
for(const e of [.001,.0001,.00001]){
 const A=zadd([1,0],phase(2*Math.PI/3+e)),[f,l]=pulse(A,g,delta,T);
 const rel=zmul(f,phase(-2*Math.PI/3));
 deriv.push({e,phaseDerivative:Math.atan2(rel[1],rel[0])/e,leakOverE2:abs(l)**2/e**2});
}
assert(Math.abs(deriv.at(-1).phaseDerivative+4*Math.PI*Math.sqrt(3)/27)<1e-5);
console.log(JSON.stringify({g,delta,Omega,T,count,maxerr,timing,deriv},null,2));

