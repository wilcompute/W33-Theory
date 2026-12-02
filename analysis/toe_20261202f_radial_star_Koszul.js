"use strict";
const calc=function calc(){
 const f=n=>n*(n+4)*(n+8),roots=[-8,-4,0],blocks=[];
 for(let i=0;i<roots.length;i++){
  let lo=roots[i],hi=roots[i+1]??null,weights=Array.from({length:hi===null?10:hi-lo},(_,j)=>lo+j);
  let norms=weights.map(n=>f(n+1)),positive=norms.every(v=>v>=0);
  blocks.push({lowest:lo,highest:hi===null?null:hi-1,dimension:hi===null?"infinite":hi-lo,raising_norm_squared:norms,positiveStar:positive});
 }
 const n=4,E=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?-8+i:0)),X=E.map((r,i)=>r.map((_,j)=>i===j+1?1:0)),Y=E.map((r,i)=>r.map((_,j)=>j===i+1?f(-8+j):0));
 const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0))),sub=(A,B)=>A.map((r,i)=>r.map((x,j)=>x-B[i][j])),eq=(A,B)=>JSON.stringify(A)===JSON.stringify(B);
 if(!eq(sub(mul(E,X),mul(X,E)),X)||!eq(sub(mul(E,Y),mul(Y,E)),Y.map(r=>r.map(x=>-x))))throw Error("bracket");
 let G=[1,21,504,7560];if(!eq(mul(X,Y),E.map((r,i)=>r.map((x,j)=>i===j?f(x):0)))||!eq(mul(Y,X),E.map((r,i)=>r.map((x,j)=>i===j?f(x+1):0))))throw Error("products");
 if(X.some((r,i)=>r.some((x,j)=>G[i]*x!==G[j]*Y[j][i])))throw Error("star");
 let degs=[3,11,15,23],betti=Array(53).fill(0);for(let mask=0;mask<16;mask++){let d=degs.reduce((s,x,i)=>s+((mask>>i&1)?x:0),0);betti[d]++}
 const bin=(n,k)=>{let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a.toString()};
 return {blocks,finiteGram:G,finiteMatrices:{E,X,Y},genericMomentRank:26,redundantKoszulRank:52,rawKoszulRanks:[0,1,2,3,26,52].map(k=>[k,bin(52,k)]),F4InvariantExteriorDegrees:betti.map((b,i)=>[i,b]).filter(r=>r[1]),scope:"Positive-star simple weight ladders of radial GWA only; does not extend to full residual sl3. Generic invertible Jordan chart classical Koszul homology ranks, not full derived quantum BRST."}
};
console.log(JSON.stringify(calc(),null,2));
