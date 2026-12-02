// Node.js standalone canonical constrained spin-2 replay.
// We strip the Fourier factor i from divergence and gradient; hence CT=-q (D') below.
const dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0);
const tr=H=>H[0][0]+H[1][1]+H[2][2];
const mat=f=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>f(i,j)));
const mul=(H,q)=>H.map(row=>dot(row,q));
const scale=(H,s)=>mat((i,j)=>H[i][j]*s);
const add=(A,B)=>mat((i,j)=>A[i][j]+B[i][j]);
const E=(i,j)=>mat((a,b)=>+(a===i&&b===j || a===j&&b===i));
const I=mat((i,j)=>+(i===j));
const sym=(q,v)=>mat((i,j)=>(q[i]*v[j]+v[i]*q[j])/2);
const TT=(H,q)=>{const r=dot(q,q);const P=mat((i,j)=>I[i][j]-q[i]*q[j]/r);
 const PHP=mat((i,j)=>dot(P[i],mul(H,P[j])));
 return add(PHP,scale(P,-tr(PHP)/2));};
function fail(ok,msg){if(!ok)throw Error(msg)}
let cnt=0,maxTTerr=0;
for(let a=-3;a<=3;a++) for(let b=-3;b<=3;b++)for(let c=-3;c<=3;c++){
 const q=[a,b,c], R=dot(q,q); if(!R)continue;
 const C=H=>R*tr(H)-dot(q,mul(H,q));
 const Cstar=add(scale(I,R),scale(sym(q,q),-1));
 const T=H=>add(H,scale(I,-tr(H)/2));
 const G=H=> {
   const Hq=mul(H,q);
   return mat((i,j)=>(R*H[i][j]+q[i]*q[j]*tr(H)-q[i]*Hq[j]-Hq[i]*q[j]-I[i][j]*C(H))/2);
 };
 fail(mul(Cstar,q).every(x=>x===0),"DC*");
 fail(add(T(Cstar),sym(q,q)).flat().every(x=>x===0),"TC*");
 fail(C(I)===2*R && add(scale(G(I),2),Cstar).flat().every(x=>x===0),"static");
 for(let i=0;i<3;i++)for(let j=i;j<3;j++){
   const H=E(i,j);
   fail(mul(G(H),q).every(x=>x===0),"DG");
   fail(C(T(H))===-dot(q,mul(H,q)),"CT");
   const W=TT(H,q);
   maxTTerr=Math.max(maxTTerr,...add(scale(G(W),2),scale(W,-R)).flat().map(Math.abs));
   cnt++;
 }
}
console.log({exactIntegerBasisChecks:cnt,maxTTerr});
const delta=.25;
function spectrum(k){const r=4*k.reduce((x,t)=>x+Math.sin(t/2)**2,0);return {r,omega:2/delta*Math.asin(delta*Math.sqrt(r)/2),staticLapsePerDensity:1/(2*r)}}
for(const k of [[.01,0,0],[.1,.2,.3],[Math.PI,Math.PI,Math.PI]])console.log(k,spectrum(k));
