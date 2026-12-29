// Node.js without external packages; perturbative combinatorics & exact diagonalization.
const assert=(x,m)=>{if(!x)throw Error(m)};
const gcd=(a,b)=>b?gcd(b,a%b):a;
const eq=(i,j,p,q)=>i*q===j*p;
function choose(n,k){let x=1;for(let i=1;i<=k;i++)x=x*(n-i+1)/i;return Math.round(x)}
function jacobi(A){
 const n=A.length;
 for(let it=0;it<100*n*n;it++){
  let m=0,p=0,q=1;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>m){m=Math.abs(A[i][j]);p=i;q=j}
  if(m<1e-14)return A.map((r,i)=>r[i]).sort((a,b)=>a-b);
  const a=A[p][p],b=A[q][q],c=A[p][q],t=0.5*Math.atan2(2*c,b-a),u=Math.cos(t),v=Math.sin(t);
  for(let k=0;k<n;k++)if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=u*x-v*y;A[k][q]=A[q][k]=v*x+u*y}
  A[p][p]=u*u*a-2*u*v*c+v*v*b;A[q][q]=v*v*a+2*u*v*c+u*u*b;A[p][q]=A[q][p]=0;
 }
 throw Error("Jacobi failed convergence")
}
for(const [p,q] of [[6,9],[9,28],[9,126],[28,126]]){
 let d=gcd(p,q),a=p/d,b=q/d;
 let lock=[];for(let i=0;i<p;i++)for(let j=0;j<q;j++)if(eq(i,j,p,q)) lock.push([i,j]);
 assert(lock.length===d,"lock count");
 if(d>1){
  const paths=(a,b,i=0,j=0)=>i===a&&j===b?1:((i<a?paths(a,b,i+1,j):0)+(j<b?paths(a,b,i,j+1):0));
  assert(paths(a,b)===choose(a+b,a),"minimal paths");
 }
 console.log("p,q,gcd,elementary gear steps",p,q,d,a,b);
}
for(const J of [.02,.035,.05,.08]){
 let p=6,q=9,n=p*q,H=Array.from({length:n},()=>Array(n).fill(0));
 for(let i=0;i<p;i++)for(let j=0;j<q;j++){
  let k=i*q+j;H[k][k]=eq(i,j,p,q)?0:1;
  for(const [u,v] of [[(i+1)%p,j],[(i+p-1)%p,j],[i,(j+1)%q],[i,(j+q-1)%q]])H[k][u*q+v]=-J;
 }
 const e=jacobi(H),gap=e[1]-e[0];
 assert(Math.abs(e[2]-e[1])<1e-11&&e[3]>.5,"low band");
 console.log("J,gap,gap/(30 J^5)",J,gap,gap/(30*J**5));
}
// Optical constant-total-number sector: spin-one matrix, ground vector
for(const delta of [0,.5,1,3]) {
 const J=1,w=Math.hypot(delta,2*J),pa=(1-delta/w)/2,pb=1-pa;
 const v=[pb,Math.sqrt(2*pa*pb),pa]; // basis n_A=0,1,2
 const H=[[-delta,-Math.sqrt(2)*J,0],[-Math.sqrt(2)*J,0,-Math.sqrt(2)*J],[0,-Math.sqrt(2)*J,delta]];
 assert(H.every((r,i)=>Math.abs(r.reduce((s,x,k)=>s+x*v[k],0)+w*v[i])<1e-12),"optical ground");
 const visibility=Math.sqrt(2)*(v[0]*v[1]+v[1]*v[2]);
 assert(Math.abs(visibility-2*J/w)<1e-12,"relative visibility");
 const h=v.reduce((s,x)=>s-(x?x*x*Math.log2(x*x):0),0);
 console.log("optical detuning,gap,visibility,entropy",delta,w,visibility,h);
}


