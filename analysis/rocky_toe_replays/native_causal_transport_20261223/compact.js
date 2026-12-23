
const assert=require("node:assert/strict"),mod=(x,n)=>(x%n+n)%n;
let checks=0,supportChecks=0,residualChecks=0,flowChecks=0,rkChecks=0;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function odometer(l,n,f){let x=Array(l).fill(0);function rec(i){if(i===l){f(x);return;}for(let j=0;j<n;j++){x[i]=j;rec(i+1);}}rec(0);}
for(let N=2;N<=6;N++)for(let K of [1,2,3,4,6])for(let q=-3;q<=3;q++)odometer(N,3,Z=>{
 let z=Z.map(x=>x-1),s=z.reduce((a,b)=>a+b,0),a=z.map(x=>q+K*(N*x-s));assert.equal(a.reduce((s,x)=>s+x,0),N*q);
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){assert.equal(mod(a[i]-a[j],N*K),0);checks++;}
 if(a.some(x=>x===0)){assert.equal(mod(q,K),0);supportChecks++;}
 let v=a.map(x=>(x-q)/N),norm=v.reduce((s,x)=>s+x*x,0);if(norm>1e-10)assert(norm>=K*K*(N-1)/N-1e-10);
 if(q===0){let w=a.map(x=>x/(N*K));let klass=mod(s,N);let allInt=w.every(x=>Number.isInteger(x));assert.equal(allInt,klass===0);residualChecks++;}
});
for(let N=2;N<=5;N++)for(let K of [2,3,4,6]){
 let tree=Array.from({length:N-1},(_,i)=>[i,i+1]);for(let edges of [tree,...(N>2?[[...tree,[0,N-1]]]:[])]){
  let count=new Map();odometer(edges.length,K,r=>{let b=Array(N).fill(0);edges.forEach(([u,v],i)=>{b[u]=mod(b[u]-r[i],K);b[v]=mod(b[v]+r[i],K)});let z=b.join(',');count.set(z,(count.get(z)||0)+1);flowChecks++;});
  assert.equal(count.size,K**(N-1));assert([...count.values()].every(x=>x===K**(edges.length-N+1)));
 }
}
for(let x of [-8,-2,0,1,4,8])for(let y of [-8,-2,0,1,4,8]){
 let a=Math.exp(-x/2),b=Math.exp(-y/2),v=[b,-a],d=v[0]**2+v[1]**2,H=[[v[0]*v[0]/d,v[0]*v[1]/d],[v[0]*v[1]/d,v[1]*v[1]/d]];
 assert(Math.abs(H[0][0]*a+H[0][1]*b)<1e-10);assert(Math.abs(H[1][0]*a+H[1][1]*b)<1e-10);assert(Math.abs(H[0][0]+H[1][1]-1)<1e-12);rkChecks++;
}
let N=27360,K=292,E=85050,G={frame:.08670710516679037,cell:.12403072316735195,point:.008285030996918376,flag:.3479000225576886,tri:.3790456046515301};
let charges=Object.entries(G).map(([type,gi])=>({type,baseContactRatio:N*gi,refinedContactRatio:K*K*N*gi,priorPoverM:Math.sqrt(.01/(N*gi)),refinedPoverM:Math.sqrt(.01/(N*gi))/K,relativeChargeSquared:K*K*(N-1)/N,diagPoleFraction:1/(1+K*K*(N-1))}));
let gcds=[[[1,0,0],[0,1,0]],[[3,0,0],[0,3,0]],[[6,0,0],[0,9,0]],[[1/3,1/3,1/3]]].map(es=>es.reduce((g,e)=>e.reduce((h,x)=>gcd(h,x-e[0]),g),0));
assert.deepEqual(gcds,[1,3,3,0]);
console.log(JSON.stringify({checks,supportChecks,residualChecks,flowChecks,rkChecks,charges,gcds,native:{N,K,E,quotientLog10:(N-1)*Math.log10(K),fiberOrbitLog10:(E-N+1)*Math.log10(K),magneticCovolumeLog10:Math.log10(N)-(N-1)*Math.log10(K),residualFiniteOrder:N,activationOld:1026,activationFixedPhysicalJ:1026/K**2,activationFixedIntegerJ:1026}},null,2));
