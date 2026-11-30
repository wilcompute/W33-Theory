"use strict";
function run(){
const p=1009,a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),m=x=>(x%p+p)%p,mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),A=(x,s)=>{if(!x)throw Error(s)},mm=(x,y)=>mat(x.length,y[0].length,(i,j)=>m(x[i].reduce((s,v,k)=>s+v*y[k][j],0))),tr=x=>x[0].map((_,i)=>x.map(r=>r[i])),key=x=>x.flat().join(","),iv=x=>{let y=1;for(let e=p-2;e;e>>=1){if(e&1)y=m(y*x);x=m(x*x)}return y},diag=x=>mat(x.length,x.length,(i,j)=>i===j?x[i]:0);
function inv(x){let n=x.length,X=x.map((r,i)=>r.concat(a(n,j=>+(i===j))).map(m));for(let i=0;i<n;i++){let k=X.findIndex((r,j)=>j>=i&&r[i]);if(k<0)return null;[X[i],X[k]]=[X[k],X[i]];let z=iv(X[i][i]);X[i]=X[i].map(v=>m(v*z));for(let j=0;j<n;j++)if(i!==j){let t=X[j][i];X[j]=X[j].map((v,k)=>m(v-t*X[i][k]))}}return X.map(r=>r.slice(n))}
let count=0;for(let k=1;k<=100;k++){let Y=mat(3,3,(i,j)=>m(k*(i+1)**2+17*(j+1)**2+13*i*j+k*k*(i===j))),F=mat(3,3,(i,j)=>m(k*(i+j+1)+19*i*j+5*(i===j))),Fi=inv(F);if(!Fi)continue;let L=diag([1,iv(3),iv(81)]),baseline=mm(mm(mm(mm(L,Y),Fi),tr(Y)),L);for(let n=0;n<7;n++){let N=diag([iv(3**n),iv(3**(n+1)),1]),M=mm(mm(L,Y),N),R=mm(mm(N,F),N),actual=mm(mm(M,inv(R)),tr(M));A(key(actual)===key(baseline),"seesaw");count++}}
return {status:"PASS",modular_checks:count,prime:p,scope:"exact leading tree-level Schur complement, not all-orders physical light eigenvalues or a predicted PMNS spectrum"}
}
console.log(JSON.stringify(run(),null,2));
