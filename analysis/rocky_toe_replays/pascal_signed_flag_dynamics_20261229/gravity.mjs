
const assert=(cond,msg)=>{if(!cond)throw Error(msg)};
const ws=[1,1,1,1,(2+3*Math.SQRT2)/14,(2-3*Math.SQRT2)/14];
const s2=ws.reduce((x,y)=>x+y*y,0);
assert(Math.abs(s2-207/49)<1e-13,"squared norm");
function run(M){
 const occ=[];
 function visit(a,rem){if(a.length===6){occ.push([rem,...a]);return}for(let i=0;i<=rem;i+=2)visit([...a,i],rem-i)}
 visit([],M);const ids=new Map(occ.map((a,i)=>[a.join(","),i]));
 const N=occ.length,edges=occ.map((n,idx)=>{
 let diag=0,e=[];for(let i=1;i<=6;i++){
  const w=ws[i-1]/(M-1);diag+=2*w*n[0]*n[i];
  if(n[0]>=2){const d=n.slice();d[0]-=2;d[i]+=2;e.push([ids.get(d.join(",")),-w*Math.sqrt(n[0]*(n[0]-1)*(n[i]+1)*(n[i]+2))])}
  if(n[i]>=2){const d=n.slice();d[i]-=2;d[0]+=2;e.push([ids.get(d.join(",")),-w*Math.sqrt(n[i]*(n[i]-1)*(n[0]+1)*(n[0]+2))])}
 }return {diag,e}
 });
 let r=new Float64Array(N),im=new Float64Array(N);r[0]=1;
 function deriv(r,im){const R=new Float64Array(N),I=new Float64Array(N);for(let i=0;i<N;i++){let a=edges[i].diag*r[i],b=edges[i].diag*im[i];for(const [j,v] of edges[i].e){a+=v*r[j];b+=v*im[j]}R[i]=b;I[i]=-a}return [R,I]}
 function add(a,b,dt){return a.map((v,i)=>v+dt*b[i])}
 const rows=[];let time=0,dt=.0005;
 for(const target of [.005,.02,.1,.2]){
  for(let step=0;step<Math.round((target-time)/dt);step++){
   const [a,b]=deriv(r,im),[c,d]=deriv(add(r,a,dt/2),add(im,b,dt/2)),[e,f]=deriv(add(r,c,dt/2),add(im,d,dt/2)),[g,h]=deriv(add(r,e,dt),add(im,f,dt));
   for(let j=0;j<N;j++){r[j]+=dt*(a[j]+2*c[j]+2*e[j]+g[j])/6;im[j]+=dt*(b[j]+2*d[j]+2*f[j]+h[j])/6}
  }time=target;
  const p=Array(7).fill(0);let norm=0;for(let i=0;i<N;i++){const mass=r[i]**2+im[i]**2;norm+=mass;for(let j=0;j<7;j++)p[j]+=mass*occ[i][j]/M}
  const leading=4*s2*time*time/(M-1);
  assert(Math.abs(norm-1)<1e-8,"norm")
  if(target===.005)assert(Math.abs((1-p[0])/leading-1)<.002,"early pair creation");
  rows.push({time,norm,probabilities:p,localExcitation:1-p[0],purity:p.reduce((a,z)=>a+z*z,0),leading})
 }
 const [a,b]=deriv(Float64Array.from({length:N},(_,i)=>i===0?1:0),new Float64Array(N)),hnorm=a.reduce((s,v,i)=>s+v*v+b[i]*b[i],0);
 assert(Math.abs(hnorm-2*M*s2/(M-1))<1e-11,"creation norm")
 return {M,symmetricEvenSector:N,creationNormSquared:hnorm,rows};
}
const rows=[2,4,8,12,16].map(run);
// Canonical six-coordinate symmetric tensor basis, same ordering as finite_metric_clock.py.
const pairs=[[0,0],[0,1],[0,2],[1,1],[1,2],[2,2]];
const Bs=pairs.map(([i,j])=>Array.from({length:3},(_,a)=>Array.from({length:3},(_,b)=>(a===i&&b===j||a===j&&b===i)?(i===j?1:1/Math.sqrt(2)):0)));
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),norm=a=>Math.sqrt(dot(a,a)),mul=(A,x)=>A.map(a=>dot(a,x)),matdot=(A,B)=>A.reduce((s,row,i)=>s+dot(row,B[i]),0),trace=A=>A.reduce((s,row,i)=>s+row[i],0),outer=(a,b)=>a.map(v=>b.map(w=>v*w));
const tr=Bs.map(trace), D=tr.map((z,i)=>tr.map((w,j)=>(i===j?1:0)-z*w/2));
const add=(a,b,s=1)=>a.map((v,i)=>v+s*b[i]),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit=a=>a.map(v=>v/norm(a));
const data=[];
for(const k of [[1,0,0],[1,1,0],[1,2,3],[.13,.07,.27],[-.4,.2,.33]]){
 const k2=dot(k,k),Bks=Bs.map(B=>mul(B,k)),kk=Bs.map(B=>dot(k,mul(B,k))),c0=kk.map((x,i)=>x-k2*tr[i]),ci=Array.from({length:3},(_,j)=>Bks.map(v=>v[j]));
 const F=Bs.map((B,i)=>Bs.map((C,j)=>(i===j?k2:0)-2*dot(Bks[i],Bks[j])+kk[i]*tr[j]+kk[j]*tr[i]-k2*tr[i]*tr[j]));
 const first=Math.max(...ci.map(c=>Math.abs(dot(c,c0))));
 const closureScalar=norm(add(mul(D,c0),kk,-1));const closureVector=Math.max(...ci.map(c=>norm(mul(F,c))));
 const axis=unit(k),u=unit(cross(axis,Math.abs(axis[0])<.9?[1,0,0]:[0,1,0])),v=unit(cross(axis,u));
 const Eplus=outer(u,u).map((r,i)=>r.map((z,j)=>(z-v[i]*v[j])/Math.sqrt(2)));
 const Ecross=outer(u,v).map((r,i)=>r.map((z,j)=>(z+v[i]*u[j])/Math.sqrt(2)));
 const pol=[Eplus,Ecross].map(E=>Bs.map(B=>matdot(B,E)));
 const poles=pol.map(e=>({kineticResidual:norm(add(mul(D,e),e,-1)),potentialResidual:norm(add(mul(F,e),e,-k2)),frequencySquared:dot(e,mul(F,e))}));
 assert(Math.max(first,closureScalar,closureVector,...poles.flatMap(z=>[z.kineticResidual,z.potentialResidual]))<1e-12,"TT and closure");
 data.push({k,k2,firstClassBracketResidual:first,closureScalar,closureVector,poles});
}

const eta=.12, z0=1/Math.sqrt(7);
const V=Array.from({length:7},(_,a)=>Array.from({length:6},(_,i)=>a<=i?1/Math.sqrt((i+1)*(i+2)):a===i+1?-(i+1)/Math.sqrt((i+1)*(i+2)):0));
const G=tr.map((v,i)=>[v-eta,...Array.from({length:6},(_,j)=>v+(i===j?eta:0))]);
const transpose=A=>A[0].map((_,i)=>A.map(r=>r[i])), mm=(A,B)=>A.map(a=>transpose(B).map(b=>dot(a,b)));
const J=mm(G,V).map(r=>r.map(x=>2*z0*x));
function inverse(A){const n=A.length,u=A.map((r,i)=>[...r,...Array.from({length:n},(_,j)=>i===j?1:0)]);for(let k=0;k<n;k++){let p=k;for(let i=k+1;i<n;i++)if(Math.abs(u[i][k])>Math.abs(u[p][k]))p=i;[u[k],u[p]]=[u[p],u[k]];const z=u[k][k];for(let j=0;j<2*n;j++)u[k][j]/=z;for(let i=0;i<n;i++)if(i!==k){const f=u[i][k];for(let j=0;j<2*n;j++)u[i][j]-=f*u[k][j]}}return u.map(r=>r.slice(n))}
const invJ=inverse(J),W=mm(mm(invJ,D),transpose(invJ));const wn=4*eta**2/7;
assert(Math.abs(matdot(W,W)*wn**2-s2)<1e-12,"actual chart W");
const gram=mm(J,transpose(J));
let gramResidual=0;for(let i=0;i<6;i++)for(let j=0;j<6;j++)gramResidual=Math.max(gramResidual,Math.abs(gram[i][j]-wn*((i===j?1:0)+1)));
assert(gramResidual<1e-14,"actual chart gram");
const hessian=[];
for(const P of [[1,0,0,-1,0,0],[1,0,0,1,0,1],[.4,-.7,.2,.1,.8,-.5]])for(const eps of [.01,.001,.0001]){
 const b=mul(transpose(J),P).map(x=>eps*x/2),den=1+dot(b,b);
 const y=b.map(x=>2*x/den),K=dot(y,mul(W,y)),target=eps*eps*dot(P,mul(D,P));
 assert(Math.abs(K-target)<1e-6,"momentum Hessian");
 hessian.push({P,eps,K,target,relativeError:Math.abs(K-target)/Math.abs(target)});
}
const alias=[];
for(let mask=0;mask<64;mask++){
 const v=Array.from({length:7},(_,i)=>i===0?z0:((mask>>(i-1))&1)?-z0:z0),mean=z0*v.reduce((a,b)=>a+b,0);
 const q=Math.min(v.filter(v=>v<0).length,v.filter(v=>v>0).length),r=1-mean**2;
 assert(Math.abs(r-4*q*(7-q)/49)<1e-14,"alias formula");
 alias.push({k:q,energy:r*r});
}
const aliasCounts=Array.from({length:4},(_,k)=>({k,count:alias.filter(a=>a.k===k).length,energy:alias.find(a=>a.k===k).energy}));
assert(aliasCounts.map(a=>a.count).join()==="1,7,21,35","alias counts");
console.log(JSON.stringify({normalizedKineticEigenvalues:ws,squaredNorm:s2,rows,linearizedConstraints:data,chart:{gramResidual,kineticHessian:hessian,aliasCounts}},null,2));

