// node quantum reset, exact coherent-reference integer checks and finite thermal/head diagnostics.
import fs from 'node:fs';
const results={reference:[],thermal:[],head:[],clock:[]};
function checkSwap(d){
 const idx=(a,b,c)=>(a*d+b)*d+c, decode=i=>[Math.floor(i/(d*d)),Math.floor(i/d)%d,i%d],D=d**3, A=Array.from({length:D},()=>Array(D).fill(0));
 // Scaled density d*(d+3) times maximally entangled R,M and Gibbs B with weights (4,1,...,1).
 for(let a=0;a<d;a++)for(let c=0;c<d;c++)for(let b=0;b<d;b++){A[idx(a,b,a)][idx(c,b,c)]=b===0?4:1}
 const marginal=(x,y)=>{let O=Array.from({length:d*d},()=>Array(d*d).fill(0)),z=3-x-y;
  for(let i=0;i<D;i++)for(let j=0;j<D;j++)if(A[i][j]){let a=decode(i),b=decode(j);if(a[z]===b[z])O[a[x]*d+a[y]][b[x]*d+b[y]]+=A[i][j]}return O};
 const RM=marginal(0,1),RB=marginal(0,2);
 for(let i=0;i<d*d;i++)for(let j=0;j<d*d;j++){
  if(RM[i][j]!== (i===j?(i%d===0?4:1):0))throw Error('RM not factorized');
  if(RB[i][j]!== (Math.floor(i/d)===i%d&&Math.floor(j/d)===j%d?d+3:0))throw Error('reference not transferred')
 }
 results.reference.push({d,exactIntegerReferenceTransfer:true})
}
for(let d of [2,3,5,9])checkSwap(d);
const entropy=a=>a.reduce((s,p)=>s+(p?-p*Math.log(p):0),0);
for(let d of [2,3,9,33])for(let e of [.1,.01,.001]){
 let delta=Math.log((d-1)*(1-e)/e),tau=[1-e,...Array(d-1).fill(e/(d-1))],u=1/d;
 let q=delta*((d-1)/d-e),s0=Math.log(d),s1=entropy(tau),rel=tau.reduce((s,p)=>s+u*Math.log(u/p),0);
 if(Math.abs(q-(s0-s1+rel))>1e-12)throw Error('heat equality');
 results.thermal.push({d,error:e,betaDelta:delta,betaQ:q,entropyDecrease:s0-s1,relativeEntropy:rel})
}
for(let n of [1,2,4,16,64,256]){
 let q=n/(1+n),s=0,mean=0;for(let k=0;k<Math.ceil(100*(n+1));k++){let p=(1-q)*q**k;s-=p*Math.log(p||1);mean+=k*p}
 let g=(n+1)*Math.log(n+1)-n*Math.log(n);if(Math.abs(mean-n)>1e-9||Math.abs(g-s)>1e-10)throw Error('clock entropy envelope');
 results.clock.push({mean:n,maxEntropy:g,numericalGeometricEntropy:s})
}
for(let M of [16,64,128,256]){
 let out={M,meanReturn:0,trajectory:[]};
 for(let k=1;k<=M;k++){let th=Math.PI*k/(M+1),w=2/(M+1)*Math.sin(th)**2;out.meanReturn+=w*w}
 if(Math.abs(out.meanReturn-3/(2*(M+1)))>1e-12)throw Error('mean return');
 for(let t of [5,10,20,40,50]){let a=0,b=0;for(let k=1;k<=M;k++){let th=Math.PI*k/(M+1),w=2/(M+1)*Math.sin(th)**2,p=2*t*Math.cos(th);a+=w*Math.cos(p);b-=w*Math.sin(p)}
  let p0=a*a+b*b;out.trajectory.push({t,p0,resetSuccessForD9Error01:(1-p0)*.99+p0/9})}
 results.head.push(out)
}
console.log(JSON.stringify(results,null,2));
if(process.argv.includes('--write'))fs.writeFileSync(new URL('./dec29l_quiet.json',import.meta.url),JSON.stringify(results,null,2)+'\n')

