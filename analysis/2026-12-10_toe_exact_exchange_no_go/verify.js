"use strict";
function verify(){
 const ck=(x,m)=>{if(!x)throw Error(m)},states=[];for(let i=0;i<6;i++)for(let j=i;j<6;j++){let a=Array(6).fill(0);a[i]++;a[j]++;states.push(a)}
 const key=a=>a.join(""),loc=new Map(states.map((a,i)=>[key(a),i])),v=[[1,1],[-1,1],[0,-2]],n=states.length;
 const B=states.map(a=>Array.from({length:4},(_,k)=>{let i=a.slice(0,3).indexOf(1),j=a.slice(3).indexOf(1);return i<0||j<0?0:v[i][k>>1]*v[j][k&1]}));
 const ops=[];for(let type of ["SWAP","3P0"])for(let i=0;i<3;i++)for(let j=3;j<6;j++){let M=Array.from({length:n},()=>Array(4).fill(0));for(let r=0;r<n;r++){let a=states[r];if(type==="SWAP"){let b=a.slice();[b[i],b[j]]=[b[j],b[i]];for(let k=0;k<4;k++)M[loc.get(key(b))][k]+=B[r][k]}else if(a[i]+a[j]===2){let s=a[i]===1?-1:1;for(let d=0;d<=2;d++){let b=a.slice();b[i]=d;b[j]=2-d;for(let k=0;k<4;k++)M[loc.get(key(b))][k]+=s*(d===1?-1:1)*B[r][k]}}}ops.push(M)}
 const off=states.map((a,i)=>({i,d:a.slice(0,3).reduce((s,x)=>s+x,0)})).filter(x=>x.d!==1).map(x=>x.i);
 const rows=off.flatMap(i=>Array.from({length:4},(_,k)=>ops.map(M=>M[i][k])));
 function rank(A,p){A=A.map(r=>r.map(x=>(x%p+p)%p));let n=0;for(let j=0;j<A[0].length;j++){let i=n;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[n],A[i]]=[A[i],A[n]];let q=1;while(q*A[n][j]%p!==1)q++;A[n]=A[n].map(x=>x*q%p);for(let i=n+1;i<A.length;i++){let a=A[i][j];A[i]=A[i].map((x,k)=>(x-a*A[n][k]%p+p)%p)}n++}return n}
 const ranks=[3,5,7,101].map(p=>({p,rank:rank(rows,p)}));ck(ranks.every(x=>x.rank===16),"rank");
 for(let type=0;type<2;type++)for(let i=0;i<n;i++)for(let k=0;k<4;k++){let value=0;for(let j=0;j<9;j++)value+=ops[9*type+j][i][k];ck(value===(type===0?5:1)*B[i][k],"scalar")}
 return {basisDimension:n,offBlockStates:off.length,interactionParameters:18,rows:rows.length,ranks,kernelDimension:2,uniformSwapScalar:5,uniform3P0Scalar:1};
}
console.log(JSON.stringify(verify(),null,2));
