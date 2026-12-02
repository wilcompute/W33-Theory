"use strict";
const calc=function calc(){
 const m=x=>(x%3+3)%3,add=(a,b)=>m(a%3+b%3)+3*m((a/3|0)+(b/3|0)),neg=a=>m(-a%3)+3*m(-(a/3|0)),mul=(a,b)=>m(a%3*(b%3)-(a/3|0)*(b/3|0))+3*m(a%3*(b/3|0)+(a/3|0)*(b%3)),sub=(a,b)=>add(a,neg(b)),inv=a=>{for(let b=1;b<9;b++)if(mul(a,b)===1)return b;throw Error("zero")};
 const pw=(a,n)=>{let r=1;for(let i=0;i<n;i++)r=mul(r,a);return r},sum=a=>a.reduce(add,0),dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i]))),mat=(n,k,f)=>Array.from({length:n},(_,i)=>Array.from({length:k},(_,j)=>f(i,j))),T=A=>mat(A[0].length,A.length,(i,j)=>A[j][i]),MM=(A,B)=>mat(A.length,B[0].length,(i,j)=>dot(A[i],T(B)[j])),eye=mat(3,3,(i,j)=>+(i===j)),tr=A=>sum(A.map((r,i)=>r[i])),S=(A,B)=>mat(A.length,A[0].length,(i,j)=>add(A[i][j],B[i][j])),scale=(A,a)=>A.map(r=>r.map(x=>mul(x,a))),outer=(a,b)=>mat(a.length,b.length,(i,j)=>mul(a[i],b[j])),B=[],pairs=[];
 for(let i=0;i<3;i++)for(let j=i;j<3;j++){pairs.push([i,j]);B.push(mat(3,3,(a,b)=>+(a===i&&b===j||a===j&&b===i)))}
 const vec=A=>pairs.map(([i,j])=>A[i][j]),rank=A=>{A=A.map(r=>r.slice());let n=0;for(let j=0;j<A[0].length;j++){let k=A.findIndex((r,i)=>i>=n&&r[j]);if(k<0)continue;[A[n],A[k]]=[A[k],A[n]];let u=inv(A[n][j]);A[n]=A[n].map(x=>mul(x,u));for(let i=0;i<A.length;i++)if(i!==n){let u=A[i][j];A[i]=A[i].map((x,l)=>sub(x,mul(u,A[n][l])))}n++}return n};
 let w=4;if(pw(w,4)!==2||pw(w,8)!==1)throw Error("primitive root");
 let hist={},examples=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++){
   let q=[i,j,k].map(a=>sub(pw(w,a),pw(w,(8-a)%8))),r=dot(q,q),P=S(scale(eye,r),scale(outer(q,q),2)),[x,y,z]=q,C=[[0,neg(z),y],[z,0,neg(x)],[neg(y),x,0]];
   let K=T(B.map(h=>vec(S(MM(MM(P,h),P),scale(P,neg(mul(2,tr(MM(P,h)))))))));
   let D=T(B.map(h=>{let v=h.map(a=>dot(a,q)),R=scale(S(S(scale(h,r),scale(outer(q,q),tr(h))),scale(S(outer(q,v),outer(v,q)),2)),2),A=S(R,scale(eye,neg(tr(R)))),U=MM(C,A);return vec(S(U,T(U)))}));
   let G=T(eye.map(v=>vec(S(outer(q,v),outer(v,q)))).concat([vec(eye)]));
   if(MM(K,G).some(a=>a.some(Boolean))||MM(D,G).some(a=>a.some(Boolean)))throw Error("gauge");
   let key=[q.every(x=>!x)?"zero":r?"nonnull":"isotropic",rank(G),rank(K),rank(D)].join("/");
   hist[key]=(hist[key]||0)+1;if(!r&&q.some(Boolean))examples.push([i,j,k,q]);
 }
 return {field:"F9=F3[i]/(i²+1), primitive eighth root 1+i",L:4,modes:64,hist,isotropic_examples:examples,scope:"Exact rank test of staggered Cotton and TT polynomial symbols modulo3. Not a quantum Hamiltonian spectrum. Fourier extension semisimple since L coprime3; physical complex modes have two TT polarizations."}
};
console.log(JSON.stringify(calc(),null,2));
