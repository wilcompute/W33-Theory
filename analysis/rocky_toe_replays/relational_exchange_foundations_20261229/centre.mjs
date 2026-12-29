// Exact symmetric paired-colour model. node centre.mjs
const assert=(x,m)=>{if(!x)throw Error(m)};
function partitions(m,max=m){if(!m)return [[]];let a=[];for(let i=Math.min(m,max);i>=1;i--)for(const p of partitions(m-i,i))a.push([i,...p]);return a}
const key=l=>l.join(",");
const cpl=l=>l.reduce((a,x,i)=>a+x*(x-1)/2-i*x,0);
const fact=n=>n<2?1:n*fact(n-1);
const box=l=>l.flatMap((x,i)=>Array.from({length:x},(_,j)=>[i,j]));
function dimensions(l,N){
 let f=fact(l.reduce((x,y)=>x+y,0)),d=1;
 for(const [i,j] of box(l)){let h=l[i]-j+l.slice(i+1).filter(x=>x>j).length;f/=h;d*=(N+j-i)/h}
 return {f:Math.round(f),d:Math.round(d)}
}
function edge(l,u){return l.length<=u.length&&u.length<=l.length+1&&l.every((x,i)=>x<=u[i])}
function model(N){const n=N+1,ls=Array.from({length:n+1},(_,m)=>partitions(m).filter(l=>l.length<=N).map(l=>({l,m,c:cpl(l),...dimensions(l,N)}))).flat();const edges=[];
 for(let i=0;i<ls.length;i++)for(let j=i+1;j<ls.length;j++){
  const a=ls[i],b=ls[j];if(b.m===a.m+1&&edge(a.l,b.l))edges.push([i,j,Math.sqrt((n-a.m)*(a.m+1)*b.d*a.f/(N*a.d*b.f))]);
 }
 for(let m=0;m<=n;m++)assert(ls.filter(a=>a.m===m).reduce((s,a)=>s+a.d*a.f,0)===N**m,"dimension");
 return {N,n,ls,edges,end:ls.findIndex(a=>a.m===N&&a.l.length===N)};
}
function jacobi(input){
 const A=input.map(r=>r.slice()),k=A.length,V=Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>+(i===j)));
 let iterations=0;
 for(;iterations<30000;iterations++){
  let p=0,q=1;for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if(Math.abs(A[i][j])>Math.abs(A[p][q]))[p,q]=[i,j];
  if(Math.abs(A[p][q])<2e-15)break;
  let theta=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(theta),s=Math.sin(theta);
  const a=A[p][p],b=A[q][q],d=A[p][q];for(let i=0;i<k;i++)if(i!==p&&i!==q){let x=A[i][p],y=A[i][q];A[i][p]=A[p][i]=c*x-s*y;A[i][q]=A[q][i]=s*x+c*y;}
  A[p][p]=c*c*a+s*s*b-2*c*s*d;A[q][q]=s*s*a+c*c*b+2*c*s*d;A[p][q]=A[q][p]=0;
  for(let i=0;i<k;i++){let x=V[i][p],y=V[i][q];V[i][p]=c*x-s*y;V[i][q]=s*x+c*y;}
 }
 assert(iterations<30000,"jacobi");
 return A.map((r,i)=>({e:r[i],v:V.map(row=>row[i])})).sort((a,b)=>a.e-b.e);
}
function solve(M,mu,g){
 let H=M.ls.map((a,i)=>M.ls.map((b,j)=>i===j?2*(a.c-mu*a.m):0));for(const [i,j,a] of M.edges)H[i][j]=H[j][i]=-g*a;
 let eig=jacobi(H),[a,b,c]=eig,v=a.v;
 let p0=v[0]**2,pN=v[M.end]**2;
 let residual=Math.max(...[a,b].map(({e,v})=>Math.max(...H.map((r,i)=>Math.abs(r.reduce((x,y,j)=>x+y*v[j],0)-e*v[i])))));
 assert(residual<2e-10,"eigen residual");
 return {p0,pN,gap:b.e-a.e,nextGap:c.e-b.e,residual,e0:a.e,e1:b.e,weights:eig.map(({v,e})=>[v[0]*v[M.end],e])};
}
function bisect(M,g){
 const base=-(M.N-1)/2,a=base-.1,b=base+.1;
 let lo=a,hi=b;assert(solve(M,lo,g).p0>solve(M,lo,g).pN,"lo");assert(solve(M,hi,g).p0<solve(M,hi,g).pN,"hi");
 for(let i=0;i<55;i++){let mid=(lo+hi)/2,e=solve(M,mid,g);if(e.p0>e.pN)lo=mid;else hi=mid}
 let mu=(lo+hi)/2,e=solve(M,mu,g),E=solve(M,base,g),lead=2*Math.sqrt(M.n)*fact(M.N)*M.N**(-M.N/2)/(fact(M.N-1)**2)*g**M.N;
 const t=Math.PI/e.gap, z=e.weights.reduce((v,[w,x])=>[v[0]+w*Math.cos((x-e.e0)*t),v[1]+w*Math.sin((x-e.e0)*t)],[0,0]);
 return {N:M.N,g,dimension:M.ls.length,branches:M.edges.length,mu,shiftRatio:(mu-base)/g**2,shiftTheory:(M.N+1)/(2*M.N*M.N),gap:e.gap,leadingGap:lead,gapRatio:e.gap/lead,groundEndWeight:e.p0+e.pN,weightDifference:e.p0-e.pN,transferAtPiOverGap:z[0]**2+z[1]**2,offResVacuumWeight:E.p0,offResDetWeight:E.pN,nextGap:e.nextGap,residual:e.residual};
}
// Direct microscopic projection check (not just representation dimensions).
const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0)));
const tr=A=>A.reduce((s,r,i)=>s+r[i],0);
const digits=(a,N,m)=>Array.from({length:m},(_,i)=>Math.floor(a/N**i)%N);
const ind=(a,N)=>a.reduce((s,x,i)=>s+x*N**i,0);
function projectors(N,m){
 const d=N**m,C=Array.from({length:d},()=>Array(d).fill(0));
 for(let a=0;a<d;a++)for(let i=0;i<m;i++)for(let j=i+1;j<m;j++){let q=digits(a,N,m);[q[i],q[j]]=[q[j],q[i]];C[a][ind(q,N)]++}
 let ls=partitions(m).filter(l=>l.length<=N);assert(new Set(ls.map(cpl)).size===ls.length,"distinct content in check");
 return ls.map(l=>{
 let P=I(d);for(const u of ls.filter(u=>key(u)!==key(l))){const A=C.map((r,i)=>r.map((x,j)=>(x-(i===j?cpl(u):0))/(cpl(l)-cpl(u))));P=mul(P,A)}
 const dims=dimensions(l,N);assert(Math.abs(tr(P)-dims.d*dims.f)<1e-8,"hook rank");
 const P2=mul(P,P);assert(Math.max(...P.flatMap((r,i)=>r.map((x,j)=>Math.abs(x-P2[i][j]))))<1e-8,"idempotency");
 return {P,l,...dims}
 });
}
let branchChecks=0,maxBranchResidual=0;
for(const N of [2,3])for(let m=0;m<N+1;m++){
 const left=projectors(N,m),right=projectors(N,m+1),d=N**(m+1),d0=N**m;
 for(const a of left)for(const b of right){let overlap=0;
 for(let i=0;i<d;i++)for(let j=0;j<d;j++)if(Math.floor(i/d0)===Math.floor(j/d0))overlap+=a.P[i%d0][j%d0]*b.P[j][i];
 const want=edge(a.l,b.l)?b.d*a.f:0;maxBranchResidual=Math.max(maxBranchResidual,Math.abs(overlap-want));assert(Math.abs(overlap-want)<1e-8,"branch trace");branchChecks++;
 }
}
let results=[];for(const N of [2,3,4,5,6])for(const g of [.12,.18,.25])results.push(bisect(model(N),g));
const out={branchChecks,maxBranchResidual,results,model6:model(6)};

// Exact overlap of full-site quantum states obtained by filling a determinant hole:
function perm(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(p=>[x,...p]))}
function parity(p){let s=1;for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++)if(p[i]>p[j])s=-s;return s}
let vacancyOverlaps=[];
for(let N=2;N<=6;N++){
 let n=N+1,ps=perm(Array.from({length:N},(_,i)=>i)),checks=0,maxerr=0;
 for(let c=0;c<n;c++)for(let j=c+1;j<n;j++)for(let a=0;a<N;a++)for(let b=0;b<N;b++){
  let ov=0;for(const p of ps){let w=p.slice();w.splice(c,0,a);if(w[j]!==b)continue;w.splice(j,1);if(new Set(w).size!==N)continue;ov+=parity(p)*parity(w)}
  let expect=(a===b?(-1)**(j-c-1)*fact(N-1):0);
  assert(ov===expect,"hole vector overlap");maxerr=Math.max(maxerr,Math.abs(ov-expect));checks++;
 }
 vacancyOverlaps.push({N,checks,maxerr,pairOverlap:1/N**2,coefficient:2/(N*(N*N-1)),diagonalShift:1/(N*(N-1))+1/(N+1),uniformShift:(N+1)/(N*(N-1))});
}
// Positive two-site projector model: gap and adiabatic sweep.
function positive(M,mu,g){
 let H=M.ls.map((a,i)=>M.ls.map((b,j)=>i===j?2*(a.c+a.m*(a.m-1)/2-mu*a.m):0));for(const [i,j,a] of M.edges)H[i][j]=H[j][i]=-g*a;
 let e=jacobi(H),v=e[0].v;
 return {gap:e[1].e-e[0].e,p0:v[0]**2,pN:v[M.end]**2,columnWeight:v.reduce((s,x,i)=>s+(M.ls[i].l.length===M.ls[i].m?x*x:0),0)};
}
function sturm(N,y,x){
 let q=-x;if(Math.abs(q)<1e-30)q=-1e-30;let kneg=+(q<0);
 for(let k=1;k<=N;k++){q=2*y*k-x-k*(k+1)/q;if(Math.abs(q)<1e-30)q=-1e-30;kneg+=+(q<0);}
 return kneg;
}
function eigenTri(N,y,j){
 let B=2*Math.abs(y)*N+2*(N+1)+2,lo=-B,hi=B;
 for(let i=0;i<70;i++){let m=(lo+hi)/2;if(sturm(N,y,m)>j)hi=m;else lo=m}return (lo+hi)/2;
}
function gapTri(N,y){return eigenTri(N,y,1)-eigenTri(N,y,0)}
let sturmChecks=0;for(let N of [3,6,12])for(let y of [-1,0,.5,.9,1,1.1,1.5]){
 const H=Array.from({length:N+1},(_,k)=>Array.from({length:N+1},(_,j)=>k===j?2*y*k:Math.abs(k-j)===1?-Math.sqrt(Math.max(k,j)*(Math.max(k,j)+1)):0));
 const d=jacobi(H);assert(Math.abs(d[1].e-d[0].e-gapTri(N,y))<1e-8,"sturm/direct");sturmChecks++;
}
// Integer Laguerre determinant coefficients.
const bfact=n=>n<2?1n:BigInt(n)*bfact(n-1),binom=(n,k)=>bfact(n)/(bfact(k)*bfact(n-k));
let p=[1n],prev=[];let laguerreChecks=0;
for(let k=0;k<64;k++){
 let q=Array(k+2).fill(0n);for(let j=0;j<p.length;j++){q[j+1]+=p[j];q[j]-=BigInt(2*k+2)*p[j]}for(let j=0;j<prev.length;j++)q[j]-=BigInt(k*(k+1))*prev[j];
 for(let j=0;j<q.length;j++){let m=k+1,expected=((-1n)**BigInt(m+j))*bfact(m)/bfact(j)*binom(m+1,j+1);assert(q[j]===expected,"Laguerre recurrence");laguerreChecks++}
 prev=p;p=q;
}
let ladder=[];
for(const N of [3,6,12,28,56,112,224,448]){
 let best=[1e9,0],candidates=Array.from({length:401},(_,i)=>-3+i*.015);
 // resolve the O(N^-2) critical region too, for fixed N this is just a finite scan.
 for(let i=-100;i<=100;i++)candidates.push(1+i/(10*N*N));
 for(const y of candidates){let d=gapTri(N,y);if(d<best[0])best=[d,y]}
 ladder.push({N,criticalGapInG:gapTri(N,1)/Math.sqrt(N),criticalScaled:N*gapTri(N,1),scanMinGapInG:best[0]/Math.sqrt(N),scanMinScaled:N*best[0],y:best[1],samples:candidates.length});
}
let positives=[];for(const g of [.03,.1,.2])for(const y of [-3,-1,0,.5,.9,1,1.1,1.5,2,3]){const N=6,M=model(N),mu=y*g/Math.sqrt(N);let d=positive(M,mu,g);positives.push({g,y,gap:d.gap,projectedGap:g*gapTri(N,y)/Math.sqrt(N),ratio:d.gap/(g*gapTri(N,y)/Math.sqrt(N)),...d})}
// Real-time RK4 direct symmetry-sector evolution. Hamiltonian variation is supplied.
function evolve(N,g,mu,T,dt,localSchedule=false){
 const M=model(N),L=M.ls.length,steps=Math.round(T/dt),h=T/steps;let x=new Float64Array(L),y=new Float64Array(L);x[0]=1;let maxNorm=0;
 const smooth=s=>Math.max(0,Math.min(1,s))**2*(3-2*Math.max(0,Math.min(1,s)));
 const yMax=mu*Math.sqrt(N)/g,knots=Array.from({length:401},(_,i)=>-yMax+2*yMax*i/400),cum=[0];
 for(let i=1;i<knots.length;i++){let s=gapTri(N,(knots[i]+knots[i-1])/2);cum.push(cum[i-1]+1/(s*s))}
 function loc(f){let target=f*cum[cum.length-1],lo=0,hi=cum.length-1;while(hi-lo>1){let j=Math.floor((lo+hi)/2);if(cum[j]>target)hi=j;else lo=j}let z=(target-cum[lo])/(cum[hi]-cum[lo]);return (knots[lo]+z*(knots[hi]-knots[lo]))*g/Math.sqrt(N)}
 function coeff(t){let f=t/T;
 if(f<.2)return [-mu,g*smooth(f/.2)];if(f>.8)return [mu,g*(1-smooth((f-.8)/.2))];return [localSchedule?loc((f-.2)/.6):mu*(2*smooth((f-.2)/.6)-1),g]}
 function deriv(x,y,t){
  let [m,g]=coeff(t),u=new Float64Array(L),v=new Float64Array(L);
  for(let i=0;i<L;i++){let a=M.ls[i],D=2*(a.c+a.m*(a.m-1)/2-m*a.m);u[i]=D*y[i];v[i]=-D*x[i];}
  for(const [i,j,a] of M.edges){let w=-g*a;u[i]+=w*y[j];u[j]+=w*y[i];v[i]-=w*x[j];v[j]-=w*x[i];}
  return [u,v]
 }
 const plus=(x,a,h)=>Float64Array.from(x,(v,i)=>v+h*a[i]);
 for(let i=0;i<steps;i++){
  let t=i*h,k1=deriv(x,y,t),k2=deriv(plus(x,k1[0],h/2),plus(y,k1[1],h/2),t+h/2),k3=deriv(plus(x,k2[0],h/2),plus(y,k2[1],h/2),t+h/2),k4=deriv(plus(x,k3[0],h),plus(y,k3[1],h),t+h);
  for(let j=0;j<L;j++){x[j]+=h/6*(k1[0][j]+2*k2[0][j]+2*k3[0][j]+k4[0][j]);y[j]+=h/6*(k1[1][j]+2*k2[1][j]+2*k3[1][j]+k4[1][j]);}
  if(i%100===0||i===steps-1)maxNorm=Math.max(maxNorm,Math.abs(1-x.reduce((s,v,j)=>s+v*v+y[j]*y[j],0)));
 }
 return {N,g,mu,T,dt:h,steps,localSchedule,fidelity:x[M.end]**2+y[M.end]**2,maxNorm};
}
let dynamics=[evolve(6,.1,.15,200,.02),evolve(6,.1,.15,600,.02),evolve(6,.1,.15,1200,.02),evolve(6,.1,.15,1200,.01),evolve(6,.1,.15,600,.02,true),evolve(6,.1,.15,1200,.02,true),evolve(6,.1,.15,1200,.01,true)];
const newResults={vacancyOverlaps,sturmChecks,laguerreChecks,ladder,positives,dynamics};

console.log(JSON.stringify({...out,...newResults},null,2));
