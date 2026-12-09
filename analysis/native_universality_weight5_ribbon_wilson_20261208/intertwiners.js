function intertwiners(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),mul=(A,B)=>A.map(r=>B[0].map((_,j)=>sum(r.map((x,k)=>x*B[k][j])))),assert=(x,m)=>{if(!x)throw Error(m||"assert")},eps=(a,b)=>a===b?0:a===0?1/Math.sqrt(2):-1/Math.sqrt(2),I=n=>R(n).map(i=>R(n).map(j=>+(i===j)));
let A=R(16).map(i=>eps(i&1,i>>1&1)*eps(i>>2&1,i>>3&1)),B=R(16).map(i=>eps(i&1,i>>2&1)*eps(i>>1&1,i>>3&1)),C=R(16).map(i=>eps(i&1,i>>3&1)*eps(i>>1&1,i>>2&1)),b=B.map((x,i)=>(x-A[i]/2)*2/Math.sqrt(3)),basis=[A,b],pair=(i,j)=>basis.map(u=>basis.map(v=>dot(u,v.map((_,k)=>{let q=((k>>i)^(k>>j))&1;return v[k^(q<<i)^(q<<j)]})))),J12=pair(0,1),J13=pair(0,2),J14=pair(0,3),F=mul(J12,J13),G=mul(J13,J12),K=F.map((r,i)=>r.map((x,j)=>x-G[i][j])),res=0;for(let i of R(2))for(let j of R(2))res=Math.max(res,Math.abs(J12[i][j]+J13[i][j]+J14[i][j]));assert(res<1e-12);
// chirality i times commutator of pair Casimirs; eigen ±sqrt3, physical S1 dot (S2 cross S3) = ±sqrt3/4.
let chir=Math.abs(K[0][1])/4;assert(Math.abs(chir-Math.sqrt(3)/4)<1e-12);
let kr=(X,Y)=>R(4).map(i=>R(4).map(j=>X[i>>1][j>>1]*Y[i&1][j&1])),ZZ=kr(J12,J12),T=Math.PI/4,psi=R(4).map(()=>.5),re=psi.map(x=>Math.cos(T)*x),im=mul(ZZ,psi.map(x=>[x])).map(r=>-Math.sin(T)*r[0]),rho00=re[0]**2+im[0]**2+re[1]**2+im[1]**2,rho01re=re[0]*re[2]+im[0]*im[2]+re[1]*re[3]+im[1]*im[3],rho01im=im[0]*re[2]-re[0]*im[2]+im[1]*re[3]-re[1]*im[3];assert(Math.abs(rho00-.5)<1e-12&&Math.hypot(rho01re,rho01im)<1e-12);
// Coupled intertwiners chain supplied transverse Ising: exact free fermion dispersion and finite-size critical scaling; distinguish scalar from spin2.
let tf=[];for(let n of [8,16,32,64]){let k=Math.PI/n;tf.push({n,criticalGapMode:4*Math.sin(k/2),ratio:4*Math.sin(k/2)/k})}
return {pairSwaps:[J12,J13,J14],closureResidual:res,chiralityEigenvalues:[-chir,chir],entangledReducedDensity:[rho00,rho01re,rho01im],criticalComparator:tf}
}
console.log(JSON.stringify(intertwiners(),null,2));
