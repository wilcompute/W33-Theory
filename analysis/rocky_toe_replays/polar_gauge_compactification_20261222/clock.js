"use strict"; const assert=require("node:assert/strict");
const mod=(x,d)=>((x%d)+d)%d;
const sum=a=>a.reduce((x,y)=>x+y,0);
const varNumer=a=>a.length*sum(a.map(x=>x*x))-sum(a)**2;
let branches=0, checks=0, tables=[];
for(let d of [2,3,4,5,8,16]){
 const L=Array.from({length:d},(_,i)=>i); let hist={};
 for(let p of L)for(let q of L)for(let h of L){
   let a=mod(p+h,d),b=mod(q-h,d),c=q;
   let w=(a+b-p-q)/d;assert(Number.isInteger(w));hist[w]=(hist[w]||0)+1;
   assert.equal(mod(a+b,d),mod(p+q,d));assert.equal(p+q-d*Math.floor((p+q)/d),a+b-d*Math.floor((a+b)/d));checks++;
 }
 let minVar=(d*d-1)*d*d/12;assert.equal(varNumer(L),minVar);
 for(let j=0;j<20;j++){ // deterministic integer branches including large wraps
  let A=L.map((x,i)=>x+d*(mod(j*j+3*i*i+7*i*j,11)-5));
  let B=L.map((x,i)=>x+d*(mod(j*j+5*i*i+2*i*j,13)-6));
  assert(varNumer(A)>=minVar&&varNumer(B)>=minVar);
  let W=0,M=0;
  for(let p of L)for(let q of L)for(let h of L){
    let w=A[mod(p+h,d)]+B[mod(q-h,d)]-A[p]-B[q];assert(w%d===0);W+=w*w;M+=w;
  }
  assert.equal(M,0);assert.equal(W,2*d*(varNumer(A)+varNumer(B)));branches++;
 }
 tables.push({d,hist,mean:0,workVarianceIn2piUnits:sum(Object.keys(hist).map(k=>Number(k)**2*hist[k]))/d**3});
}
// Energy conserving lift on a finite battery 0..N+1, initial support 1..N:
const d=4,p0=44/64,p1=10/64,results=[];
for(let N of [1,2,4,8,16,32,64,128]){
 const n=N+2, states=[],inputUsed=new Set(),outputUsed=new Set(),mapping=new Map(),restI={},restO={};
 const key=(p,q,h,b)=>(((p*d+q)*d+h)*n+b);
 const add=(obj,e,k)=>{(obj[e]??=[]).push(k);};
 for(let p=0;p<d;p++)for(let q=0;q<d;q++)for(let h=0;h<d;h++)for(let b=0;b<n;b++){
  let s=key(p,q,h,b),e=p+q+d*b;states.push([s,e]);
  if(b==0||b==N+1)continue;
  const P=mod(p+h,d),Q=mod(q-h,d),H=q, B=b-(P+Q-p-q)/d;
  assert(B>=0&&B<n);assert.equal(P+Q+d*B,e);const t=key(P,Q,H,B);
  assert(!outputUsed.has(t));outputUsed.add(t);inputUsed.add(s);mapping.set(s,t);checks++;
 }
 for(let [k,e] of states){if(!inputUsed.has(k))add(restI,e,k);if(!outputUsed.has(k))add(restO,e,k);}
 for(let [e,ks] of Object.entries(restI)){assert.equal(ks.length,restO[e].length);ks.forEach((k,i)=>mapping.set(k,restO[e][i]));}
 assert.equal(mapping.size,states.length);assert.equal(new Set(mapping.values()).size,states.length);
 const byKey=new Map(states);for(let [s,t] of mapping)assert.equal(byKey.get(s),byKey.get(t));
 // Uniform and sine coherent battery states; no physical dimensionful unit assumed.
 const calc=arr=>{let c1=0,c2=0;for(let j=0;j<N-1;j++)c1+=arr[j]*arr[j+1];for(let j=0;j<N-2;j++)c2+=arr[j]*arr[j+2];return {c1,c2,F:p0*p0+2*p1*p1+4*p0*p1*c1+2*p1*p1*c2}};
 let a=Array.from({length:N},()=>1/Math.sqrt(N)),b=Array.from({length:N},(_,j)=>Math.sqrt(2/(N+1))*Math.sin(Math.PI*(j+1)/(N+1)));
 const U=calc(a),S=calc(b),theta=Math.PI/(N+1);
 if(N>=2)assert(Math.abs(U.F-(1-135/(256*N)))<1e-12);else assert.equal(U.F,p0*p0+2*p1*p1);
 assert(Math.abs(S.c1-Math.cos(theta))<1e-12);
 assert(Math.abs(S.c2-(Math.cos(2*theta)+b[0]**2))<1e-12);
 const lower=4*p0*p1*(1-Math.cos(theta));assert(1-S.F>=lower-1e-12);
 results.push({N,batteryLevels:n,uniformFidelity:U.F,sineFidelity:S.F,infidelityLowerBound:lower,sineScaledInfidelity:N*N*(1-S.F)});
}
console.log(JSON.stringify({checks,branches,tables,energyEigenBatteryFidelity:p0*p0+2*p1*p1,results},null,2));
