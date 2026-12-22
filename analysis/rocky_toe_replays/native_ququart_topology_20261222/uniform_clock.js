console.log(JSON.stringify((()=>{
// Arithmetic invariance of equal-strength history cube, flat connections and overlap counterexample.
const enc=x=>x[0]+3*x[1]+9*x[2];
const dec=x=>[x%3,Math.floor(x/3)%3,Math.floor(x/9)];
const swap=(a,i,j)=>{const b=a.slice();[b[i],b[j]]=[b[j],b[i]];return b};
const wt=x=>(x&1)+((x>>1)&1)+((x>>2)&1);
function W(a,k){if(k>=2)a=swap(a,0,2);if(k>=3)a=swap(a,0,1);return a}
function Wi(a,k){if(k>=3)a=swap(a,0,1);if(k>=2)a=swap(a,0,2);return a}
let squares=0,edges=0,endpoints=0;
for(let j=0;j<27;j++){
 const a=dec(j),long=a.reduce((x,y)=>x+y)%3===1,n=long?3:1,N=1<<n;
 const w=(x)=>long?wt(x):0;
 const sign=(x)=>+(long&&x===N-1);
 const op=(x,y,u)=>[W(Wi(u,w(x)),w(y)),sign(x)^sign(y)];
 for(let x=0;x<N;x++)for(let i=0;i<n;i++){
  let y=x^(1<<i),[v,s]=op(x,y,W(a,w(x))),[u,t]=op(y,x,v);
  if(enc(u)!==enc(W(a,w(x)))||(s^t))throw Error('edge involution');
  edges++;
  for(let k=i+1;k<n;k++){
   let z=x^(1<<k),f=y^(1<<k),[c,p]=op(y,f,v),[d,q]=op(x,z,W(a,w(x))),[e,r]=op(z,f,d);
   if(enc(c)!==enc(e)||(s^p^q^r))throw Error('non-flat square');
   squares++;
  }
 }
 // Product of commuting dressed flips; factors -i at pi. Endpoint gauge -1 for Q3.
 let x=0,u=a,g=0;for(let i=0;i<n;i++){
  let y=x^(1<<i),[v,s]=op(x,y,u);x=y;u=v;g^=s;
 }
 if(enc(u)!==enc(W(a,w(N-1)))||((3*n+2*g)%4)!==3)throw Error('terminal');
 endpoints++;
}
// Dependent events A<B: P3 path; AB−BA sends initial vertex to terminal, up to sign and coefficient 1/4.
const A=[[0,1,0],[1,0,0],[0,0,0]],B=[[0,0,0],[0,0,1],[0,1,0]];
const comm=A[2].reduce((u,a,i)=>u+a*B[i][0]-B[2][i]*A[i][0],0);
if(comm!==-1)throw Error('ordered causality');
return {edges,squares,endpoints,dependentCommutatorAbs:Math.abs(comm)/4,dependentFidelityAtPi:(1-Math.cos(Math.PI/Math.sqrt(2)))**2/4};
})(),null,2));
