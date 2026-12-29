// Node.js; exact integer path replays in Q space plus real-matrix spectra.
const assert=(x,m)=>{if(!x)throw Error(m)};
const mod=(x,n)=>(x%n+n)%n;
const locks=(a,b)=>mod(a-3*b,9)===0;
function census(length){
 let C={};
 function dfs(a,b,n,x,z,sign){
  if(n===length){
    if(locks(a,b)){
     let key=[a,b,x,z].join(",");
     let t=C[key]??[0,0];t[0]++;t[1]+=sign;C[key]=t;
    }
    return;
  }
  for(const [i,j] of [[1,0],[-1,0],[0,1],[0,-1]]){
   let A=a+i,B=b+j;
   if(n+1<length&&locks(A,B))continue;
   dfs(A,B,n+1,x^+(i!==0),z^+(j!==0),sign*(j&&x?-1:1));
  }
 }
 dfs(0,0,0,0,0,1);return C
}
const n3=census(3),n4=census(4),n5=census(5),n7=census(7);
assert(JSON.stringify(n3["0,3,0,1"])==="[1,1]"&&JSON.stringify(n3["0,-3,0,1"])==="[1,1]","spectator");
assert(JSON.stringify(n4["3,1,1,1"])==="[4,0]","gear cancellation");
assert(JSON.stringify(n5["3,-2,1,0"])==="[10,2]","next gear");
console.log("B loop order3",n3["0,3,0,1"],n3["0,-3,0,1"]);
console.log("gear order4",n4["3,1,1,1"],"order5",n5["3,-2,1,0"],"order7",n7["-6,1,0,1"]);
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
function eig(J,pauli){
 const d=pauli?2:1,N=27*d,H=Array.from({length:N},()=>Array(N).fill(0));
 const ix=(a,b,c)=>d*(3*mod(a,9)+mod(b,3))+c;
 for(let a=0;a<9;a++)for(let b=0;b<3;b++)for(let c=0;c<d;c++){
  let i=ix(a,b,c);H[i][i]=locks(a,b)?0:1;
  for(const s of [-1,1]){
   H[i][ix(a+s,b,pauli?1-c:c)]=-J;
   H[i][ix(a,b+s,c)]=-J*(pauli&&c===1?-1:1);
  }
 }
 return jacobi(H)
}
for(const J of [.04,.06,.08,.12]){
 const e=eig(J,false),f=eig(J,true);
 assert(e[3]>.5&&f[6]>.5,"bands");
 console.log("J,scalar spread / (12J^4),quiet-to-other split/(4J^3), quiet width / J^7",
 J,(e[2]-e[0])/(12*J**4),(f[3]-f[2])/(4*J**3),(f[2]-f[0])/J**7);
}
// Exact integer numerator over products of positive denominators; even potential cancels
function coeff(w){let [a,b,c,d,e,f]=[w[1],w[2],w[3],w[6],w[7],w[8]];
 return -(1/(a*b*c))+1/(a*b*f)-1/(a*e*f)+1/(d*e*f)}
assert(coeff([0,1,1,1,1,1,1,1,1])===0,"symmetric");
assert(coeff([0,1,1,2,1,1,1,1,1])===.5,"asymmetric restores");


