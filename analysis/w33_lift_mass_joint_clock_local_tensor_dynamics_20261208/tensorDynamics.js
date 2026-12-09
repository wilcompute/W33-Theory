function tensorDynamics(){
const R=n=>Array.from({length:n},(_,i)=>i),pairs=[[0,0],[1,1],[2,2],[0,1],[0,2],[1,2]],assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let out=[];for(let p of [3,5,7,11]){let mod=x=>(x%p+p)%p,half=(p+1)/2,dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),mul=(A,B)=>A.map(r=>R(B[0].length).map(j=>dot(r,B.map(x=>x[j])))),tr=A=>R(A[0].length).map(j=>A.map(r=>r[j])),I=n=>R(n).map(i=>R(n).map(j=>+(i===j))),K=R(6).map(i=>R(6).map(j=>mod((i===j?(i<3?1:half):0)-(i<3&&j<3?half:0)))),check=0,nulls=0;
for(let q of R(p**3).slice(1).map(n=>[n%p,Math.floor(n/p)%p,Math.floor(n/p**2)])){let q2=dot(q,q),c=pairs.map(([i,j])=>mod(i===j?q[i]**2-q2:2*q[i]*q[j])),G=pairs.map(([i,j])=>R(3).map(a=>mod(q[i]*+(j===a)+q[j]*+(i===a))));
let V=tr(R(6).map(a=>{let h=R(3).map(i=>R(3).map(j=>+(pairs[a][0]===Math.min(i,j)&&pairs[a][1]===Math.max(i,j)))),hq=h.map(r=>dot(r,q)),trace=mod(h.reduce((s,r,i)=>s+r[i],0)),qhq=dot(q,hq);return pairs.map(([i,j])=>mod((i===j?1:2)*(q2*h[i][j]-q[i]*hq[j]-q[j]*hq[i]+q[i]*q[j]*trace+(i===j?qhq-q2*trace:0))))}));
assert(mul([c],G)[0].every(x=>!x));assert(mul(V,G).every(r=>r.every(x=>!x)));assert(V.every((r,i)=>r.every((x,j)=>x===V[j][i])));let kc=mul(K,c.map(x=>[x])).flat(),gq=mul(G,q.map(x=>[mod(x*half)])).flat();assert(kc.every((x,i)=>x===gq[i]));
let KV=mul(K,V),basis=R(6).map(i=>R(6).map(j=>+(i===j))),X=[];for(let a of R(6))for(let b=a+1;b<6;b++)X.push(basis[a].map((x,i)=>mod(c[b]*x-c[a]*basis[b][i])));
let rank=cols=>{let piv=new Map();for(let v of cols){let a=v.slice();for(let i=0;i<a.length;i++)if(a[i]){let b=piv.get(i);if(!b){let z=R(p).find(x=>mod(x*a[i])===1);piv.set(i,a.map(x=>mod(x*z)));break}let z=a[i];a=a.map((x,j)=>mod(x-z*b[j]))}}return piv.size};
let deviations=X.map(x=>mul(KV,x.map(z=>[z])).flat().map((z,i)=>mod(z-q2*x[i])));assert(rank(tr(G).concat(deviations))===3);check++;nulls+=+(q2===0)}
out.push({p,check,nulls,exactWard:true,physicalKV:"q² I mod gauge"})}
let dispersion=[];for(let L of [9,17,33,65,129]){let k=2*Math.PI/L,q=Math.sin(k),dt=.5,w=2/dt*Math.asin(dt*q/2);dispersion.push({L,k,q,w,wOverK:w/k})}return {out,dispersion,scope:"centered derivatives, odd period coprime to p, finite-field symplectic Clifford update not continuous quantum energy; real comparator has linear TT dispersion"}
}
console.log(JSON.stringify(tensorDynamics(),null,2));
