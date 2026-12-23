
"use strict";
const assert=require('node:assert/strict');
const mod=(x,n)=>(x%n+n)%n;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const steps=[1,2,3,-1,-2,-3];
const uv={1:[1,0],2:[0,1],3:[1,1],'-1':[-1,0],'-2':[0,-1],'-3':[-1,-1]};
let bfsCases=0,bfsStates=0,faceTests=0;
for(let v=0;v<7;v++)for(let signs of [[1,2,-3],[2,1,-3]]){
 let x=v,z=[0,0];for(let a of signs){x=mod(x+a,7);z=z.map((q,i)=>q+uv[a][i]);}
 assert.equal(x,v);assert.deepEqual(z,[0,0]);faceTests++;
}
// Independent winding modulus D, count modulus d. General uniform register lower bound.
for(let D=2;D<=23;D++)for(let d of [2,3,7,11])for(let [s,t] of [[1,2],[0,1],[2,-1],[D,0],[3,5]]){
 let enc=(v,w,c)=>(v*D+w)*d+c,seen=new Set([0]),Q=[[0,0,0]];
 for(let i=0;i<Q.length;i++){
  let [v,w,c]=Q[i];
  for(let a of steps){let [u,b]=uv[a],next=[mod(v+a,7),mod(w+s*u+t*b,D),mod(c+1,d)],key=enc(...next);if(!seen.has(key)){seen.add(key);Q.push(next);}}
 }
 let h=D/gcd(D,gcd(7*s,t-2*s));assert.equal(seen.size,7*h*d);bfsStates+=seen.size;bfsCases++;
 // All endpoints have h*d joint labels.
 let counts=Array(7).fill(0);for(let [v] of Q)counts[v]++;assert(counts.every(x=>x===h*d));
}
// Galois-support test, not a complete proof: each allowed nonzero Fourier
// mode has a Galois conjugate outside the six nearest-edge modes.
let orbitChecks=0;
for(let h=2;h<=128;h++){let N=7*h,S=new Set(steps.map(a=>mod(a,N)));for(let a of S){
 let orb=new Set();for(let u=1;u<N;u++)if(gcd(u,N)===1)orb.add(mod(a*u,N));
 assert([...orb].some(x=>!S.has(x)));assert.notEqual(a%7,0);orbitChecks++;
}}
const max=a=>Math.max(...a),sum=a=>a.reduce((x,y)=>x+y,0);
const f=(k,N)=>[1,2,3].reduce((s,a)=>s+Math.cos(2*Math.PI*k*a/N),0)/3;
let gapChecks=0,gaps=[];
for(let N of [14,21,28,35,42,49,56,63,70,77,84,91,98])for(let d of [2,3,5,7,9,21,42]){
 let best=-Infinity;
 for(let k=0;k<N;k++)for(let r=0;r<d;r++)if(k||r)best=Math.max(best,f(k,N)*Math.cos(2*Math.PI*r/d));
 let predicted=Math.max(f(1,N),Math.cos(2*Math.PI/d));assert(Math.abs(predicted-best)<1e-12);gapChecks++;
 if(N===21)gaps.push({N,d,gap:1-best});
}
const N=21,d=21;
let P=Array(N).fill(0);P[0]=1;
const tv=p=>sum(p.map(x=>Math.abs(x-1/N)))/2;
let results=[],maxEq=0;
for(let n=0;n<=100;n++){
 // Exact jump-conditioned kernel by direct convolution, cross-check Fourier.
 let spec=Array.from({length:N},(_,x)=>sum(Array.from({length:N},(_,k)=>Math.pow(f(k,N),n)*Math.cos(2*Math.PI*k*x/N)))/N);
 maxEq=Math.max(maxEq,max(spec.map((x,i)=>Math.abs(x-P[i]))));
 assert(Math.abs(sum(P)-1)<1e-12);
 let bound=0.5*Math.sqrt(N-1)*f(1,N)**n;assert(tv(P)<=bound+1e-12);
 if([0,1,3,7,14,21,42,63,100].includes(n))results.push({n,totalVariation:tv(P),bound,baseReturn:P[0]+P[7]+P[14],qutritConditionalReturn:[P[0],P[7],P[14]].map(x=>x/(P[0]+P[7]+P[14]))});
 let next=Array(N).fill(0);for(let x=0;x<N;x++)for(let a of steps)next[mod(x+a,N)]+=P[x]/6;P=next;
}
assert(maxEq<1e-12);
// Autonomous continuous-time Poisson mixture, retain count and geometry.
let timeRows=[],maxMomentError=0;
for(let t of [.1,1,5,21,42,70]){let p=Array(N).fill(0);p[0]=1;let wt=Math.exp(-t),m0=0,m1=0,m2=0;let joint=Array.from({length:N},()=>Array(d).fill(0));
 for(let n=0;n<=300;n++){m0+=wt;m1+=n*wt;m2+=n*n*wt;for(let x=0;x<N;x++)joint[x][n%d]+=wt*p[x];
 let next=Array(N).fill(0);for(let x=0;x<N;x++)for(let a of steps)next[mod(x+a,N)]+=p[x]/6;p=next;wt*=t/(n+1);}
 let mean=m1/m0,varr=m2/m0-mean*mean;maxMomentError=Math.max(maxMomentError,Math.abs(m0-1),Math.abs(mean-t),Math.abs(varr-t));assert(maxMomentError<1e-10);
 let jointTV=sum(joint.flat().map(x=>Math.abs(x-1/(N*d))))/2;
 timeRows.push({t,mean,var:varr,jointTV});}

let crtGates=0,crtChecks=0,crtSupportMaxError=0,crtMinNonzero=Infinity,crtUnitaryError=0;
// Desired phases up to global: exp(-2πi times [0,a,b]/7). Center row coefficients
// by a common phase and one multiple of seven. Energy support primitive 21 only.
for(let a=0;a<7;a++)for(let b=0;b<7;b++){
 let c=mod(-5*(a+b),7),ss=[c,mod(a+c,7),mod(b+c,7)]; // 5=3^-1 mod7
 ss[0]-=sum(ss);assert.equal(sum(ss),0);assert.equal(mod(ss[1]-ss[0],7),a);assert.equal(mod(ss[2]-ss[0],7),b);
 let ep=Array.from({length:21},(_,p)=>ss[p%3]*(p%7===0?-6:1)/7);
 for(let k=0;k<21;k++){
  let re=sum(ep.map((e,p)=>e*Math.cos(2*Math.PI*k*p/21)))/21;
  let im=sum(ep.map((e,p)=>e*Math.sin(2*Math.PI*k*p/21)))/21;
  let m=Math.hypot(re,im);if(gcd(k,21)===1&&(a||b)){crtMinNonzero=Math.min(crtMinNonzero,m);assert(m>1e-9);}else{crtSupportMaxError=Math.max(crtSupportMaxError,m);assert(m<1e-12);}crtChecks++;
 }
 const U=Array.from({length:21},(_,x)=>[sum(ep.map((e,p)=>Math.cos(2*Math.PI*(x*p/21-e))))/21,sum(ep.map((e,p)=>Math.sin(2*Math.PI*(x*p/21-e))))/21]);
 for(let x=0;x<21;x++)if(x%7){let m=Math.hypot(...U[x]);crtUnitaryError=Math.max(crtUnitaryError,m);assert(m<1e-12);}
 assert(Math.abs(sum(U.map(([re,im])=>re*re+im*im))-1)<1e-12);crtGates++;
}
let nativeRange=Math.max(...Array.from({length:21},(_,k)=>gcd(k,21)===1?Math.ceil(Math.min(k,21-k)/3):0));assert.equal(nativeRange,4);

console.log(JSON.stringify({crtGates,crtChecks,crtSupportMaxError,crtMinNonzero,crtUnitaryError,nativeRange,faceTests,bfsCases,bfsStates,orbitChecks,gapChecks,gaps,maxFourierResidual:maxEq,results,timeRows,maxMomentError},null,2));
