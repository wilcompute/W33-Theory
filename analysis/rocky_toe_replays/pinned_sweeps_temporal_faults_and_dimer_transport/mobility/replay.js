"use strict";
const assert=require("node:assert/strict");
const lim=4096, rows=[];
function nu(j){let v=0;while(j%2===0){j/=2;v++;}return v}
function pc(j){let s=0;while(j){s+=j%2;j=Math.floor(j/2)}return s}
const sech2=x=>{const t=Math.exp(-2*Math.abs(x));return 4*t/(1+t)**2};
function direct(N,r,g){
 const b=[Math.sqrt(r)]; let M=0;
 for(let j=1;j<=N;j++){const n=1+nu(j);M+=n;
   for(let i=0;i<n;i++){b.push(r);if(i<n-1)b.push(1)}
   if(j<N)b.push(g);
 }
 b.push(Math.sqrt(r));assert.equal(b.length,2*M+1);
 let a=0,c=0;
 // Apply the off-diagonal one-site transfer repeatedly, in log space:
 // lhs=(psi_(j+1),psi_j), the entries swap every site.
 for(let j=1;j<=2*M;j++){[a,c]=[c+Math.log(b[j-1])-Math.log(b[j]),a]}
 const logR=a-Math.log(b[0]);
 assert(Math.abs(a+c)<1e-10);
 if(Math.abs(logR)<8){
   const R=Math.exp(logR),rho=(R*R-1)/(R*R+1),tau=2*R/(1+R*R);
   assert(Math.abs(R*(1-rho)-tau)<1e-11);
   assert(Math.abs((1+rho)/R-tau)<1e-11);
   assert(Math.abs(rho*rho+tau*tau-1)<1e-12);
 }
 return {M,logR,transmission:sech2(logR)};
}
let nSum=0;
for(let N=1;N<=lim;N++){nSum+=1+nu(N);assert.equal(nSum,2*N-pc(N))}
for(const r of [.5,2**(-6.5)]){
 for(const c of [.8,1,1.2]){
  const g=c*r*r;
  for(const N of [7,8,31,32,255,256,4095,4096]){
   const q=direct(N,r,g),exact=N*Math.log(r*r/g)-pc(N)*Math.log(r)+Math.log(g/r);
   assert(Math.abs(q.logR-exact)<2e-8);
   if(c===1&&pc(N)===1)assert(Math.abs(q.transmission-1)<1e-12);
   if(c===1&&pc(N)>1)assert(q.transmission<=4*r**(2*(pc(N)-1))+1e-25);
   rows.push({r,g,N,...q});
  }
 }
 const N=lim,g=r*r;
 let logAmp=0,norm2=0;
 for(let j=1;j<=N;j++){
  const n=1+nu(j);
  assert(Math.abs(logAmp+pc(j-1)*Math.log(r))<1e-8);
  for(let i=0;i<n;i++)norm2+=Math.exp(2*(logAmp+i*Math.log(r)));
  logAmp+=n*Math.log(r)-Math.log(g);
 }
 const residual=Math.exp(logAmp)*g/Math.sqrt(norm2);
 assert(Math.abs(Math.exp(logAmp)*g-r)<1e-9&&residual<=r/Math.sqrt(N)+1e-12);
 rows.push({r,criticalResidualN:N,residual,upper:r/Math.sqrt(N)});
}
console.log(JSON.stringify({valuationChecks:lim,rows},null,2));
