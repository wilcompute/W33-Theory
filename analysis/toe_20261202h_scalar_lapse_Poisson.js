"use strict";
const calc=function calc(){
 let seed=20261202;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};let rows=[];
 for(let L of [3,4,5]){let n=L**3,coord=Array.from({length:n},(_,x)=>[x%L,Math.floor(x/L)%L,Math.floor(x/L**2)]),idx=x=>x[0]+L*x[1]+L**2*x[2],edges=coord.flatMap((x,i)=>[0,1,2].map(a=>[i,idx(x.map((v,b)=>(v+(a===b?1:0))%L)),a]));let tests=0,largest=0;
  for(let lam of [0,1,3])for(let trial=0;trial<20;trial++){
   let phi=coord.map(()=>rand(7)-3),pi=coord.map(()=>rand(7)-3),N=coord.map(()=>rand(7)-3),M=coord.map(()=>rand(7)-3);
   let grad=S=>{let a=phi.map((v,i)=>S[i]*(2*v+lam*v**3)),b=pi.map((v,i)=>S[i]*v);for(let [x,y] of edges){let v=(S[x]+S[y])*(phi[y]-phi[x]);a[x]-=v;a[y]+=v}return [a,b]};
   let [a,b]=grad(N),[c,d]=grad(M),pb=a.reduce((s,v,i)=>s+v*d[i]-b[i]*c[i],0),rhs=edges.reduce((s,[x,y])=>s+(pi[x]+pi[y])*(phi[y]-phi[x])*(N[x]*M[y]-M[x]*N[y]),0);
   if(pb!==rhs)throw Error("HH");tests++;largest=Math.max(largest,Math.abs(pb));
  }rows.push({L,n,tests,max_abs_bracket:largest});
 }
 const B=(x,y)=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>(+(i===x)+ +(i===y))*(+(j===y)- +(j===x)))),mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,i)=>s+v*B[i][j],0))),a=B(0,1),b=B(1,2),ab=mul(a,b),ba=mul(b,a),br=ab.map((r,i)=>r.map((x,j)=>x-ba[i][j]));
 if(!br[0][2]||!br[2][0])throw Error("range");
 return {rows,edge_generator_a:a,edge_generator_b:b,commutator:br,scope:"Exact integer Poisson normal-normal matter bracket for nearest-neighbor scalar Hamiltonian with any onsite potential (tested quadratic+quartic). Local edge momentum generators do not close at nearest-neighbor range; not full gravitational constraint closure."}
};
console.log(JSON.stringify(calc(),null,2));
