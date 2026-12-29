// Run with Node.js. Exact rational rank via modular arithmetic, plus identities.
const I=[[1,0],[0,1]], X=[[0,1],[1,0]], Z=[[1,0],[0,-1]], N=[[-1,0],[0,-1]];
const tr=A=>A[0].map((_,i)=>A.map(r=>r[i]));
const mul=(A,B)=>A.map(r=>tr(B).map(c=>r.reduce((s,x,j)=>s+x*c[j],0)));
const assert=(x,m)=>{if(!x)throw Error(m)};
const eq=(A,B)=>JSON.stringify(A)===JSON.stringify(B);
const tensor=(A,B)=>A.flatMap(r=>B.map(t=>r.flatMap(x=>t.map(y=>x*y))));
const sq=[[0,1,I],[1,2,I],[2,3,I],[3,0,N]];
const big=[[0,1,I],[1,2,I],[2,3,I],[3,0,X],[0,4,I],[4,5,I],[5,6,I],[6,0,Z]];
function mat(n,edges) {
 const d=edges[0][2].length, L=Array.from({length:n*d},()=>Array(n*d).fill(0));
 for(const [a,b,U] of edges) for(let i=0;i<d;i++){
  L[a*d+i][a*d+i]++; L[b*d+i][b*d+i]++;
  for(let j=0;j<d;j++){L[b*d+i][a*d+j]-=U[i][j];L[a*d+j][b*d+i]-=U[i][j]}
 }
 return L;
}
function rank(A){
 const p=1009, mod=x=>(x%p+p)%p, inv=x=>{for(let i=1;i<p;i++)if(mod(x*i)===1)return i;throw Error("not invertible")};
 A=A.map(r=>r.map(mod));let k=0;
 for(let j=0;j<A[0].length&&k<A.length;j++){
  const s=A.findIndex((r,i)=>i>=k&&r[j]);if(s<0)continue;
  [A[k],A[s]]=[A[s],A[k]];
  const f=inv(A[k][j]);A[k]=A[k].map(x=>mod(f*x));
  for(let i=k+1;i<A.length;i++){const c=A[i][j];A[i]=A[i].map((x,l)=>mod(x-c*A[k][l]))}
  k++;
 }
 return k;
}
assert(eq(mul(mul(mul(Z,X),Z),X),N),"square commutator");
const A=mat(4,sq).map((r,i)=>r.map((x,j)=>x-(i===j?2:0)));
assert(eq(mul(A,A),A.map((r,i)=>r.map((_,j)=>i===j?2:0))),"square eigen certificate");
assert(rank(mat(7,big))===14,"joint frustration");
const B=mat(7,big.map(([u,v,U])=>[u,v,tensor(U,U)]));
assert(B.every(r=>r.reduce((s,x,j)=>s+x*(j%4===0||j%4===3?1:0),0)===0),"Bell section");
assert(rank(B)===27,"exact Bell rank: mod lower + explicit kernel upper");
const group=[I];for(const g of group)for(const U of [X,Z]){const h=mul(U,g);if(!group.some(k=>eq(h,k)))group.push(h)}
assert(group.length===8,"eight sheets");
for(const [n,graph,gs] of [[4,sq,[I,N]],[7,big,group]]){
 const G=graph.flatMap(([u,v,U])=>gs.map((g,i)=>[u*gs.length+i,v*gs.length+gs.findIndex(h=>eq(h,mul(U,g))),U]));
 for(let j=0;j<2;j++){
  const f=Array.from({length:n*gs.length},(_,i)=>gs[i%gs.length].map(r=>r[j])).flat();
  assert(mat(n*gs.length,G).every(r=>r.reduce((s,x,i)=>s+x*f[i],0)===0),"encoded sections")
 }
 const L=mat(n*gs.length,G);
 assert(rank(L)===L.length-2,"full input survives cover");
}
console.log("square exact (H-2I)^2=2I; bouquet rank 14; Bell-doubled rank 27 of 28; connected 2- and 8-sheet covers preserve two zero modes each");


