"use strict";
function run(D){
const R=D.root_coordinates,C=D.cartan,a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),ip=(x,y)=>dot(x,C.map(r=>dot(r,y))),key=x=>x.join(","),A=(x,s)=>{if(!x)throw Error(s)},ix=new Map(R.map((x,i)=>[key(x),i])),add=(x,y)=>x.map((v,i)=>v+y[i]),neg=x=>x.map(v=>-v),ep=(u,v)=>{let k=0;for(let i=0;i<8;i++){k+=u[i]*v[i];for(let j=0;j<i;j++)k+=u[i]*v[j]*C[i][j]}return k%2?-1:1},u=R[0],v=R.find(r=>ip(u,r)===-1),W=R.filter(r=>ip(u,r)===1&&ip(v,r)===0),Z=R.filter(r=>ip(u,r)===0&&ip(v,r)===0),Wix=new Map(W.map((r,i)=>[key(r),i]));
A(W.length===27&&Z.length===72,"weights");let B=W.map(r=>{let s=add(r,neg(u));A(ix.has(key(s)),"lower u");return {r:s,sign:ep(neg(u),r)}}),F=B.map(x=>{let s=add(x.r,neg(v));A(ix.has(key(s)),"lower v");return {r:s,sign:x.sign*ep(neg(v),x.r)}});
let T=a(27,i=>a(27,j=>a(27,k=>{let s=add(W[i],B[j].r);return key(add(s,F[k].r))===key(a(8,()=>0))?ep(W[i],B[j].r)*B[j].sign*F[k].sign:0}))),terms=[],ordered=0;
for(let i=0;i<27;i++)for(let j=0;j<27;j++)for(let k=0;k<27;k++){let z=T[i][j][k];A(z===T[j][i][k]&&z===T[i][k][j],"symmetry");if(z){ordered++;A(i!==j&&i!==k&&j!==k,"distinct");if(i<j&&j<k)terms.push([i,j,k,z])}}
A(terms.length===45,"cubic");
let checks=0;for(let z of Z){let action=W.map(r=>{let j=Wix.get(key(add(z,r)));return j===undefined?[-1,0]:[j,ep(z,r)]});for(let i=0;i<27;i++)for(let j=i;j<27;j++)for(let k=j;k<27;k++){let [p,c]=action[i],[q,d]=action[j],[r,e]=action[k];A((c?c*T[p][j][k]:0)+(d?d*T[i][q][k]:0)+(e?e*T[i][j][r]:0)===0,"invariance");checks++}}
return {status:"PASS",terms,ordered_nonzero:ordered,root_invariance_checks:checks,weights:W.map(r=>ix.get(key(r))),signs:{positive:terms.filter(t=>t[3]>0).length,negative:terms.filter(t=>t[3]<0).length}}
}
console.log(JSON.stringify(run(require("../data/toe_20261129_native_signed_E8_brackets.json")),null,2));
