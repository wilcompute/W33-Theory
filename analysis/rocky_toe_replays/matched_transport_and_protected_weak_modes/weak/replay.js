'use strict';
const assert=require('node:assert/strict');
const valuation=j=>{let n=1; while(j%2===0){j/=2;n++} return n};
const Ls=Array.from({length:4},(_,j)=>valuation(j+1)), edges=[];
let cursor=Ls.length, arms=[];
for(let j=1;j<Ls.length;j++) edges.push([j-1,j,1]);
for(let j=0;j<Ls.length;j++){
 let pair=[];
 for(let a=0;a<2;a++){
  const ids=Array.from({length:2*Ls[j]},()=>cursor++);
  pair.push(ids);
  edges.push([j,ids[0],.8]);
  for(let k=1;k<ids.length;k++)edges.push([ids[k-1],ids[k],k%2?.2:1]);
 }
 arms.push(pair);
}
const H=Array.from({length:cursor},()=>new Float64Array(cursor));
for(const [i,j,w] of edges) H[i][j]=H[j][i]=w;
let eq=0;
for(let j=0;j<arms.length;j++){
 const [A,B]=arms[j], p=Array.from({length:cursor},(_,k)=>k);
 for(let k=0;k<A.length;k++){p[A[k]]=B[k];p[B[k]]=A[k]}
 for(let a=0;a<cursor;a++)for(let b=0;b<cursor;b++){assert.equal(H[p[a]][p[b]],H[a][b]);eq++}
 for(let k=0;k<A.length;k++)for(let a=0;a<cursor;a++){
   const x=H[a][A[k]]-H[a][B[k]];
   if(!A.includes(a)&&!B.includes(a))assert.equal(x,0);
   if(A.includes(a)){const l=A.indexOf(a);assert.equal(x,Math.abs(l-k)===1?(Math.max(l,k)%2?.2:1):0)}
 }
}
let mass=0;
const hist=Array(18).fill(0);
for(let j=1;j<=65536;j++){const n=valuation(j);hist[n]++;mass+=n}
for(let n=1;n<=16;n++)assert.equal(hist[n],2**(16-n))
assert.equal(hist[17],1);
function inverseNorm(n,t,u,r){
 const trailing=Array(n).fill(1), leading=Array(n).fill(1);
 for(let i=1;i<n;i++)leading[i]=leading[i-1]*t[i-1]/u[i-1];
 for(let i=n-2;i>=0;i--)trailing[i]=trailing[i+1]*t[i+1]/u[i];
 const B=trailing.map((x,i)=>leading.map((y,j)=>j<=i?x*y:0));
 const mv=(M,x)=>M.map(row=>row.reduce((acc,v,i)=>acc+v*x[i],0));
 const BT=B.map((_,i)=>B.map(row=>row[i]));
 let x=leading, val;
 for(let k=0;k<25;k++){
   let y=mv(BT,mv(B,x)); let a=Math.hypot(...y); x=y.map(v=>v/a);
   val=Math.hypot(...mv(B,x));
 }
 assert(val>=1-1e-13&&val<=1/(1-r*r)+1e-13);
 return 1/val;
}
const rows=[];
for(const r of [.2,.5,.8,2**(-6.5)]){
 const x=[4,12,32,100].map(n=>{
  const t=Array(n).fill(r), u=Array(n-1).fill(1);
  return inverseNorm(n,t,u,r);
 });
 for(let n of [6,31,101]){
   inverseNorm(n,Array.from({length:n},(_,i)=>r*(.9+.09*Math.cos(i))),
   Array.from({length:n-1},(_,i)=>1.1+.05*Math.sin(i)),r);
 }
 assert(Math.abs(x[3]-(1-r*r))<1e-11);rows.push({r,normalizedSigma:x,limit:1-r*r,stiffnessExponent:Math.log(2)/(2*Math.log(1/r))});
}
console.log(JSON.stringify({swapIdentities:eq,physicalSites:cursor,nestedSample:65536,meanLength:mass/65536,rows},null,2));

