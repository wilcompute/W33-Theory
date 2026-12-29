// Node.js; no external libraries.
const assert=(x,m)=>{if(!x)throw Error(m)};
const bits=x=>x.toString(2).split("1").length-1;
const swap=(a,b)=>[a,b];
const A=[1,0,4,3,2], B=[2,3,0,1,4];
assert(A.every((x,i)=>A[x]===i)&&B.every((x,i)=>B[x]===i),"latch involutions");
const edges=[];
for(const g of [A,B])for(let i=0;i<5;i++)if(g[i]>i)edges.push([i,g[i]]);
assert(JSON.stringify(edges.sort())===JSON.stringify([[0,1],[0,2],[1,3],[2,4]]),"P5");
for(let m=1;m<=4;m++){
 const n=1<<(2*m), count=2*n;
 const q=(x,p)=>2*x+p;
 const step=(x,p,i)=>[x^(1<<i),p^((i%2)?((x>>(i-1))&1):0)];
 const seen=new Set([0]), todo=[0];
 for(const h of todo){
  const x=h>>1,p=h&1;
  for(let i=0;i<2*m;i++){
   const [y,r]=step(x,p,i),t=q(y,r);
   const [z,s]=step(y,r,i);assert(z===x&&s===p,"involution");
   if(!seen.has(t)){seen.add(t);todo.push(t)}
   for(let j=0;j<2*m;j++)if(i!==j){
    const [w,k]=step(y,r,j), [u,l]=step(x,p,j), [v,o]=step(u,l,i);
    assert(w===v&&((k^o)===+(i>>1===j>>1)),"local holonomy");
   }
  }
 }
 assert(seen.size===count,"cover connectivity");
 // One square factor, odd parity Fourier block (basis a,b masks).
 const M=Array.from({length:4},(_,x)=>Array.from({length:4},(_,y)=>{
  for(let i=0;i<2;i++){const [z,r]=step(x,0,i);if(y===z)return r?1:-1}
  return 0;
 }));
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)
  assert(M[i].reduce((s,r,k)=>s+r*M[k][j],0)===(i===j?2:0),"twisted polynomial");
 const gp=Math.min(2,m*(2-Math.sqrt(2)));
 console.log(m,"shared sheets",count,"local sheets",n*(1<<m),"shared gap",gp,"local gap",2-Math.sqrt(2));
}
console.log("latch P5 gap",2-2*Math.cos(Math.PI/5),"completion",2/5);


