"use strict";
const calc=function calc(){
 const mod=x=>(x%3+3)%3, normalize=v=>v.map(x=>mod(x*(v.find(x=>x!==0)===1?1:2)));
 const pts=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){let v=[a,b,c,d];if(v.some(x=>x)&&v.find(x=>x!==0)===1)pts.push(v)}
 const pair=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]);
 const lookup=new Map(pts.map((p,i)=>[p.join(""),i])),lines=new Map();
 for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++)if(pair(pts[i],pts[j])===0){const a=pts[i],b=pts[j];let z=[i,j,lookup.get(normalize(a.map((v,k)=>mod(v+b[k]))).join("")),lookup.get(normalize(a.map((v,k)=>mod(v+2*b[k]))).join(""))].sort((a,b)=>a-b);if(new Set(z).size!==4)throw Error("line");lines.set(z.join(","),z)}
 let L=[...lines.values()],n=pts.length; if(n!==40||L.length!==40)throw Error("W33");
 const N=pts.map((_,i)=>L.map(l=>+l.includes(i)));const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);const NN=N.map(a=>N.map(b=>dot(a,b)));const A=NN.map((a,i)=>a.map((v,j)=>v-(i===j?4:0)));
 if(!A.every(r=>r.reduce((s,v)=>s+v,0)===12)||!A.every((a,i)=>A.every((b,j)=>dot(a,b)===(i===j?12:A[i][j]===1?2:4))))throw Error("srg");
 function rank(A,p=101){let B=A.map(r=>r.map(x=>(x%p+p)%p)),i=0;for(let j=0;j<B[0].length&&i<B.length;j++){let k=B.findIndex((r,k)=>k>=i&&r[j]);if(k<0)continue;[B[k],B[i]]=[B[i],B[k]];let inv=1;while(inv*B[i][j]%p!==1)inv++;B[i]=B[i].map(x=>x*inv%p);for(let l=0;l<B.length;l++)if(l!==i){let c=B[l][j];B[l]=B[l].map((v,h)=>(v-c*B[i][h]+p*p)%p)}i++}return i}
 if(rank(N)!==25)throw Error("rank");
 const dim=(n,k)=>n*(n+1)/2-k*(k+1)/2;
 // Check full Lie closure via modular basis generation, independently of theorem for rings.
 function closure(n){const D=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>j===(i+1)%n?1:j===(i+n-1)%n?-1:0));const p=101;let piv=new Map(),basis=[];function add(v){v=v.map(x=>(x%p+p)%p);for(let j=0;j<v.length;j++){if(!v[j])continue;if(piv.has(j)){let b=piv.get(j),c=v[j];v=v.map((x,i)=>(x-c*b[i]+p*p)%p)}else{let c=1;while(c*v[j]%p!==1)c++;v=v.map(x=>x*c%p);piv.set(j,v);basis.push(v);return}}}for(let i=0;i<n;i++)add(D.flatMap((r,j)=>j===i?r:Array(n).fill(0)));
 for(let i=0;i<basis.length;i++)for(let j=0;j<i;j++){let a=basis[i],b=basis[j];let v=Array.from({length:n*n},(_,z)=>{let x=Math.floor(z/n),y=z%n,s=0;for(let k=0;k<n;k++)s+=a[x*n+k]*b[k*n+y]-b[x*n+k]*a[k*n+y];return s});add(v)}
 const k=n-rank(D);if(basis.length!==dim(n,k))throw Error("closure");return {n,k,dimension:basis.length,local_generators:n}}
 return {rings:[5,6,7,8,9,10].map(closure),W33:{points:40,lines:40,incidence_rank:25,skew_rank:50,kernel:30,local_generators:80,closure_dimension:dim(80,30)},scope:"Exact connected skew adjacency Lie closure S D for symmetric S. Native W33 incidence skew block, not a continuum diffeomorphism or gravity constraint algebra."}
};
console.log(JSON.stringify(calc(),null,2));
