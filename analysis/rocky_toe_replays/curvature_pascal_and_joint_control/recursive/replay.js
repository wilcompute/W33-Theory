// node replay.js; no external packages. Quadrature is a numerical control, not the proof.
const assert = require('node:assert/strict');
function run(X,epsilon,n=24,h=0.055){
const norm=3/Math.PI**3; let a=0,d=0,z=0,zd=0;
const top=Math.log(Math.PI), lo=Math.min(-32,Math.log(X)/2-13);
const m=Math.ceil((top-lo)/h), step=(top-lo)/m;
for(let j=0;j<=m;j++){
 let x=Math.exp(lo+j*step), jac=x*x*x*(j===0||j===m?.5:1);
 const s=Float64Array.from({length:n},(_,i)=>4*Math.sin(.5*x*(i+.5)/n)**2);
 const s0=4*Math.sin(.5*x)**2;
 for(const sy of s)for(const sz of s){const q=s0+sy+sz,t=q**20+epsilon*q,
   f=X/(X+t), g=Math.sqrt(t+X),r=.5*X/(g+Math.sqrt(t));
   a+=jac*f; d+=jac*f*(1-f); z+=jac*r; zd+=jac*.25*X/g;
 }
}
const fac=norm*step/n**2;
return {x:X,epsilon,E:a*fac,E_over_power:a*fac/X**.075,w:-1+2/3*d/a,E_zp:z*fac,w_zp:-1+2/3*zd/z};
}
const results=[];
for(const e of [0,1e-12])for(const X of [1e-4,1e-10,1e-14,1e-20,1e-40,1e-80])results.push(run(X,e));

const a = .075, b = Math.log(3)/a, p = b/Math.log(2);
const harmonic = m => Math.sin(Math.PI*a) /
  Math.hypot(Math.sin(Math.PI*a), Math.sinh(2*Math.PI**2*m/b));
const range = {Emin:Infinity, Emax:-Infinity, wmin:Infinity, wmax:-Infinity};
for (let i=0;i<4096;i++) {
  const u = b*i/4096;
  let s=0,d=0;
  for (let j=-50;j<=50;j++) {
    const v=u+b*j, f=1/(1+Math.exp(-v)), h=Math.exp(-a*v)*f;
    s+=h; d+=h*(1-f);
  }
  const E=2*s/3, w=-1+2*d/(3*s);
  range.Emin=Math.min(range.Emin,E); range.Emax=Math.max(range.Emax,E);
  range.wmin=Math.min(range.wmin,w); range.wmax=Math.max(range.wmax,w);
}
const prefactor = 1/(80*Math.PI*Math.sin(3*Math.PI/40));
assert(Math.abs(results[5].E_over_power/prefactor-1)<.001);
assert(Math.abs(results[5].w+.95)<.00002);
assert(Math.abs(results[5].w_zp+37/60)<.00002);
assert(Math.abs(results[9].w+1/3)<.001);
assert(Math.abs(results[9].w_zp+1/3)<.001);
assert(range.wmax-range.wmin>.17);
assert(Math.abs(harmonic(1)-.1290330817913)<1e-12);
// At X=1e-80, repeat with a finer independent radial and angular grid.
const fine = run(1e-80,0,48,.026);
assert(Math.abs(fine.E/results[5].E-1)<.0005);
for (let L=1; L<8; L++) {
  const weights = Array.from({length:L},(_,j)=>2*3**(L-j-1));
  assert.equal(weights.reduce((u,v)=>u+v,1),3**L);
}
console.log(JSON.stringify({a,b,p,first_relative_harmonic:harmonic(1),
  second_relative_harmonic:harmonic(2), prefactor, range, fine,results},null,2));

