// Exact polynomial closure rank and dynamical source comparator. Node, no dependencies.
const p=101, mod=x=>((x%p)+p)%p, assert=(x,m)=>{if(!x)throw Error(m)};
const I=[[1,0,0],[0,1,0],[0,0,1]], zero=()=>I.map(r=>r.map(()=>0)), tr=A=>mod(A[0][0]+A[1][1]+A[2][2]);
const add=(A,B)=>A.map((r,i)=>r.map((v,j)=>mod(v+B[i][j])));
const scale=(A,s)=>A.map(r=>r.map(v=>mod(s*v)));
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>mod(r.reduce((s,v,k)=>s+v*B[k][j],0))));
const pw=(A,k)=>{let P=I;while(k--)P=mul(P,A);return P}
const inv=x=>{for(let i=1;i<p;i++)if(mod(x*i)===1)return i;throw Error('inverse')};
const monoms=[[1,0,0],[2,0,0],[0,1,0],[3,0,0],[1,1,0],[0,0,1],[4,0,0],[2,1,0],[0,2,0],[1,0,1]];
const names=['tr','tr^2','tr(P^2)','tr^3','tr*tr(P^2)','tr(P^3)','tr^4','tr^2*tr(P^2)','tr(P^2)^2','tr*tr(P^3)'];
// Directional derivative of gradient with respect to trace pairing.
function hess(P,D,e){
 let u=[1,2,3].map(k=>tr(pw(P,k)));
 let du=[1,2,3].map(k=>mod(k*tr(mul(pw(P,k-1),D))));
 let out=zero();
 function coeff(e){return e.reduce((s,n,i)=>{for(let j=0;j<n;j++)s=mod(s*u[i]);return s},1)}
 for(let k=0;k<3;k++)if(e[k]){
  let f=e.slice();f[k]--;let c=mod(e[k]*coeff(f)),dc=0;
  for(let l=0;l<3;l++)if(f[l]){let g=f.slice();g[l]--;dc=mod(dc+e[k]*f[l]*coeff(g)*du[l]);}
  let dPower=zero();for(let j=0;j<k;j++)dPower=add(dPower,mul(mul(pw(P,j),D),pw(P,k-1-j)));
  out=add(out,scale(pw(P,k),(k+1)*dc));out=add(out,scale(dPower,(k+1)*c));
 }
 return out;
}
let seed=9337;function rand(){seed=(1664525*seed+1013904223)>>>0;return seed%p}
function sym(){let A=zero();for(let i=0;i<3;i++)for(let j=i;j<3;j++)A[i][j]=A[j][i]=rand();return A}
let rows=[],target=[],witness=null;
for(let s=0;s<200;s++){
 let P=sym(),D=[sym(),sym(),sym()];
 let divs=monoms.map(e=>{
  let v=[0,0,0];for(let i=0;i<3;i++){let L=hess(P,D[i],e),T=add(L,scale(I,-tr(L)));for(let j=0;j<3;j++)v[j]=mod(v[j]+T[i][j]);}return v
 });
 for(let j=0;j<3;j++){
  let r=divs.map(v=>v[j]),t=mod(2*D.reduce((s,d,i)=>s+d[i][j],0));
  rows.push(r);target.push(t);
  assert(mod(r[2]-inv(2)*r[1])===t,'DeWitt');
  if(!witness&&r[8]!==0)witness={P,D,j,quarticAnomaly:r[8]};
 }
}
function rank(A){A=A.map(r=>r.slice());let i=0;for(let j=0;j<A[0].length;j++){let k=i;while(k<A.length&&!A[k][j])k++;if(k===A.length)continue;[A[i],A[k]]=[A[k],A[i]];A[i]=A[i].map(v=>mod(v*inv(A[i][j])));for(let l=i+1;l<A.length;l++){let c=A[l][j];if(c)A[l]=A[l].map((v,h)=>mod(v-c*A[i][h]))}i++}return i}
let rk=rank(rows);assert(rk===9&&rank(rows.map((r,i)=>[...r,target[i]]))===9,'rank');
let dbi=[];
for(let z of [0,.1,1,3,10])for(let Y of [0,.2,2]){
 let fz=z*Math.sqrt((1+2*Y)/(1+z*z)),fY=Math.sqrt((1+z*z)/(1+2*Y));
 assert(Math.abs(fz*fY-z)<1e-12,'matter HKT');
 if(Y===0)dbi.push({z,cs2:1/(1+z*z)});
}
let stresses=[];
// Reciprocal TT scalar stiffness: q_TT=t*cos(x-y)*(ee^T-zz^T), e=(1,1,0)/sqrt2.
// Normalize t=4*pi*G*A^2 to one; quadratic matter stiffness mixing is -1/4.
let ttCoupling={hTTAmplitudeUnits:'4*pi*G*A^2',stiffnessOffdiag:-.25,symmetricShift:-.25,antisymmetricShift:.25};
let sum=0,M=32;for(let a=0;a<M;a++)for(let b=0;b<M;b++){let x=2*Math.PI*a/M,y=2*Math.PI*b/M;sum+=-.5*Math.cos(x-y)*Math.cos(y-x)/(M*M)}
assert(Math.abs(sum+.25)<1e-12,'reciprocal coupling integral');ttCoupling.quadrature=sum;
for(let sign of [-1,1]){
 // Phi=e^(-i sign*t)(e^ix +e^iy). Fourier cosine beat coefficient T_mu nu.
 let T=[[1,-sign,-sign,0],[-sign,1,1,0],[-sign,1,1,0],[0,0,0,1]];
 let k=[0,1,-1,0];assert(T.every(r=>r.reduce((s,x,i)=>s+x*k[i],0)===0),'stress conservation');
 let trace=-T[0][0]+T[1][1]+T[2][2]+T[3][3];
 let eta=[-1,1,1,1];let h2=T.map((r,i)=>r.map((v,j)=>2*v-(i===j?eta[i]*trace:0))); // h/(8piG)= T - eta trace/2, represented doubled
 // TT projection on transverse basis ((x+y)/sqrt2,z): stress eigenvalues 2,1 -> TT ±1/2.
 assert((T[1][1]+T[1][2]+T[2][1]+T[2][2])/2-T[3][3]===1,'nonzero TT');
 let residual=0;
 for(let x of [.1,1,2])for(let y of [.3,2,4])for(let t of [.2,1.4,2.6]){
  let a=x-sign*t,b=y-sign*t,phi=[Math.cos(a)+Math.cos(b),Math.sin(a)+Math.sin(b)];
  let dt=[sign*phi[1],-sign*phi[0]],dx=[-Math.sin(a),Math.cos(a)],dy=[-Math.sin(b),Math.cos(b)];
  let dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),rho=(dot(dt,dt)+dot(dx,dx)+dot(dy,dy))/2,L=(dot(dt,dt)-dot(dx,dx)-dot(dy,dy))/2;
  let Tc=[[rho,dot(dt,dx),dot(dt,dy),0],[dot(dt,dx),dot(dx,dx)+L,dot(dx,dy),0],[dot(dt,dy),dot(dx,dy),dot(dy,dy)+L,0],[0,0,0,L]];
  let mean=[[2,-sign,-sign,0],[-sign,1,0,0],[-sign,0,1,0],[0,0,0,0]];
  for(let i=0;i<4;i++)for(let j=0;j<4;j++)residual=Math.max(residual,Math.abs(Tc[i][j]-mean[i][j]-T[i][j]*Math.cos(x-y)));
 }
 assert(residual<1e-12,'actual scalar wave');
 stresses.push({sign,cosineStress:T,hOver4piG:h2,TTStressEigenvalues:[.5,-.5],residual});
}
console.log(JSON.stringify({modulus:p,monomials:names,jetEquations:rows.length,rank:rk,kernel:['tr'],quarticWitness:witness,dbi,stresses,ttCoupling},null,2));

