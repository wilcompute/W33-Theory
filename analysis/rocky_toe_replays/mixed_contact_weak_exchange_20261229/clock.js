// Node.js (no packages). Integer irreducible path census and full cover ED.
const assert=(x,m)=>{if(!x)throw Error(m)};
const mod=(x,n)=>(x%n+n)%n, lock=(a,b)=>mod(a-3*b,9)===0;
function census(len){
 let c={};
 function dfs(a,b,s,n){
  if(n===len){if(lock(a,b)){let k=[a,b,s].join(",");c[k]=(c[k]??0)+1;}return;}
  for(const [x,y] of [[1,0],[-1,0],[0,1],[0,-1]]){
   if(n+1<len&&lock(a+x,b+y))continue;
   dfs(a+x,b+y,mod(s+y*a,3),n+1);
  }
 }
 dfs(0,0,0,0);return c;
}
let c=census(4);
for(const k of ["3,1,0","-3,-1,0"])assert(c[k]===2,"gear r0");
for(const a of [3,-3])for(const s of [1,2])assert(c[[a,Math.sign(a),s].join(",")]===1,"gear r±");
for(const s of [1,2])assert(c[[0,0,s].join(",")]===4,"record loops");
let c3=census(3);assert(c3["0,3,0"]===1&&c3["0,-3,0"]===1,"spectator");
console.log("Fourth-order gear 2,1,1; record-only ±1 counts 4,4; third-order spectator unchanged.");
function jacobi(A){
 let n=A.length;
 for(let it=0;it<100*n*n;it++){
  let m=0,p=0,q=1;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>m){m=Math.abs(A[i][j]);p=i;q=j}
  if(m<1e-14)return A.map((r,i)=>r[i]).sort((a,b)=>a-b);
  let a=A[p][p],b=A[q][q],c=A[p][q],t=0.5*Math.atan2(2*c,b-a),u=Math.cos(t),v=Math.sin(t);
  for(let k=0;k<n;k++)if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=u*x-v*y;A[k][q]=A[q][k]=v*x+u*y}
  A[p][p]=u*u*a-2*u*v*c+v*v*b;A[q][q]=v*v*a+2*u*v*c+u*u*b;A[p][q]=A[q][p]=0;
 }
 throw Error("Jacobi failed")
}
function eig(J){
 const n=81,H=Array.from({length:n},()=>Array(n).fill(0));
 const ix=(a,b,s)=>9*mod(a,9)+3*mod(b,3)+mod(s,3);
 for(let a=0;a<9;a++)for(let b=0;b<3;b++)for(let s=0;s<3;s++){
  const i=ix(a,b,s);H[i][i]=lock(a,b)?0:1;
  for(const e of [-1,1]){
   H[i][ix(a+e,b,s)]=-J;
   H[i][ix(a,b+e,s+e*a)]=-J;
  }
 }
 assert(H.every((r,i)=>r.every((x,j)=>x===H[j][i])),"Hermitian");
 return jacobi(H)
}
for(const J of [.02,.04,.06,.08]){
 const e=eig(J);assert(e[9]>.5,"9-band");
 console.log("J, low gap vector /J^4",J,e.slice(0,9).map(v=>(v-e[0])/J**4));
}
const det=2*(32*6-8**2)/44**2;
assert(Math.abs(det-16/121)<1e-15,"record determinant");
let pi=(1+Math.sqrt(57)/11)/2,h=-pi*Math.log2(pi)-(1-pi)*Math.log2(1-pi);
console.log("postselect leaves initial state: gear probability",3/11,"record entanglement bits",h);


