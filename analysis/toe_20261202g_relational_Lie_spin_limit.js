"use strict";
const calc=function calc(){
 const rows=[];
 for(const [L,d] of [[8,1],[12,1],[4,2],[3,3]]){
  const n=L**d,pts=Array.from({length:n},(_,a)=>Array.from({length:d},(_,j)=>Math.floor(a/L**j)%L));
  const dist=(i,j)=>pts[i].reduce((s,x,k)=>s+Math.min(Math.abs(x-pts[j][k]),L-Math.abs(x-pts[j][k])),0);
  let S=new Set();for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(dist(i,j)===1)S.add(i*n+j);
  let history=[{depth:0,dimension:S.size,maxRange:1}];
  while(S.size<n*(n-1)){
   let T=new Set(S);
   for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(S.has(i*n+j))for(let k=0;k<n;k++)if(k!==i&&S.has(j*n+k))T.add(i*n+k);
   if(T.size===S.size)throw Error("no closure");S=T;
   history.push({depth:history.length,dimension:S.size,maxRange:Math.max(...[...S].map(a=>dist(a/n|0,a%n)))});
  }
  rows.push({L,d,n,history,fullDimension:n*(n-1)});
 }
 // Direct exact check [Lij,Ljk]=Lik-Lij and canonical moment-map coefficient scaling.
 const n=5,mat=(i,j)=>Array.from({length:n},(_,a)=>Array.from({length:n},(_,b)=>+(a===i&&b===j)-+(a===i&&b===i))),mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0))),sub=(A,B)=>A.map((r,i)=>r.map((x,j)=>x-B[i][j]));let tests=0;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)if(i!==j&&j!==k&&i!==k){let A=mat(i,j),B=mat(j,k);if(JSON.stringify(sub(mul(A,B),mul(B,A)))!==JSON.stringify(sub(mat(i,k),A)))throw Error("comm");tests++}
 let spin=[];for(let N of [10,100,1000,10000])for(let nmax of [1,4,8])if(nmax<=N)spin.push({N,nmax,commutatorError:nmax/N,raisingRelativeError:1-Math.sqrt(1-nmax/(2*N)),singleOscillatorGapAtNmax:1-(2*nmax+1)/(2*N)});
 return {rows,commutatorChecks:tests,spin,scope:"Exact relational matrix Lie closure and spin-one collective commutator bound. Discrete transformations do not obey ordinary pointwise Leibniz; no nonlinear Einstein closure. Spin limit assumes low occupation, no dynamical protection of that regime."}
};
console.log(JSON.stringify(calc(),null,2));
