function pascalRenewal(y) {
  const a=1/13, b1=13*Math.log(2), b2=13*Math.log(3), W=5/12;
  const nMax=Math.ceil((y+60/a)/b1);
  let probs=[1], s=0,d=0;
  for(let n=0;n<=nMax;n++) {
    for(let k=0;k<=n;k++) {
      const z=y-n*b1-k*(b2-b1);
      const f=1/(1+Math.exp(z));
      const g= Math.exp(a*z-Math.max(0,z))/(1+Math.exp(-Math.abs(z)));
      s+=probs[k]*g; d+=probs[k]*g*(1-f);
    }
    const next = new Float64Array(n+2);
    for(let k=0;k<=n;k++) next[k]+=probs[k]/2,next[k+1]+=probs[k]/2;
    probs=next;
  }
  return {y,power_normalized:(1-W)*s,w:-1+2*d/(3*s),
    limit:(1-W)*Math.PI/(.5*(b1+b2)*Math.sin(Math.PI*a))};
}
const renewal = [100,500,2000,10000,20000].map(pascalRenewal);

const assert = require('node:assert/strict');
const last=renewal.at(-1);
assert(Math.abs(last.power_normalized-last.limit)<1e-10);
assert(Math.abs(last.w+37/39)<1e-10);
console.log(JSON.stringify(renewal,null,2));

