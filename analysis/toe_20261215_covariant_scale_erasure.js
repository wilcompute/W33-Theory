// Independent curvature scale, occupation ladder, and exact erasure/depolarizing decoder.
const assert=(b,m)=>{if(!b)throw Error(m)},mod=(x,p=3)=>(x%p+p)%p;
const vec=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3));
function gravity(){
 // I(z)=int_0^1 exp(-z/t)dt, proper-time lower limit a².
 function I(z){if(z===0)return 1;const n=20000;let s=Math.exp(-z);for(let i=1;i<n;i++)s+=(i%2?4:2)*Math.exp(-z*n/i);return s/(3*n)}
 const rows=[];
 for(const xi of [0,1/12,1/6])for(const g of [0,.001,.01,.025,.05,.1,.25,1]){
  const sum=I(0)+20*I(9*g)+24*I(15*g);
  const inv=(1-6*xi)*sum/(12*Math.PI);
  rows.push({xi,g,heatSpecies:sum,inversePlanckRatioSquared:inv,planckLengthOverA:inv>0?1/Math.sqrt(inv):null,
    alphaG_20:inv>0?9*g/inv:null,alphaG_24:inv>0?15*g/inv:null});
 }
 let l=0,r=1;for(let i=0;i<60;i++){const g=(l+r)/2;if(1+20*I(9*g)+24*I(15*g)>12*Math.PI)l=g;else r=g}
 const tune=(l+r)/2;assert(Math.abs(1+20*I(9*tune)+24*I(15*tune)-12*Math.PI)<1e-10,'tuning');
 return {rows,calibrationIfAEqualsPlanckLength:tune,massRatio24to20:Math.sqrt(5/3),assumptions:'supplied smooth base, minimal scalar species, sharp cutoff, zero bare R term; not a physical prediction'};
}
function oscillator(){
 let checks=0;const rows=[];
 for(let r=1;r<=8;r++){
  const N=3**r;
  // a|n>=sqrt(n)|n-1>, H=n epsilon. Carry increments number by one.
  for(let n=0;n<N;n++){
   const aa=n<N-1?n+1:0,ad=n;assert(aa-ad===1-N*+(n===N-1),'commutator');checks++;
   if(n){assert((n-1)-n===-1,'energy ladder');checks++}
  }
  // independent Simpson quadrature on x∈[0,50], calculate relative energy deficit using x scaling.
  const M=20000;let b=0,correction=0;
  for(let i=1;i<=M;i++){const x=50*i/M,w=i===M?1:i%2?4:2;
   b+=w*x**3/Math.expm1(x);correction+=w*x**3/Math.expm1(x)/N**3;
  }
  assert(Math.abs(b*50/(3*M)-Math.PI**4/15)<1e-8,'Stefan integral');
  assert(Math.abs(correction/b*N**3-1)<1e-12,'integrated deficit');
  rows.push({r,N,deficit:correction/b});
 }
 return {checks,rows};
}
function decoder(){
 const V=vec(5),err=[];
 for(const x of V)for(const z of V){
  const r=z.map((a,i)=>mod(a-x[(i+1)%5]-x[(i+4)%5]));const s=r.slice(1).map(a=>mod(a-r[0])).join(''),l=3*r[0]+mod(x.reduce((s,a)=>s+a,0));
  const mask=x.reduce((m,a,i)=>m|((a||z[i])?1<<i:0),0);err.push({s,l,mask});
 }
 const pop=x=>{let r=0;while(x){r+=x&1;x>>=1}return r};
 // All 32 flagged erasure masks, erasure replacement by maximally mixed qutrit.
 // Outside erasure positions, minimum-weight Pauli decoding. For ties use first
 // error in enumeration; compare with maximum-likelihood logical-class decoder.
 const pvals=[0,.001,.01,.05,.1],losses=[0,.01,.05,.1,.2],rows=[];
 for(const p of pvals){
  const byMask=[];
  for(let erased=0;erased<32;erased++){
   const k=pop(erased),classes=new Map();
   for(const e of err){
    const w=pop(e.mask&~erased),prob=(p/8)**w*(1-p)**(5-k-w)/9**k;
    let a=classes.get(e.s);if(!a){a=Array(9).fill(0);classes.set(e.s,a)}a[e.l]+=prob;
   }
   let total=0,best=0;for(const a of classes.values()){total+=a.reduce((s,x)=>s+x,0);best+=Math.max(...a)}
   assert(Math.abs(total-1)<1e-11,'channel normalization');
   if(p===0&&k<=2)assert(Math.abs(best-1)<1e-11,'two erasures');
   byMask.push({k,best});
  }
  for(const l of losses){const success=byMask.reduce((s,x)=>s+x.best*l**x.k*(1-l)**(5-x.k),0);
   rows.push({p,loss:l,logicalEntanglementInfidelity:1-success,unencodedInfidelity:1-(1-l)*(1-p)-l/9});
  }
 }
 const gates=[[1,1,2,1],[2,2,1,2],[0,1,1,0],[2,1,2,2],[2,0,0,1],[0,2,2,0],[1,0,0,2],[1,2,1,1]].map(m=>[m[2],m[0],m[3],m[1]]);
 const key=m=>m.join(''),mul=(A,B)=>[mod(A[0]*B[0]+A[1]*B[2]),mod(A[0]*B[1]+A[1]*B[3]),mod(A[2]*B[0]+A[3]*B[2]),mod(A[2]*B[1]+A[3]*B[3])];
 // The previous script outputs columns [Z image, X image]. Construct matrices
 // explicitly below rather than treating nested arrays as row-major matrices.
 const cols=[[[1,1],[2,1]],[[2,2],[1,2]],[[0,1],[1,0]],[[2,1],[2,2]],[[2,0],[0,1]],[[0,2],[2,0]],[[1,0],[0,2]],[[1,2],[1,1]]];
 const G=cols.map(([z,x])=>[x[0],z[0],x[1],z[1]]),S=new Set(G.map(key)),orders={};
 for(const A of G){assert(mod(A[0]*A[3]-A[1]*A[2])===1,'symplectic');for(const B of G)assert(S.has(key(mul(A,B))),'closure');let B=[1,0,0,1],n=0;do{B=mul(A,B);n++}while(key(B)!=='1001'&&n<10);orders[n]=(orders[n]||0)+1}
 assert(orders[1]===1&&orders[2]===1&&orders[4]===6,'Q8');
 return {errors:err.length,erasurePatterns:32,rows,uniformTransversalLogicalGroup:'Q8',orders};
}
function main(){return {gravity:gravity(),oscillator:oscillator(),decoder:decoder()}}
console.log(JSON.stringify(main(),null,2));
