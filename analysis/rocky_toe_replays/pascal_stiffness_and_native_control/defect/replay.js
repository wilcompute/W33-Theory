'use strict';
const assert=require('node:assert/strict');
const pi=Math.PI;
function rabi(l,a,t){
 const O=Math.hypot(l,2*a), s=Math.sin(O*t/2), c=Math.cos(O*t/2), b=l*t/2;
 return {diff:Math.hypot(c*Math.cos(b)+(l/O)*s*Math.sin(b)-1,(l/O)*s*Math.cos(b)-c*Math.sin(b),2*a/O*s),leak:(2*a/O*s)**2};
}
function reflection(Delta,g,u,t){
 const O=Math.hypot((Delta-u)/2,g),d=(Delta-u)/2, b=(Delta+u)*t/2, s=Math.sin(O*t),c=Math.cos(O*t);
 return {error:Math.hypot(c*Math.cos(b)+(d/O)*s*Math.sin(b)+1,(d/O)*s*Math.cos(b)-c*Math.sin(b),g/O*s),leak:(g/O*s)**2};
}
let cases=0,maxRatio=0;
for(const a of [.001,.0025,.01,.03,.1]){
 for(let i=-10000;i<=10000;++i){
  const l=i/1000;if(Math.abs(l)<1)continue;
  const r=rabi(l,a,pi/a), B=Math.hypot(pi,2)*a/Math.abs(l);
  assert(r.diff<=B+1e-12);
  maxRatio=Math.max(maxRatio,r.diff/B);cases++;
 }
 const r=rabi(0,a,pi/a);assert(Math.abs(r.diff-2)<1e-13&&r.leak<1e-28);
}
const rows=[];
for(const g of [.01,.05,.1,.2,.5]){
 const D=1, O=Math.hypot(D,g),T=pi/O;
 const end=reflection(D,g,-D,T), mid=reflection(D,g,-D,T/2);
 assert(end.error<1e-14&&end.leak<1e-28&&Math.abs(mid.leak-g*g/(1+g*g))<1e-14);
 for(const s of [-.01,-.001,.001,.01]){
  const detune=reflection(D,g,-D+s,T),timing=reflection(D,g,-D,T*(1+s));
  assert(detune.error<=Math.abs(s)*T+1e-13);
  assert(Math.abs(timing.leak-mid.leak*Math.sin(pi*s)**2)<1e-14);
 }
 rows.push({g,nominalStep:T,maxTransientLeak:mid.leak,endpointLeak:end.leak,onePercentTimingLeak:reflection(D,g,-D,T*1.01).leak,onePercentDetuneError:reflection(D,g,-D+.01,T).error});
}
const c=1/8, oneReflection=[1-2*c*c,-2*c*Math.sqrt(1-c*c)];
assert(Math.abs(oneReflection[0]-31/32)<1e-14&&Math.abs(oneReflection[1]+Math.sqrt(63)/32)<1e-14);
console.log(JSON.stringify({cases,maxRatio,rows,oneReflection},null,2));
