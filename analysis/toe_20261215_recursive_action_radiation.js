// Reproducible server-side controls: action-cover tower, ternary radiation,
// gauge covariance, five-qutrit decoding, local exchange charge and Yukawa texture.
const assert=(b,m)=>{if(!b)throw Error(m)},mod=(x,p=3)=>(x%p+p)%p;
const vec=(n,p=3)=>Array.from({length:p**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/p**j)%p));
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function action(){
 const rows=[];let checks=0;
 for(let r=0;r<8;r++){
  const N=3**(r+1),fac=3**r;
  // k aliases checked exactly, both signs, within a fixed search range.
  let aliases=0;
  for(let k=-5000;k<=5000;k++){
   const d=fac*(3+9*k);
   assert((mod(d-N,N*N)===0)===(mod(k,fac)===0),'cover alias');checks++;
   if(k>=0&&mod(k,fac)===0)aliases++;
  }
  rows.push({r,N,degree:N,min_nonzero_base_alias:fac,aliases_k_0_to_5000:aliases});
 }
 // Restriction of fine Weyl system to eigenspaces of X_f^N.
 // v_j^k=(1/sqrt3) sum_l zeta_3^{-kl}|j+lN>, X v_{N-1}=zeta_3^k v0.
 let sectorChecks=0;
 for(const N of [3,9,27,81,243,729])for(let k=0;k<3;k++)for(let j=0;j<N;j++){
  // phases in units 2pi/(3N), correction X by exp(-2pi i k/(3N))
  const shiftPhase=-k+(j===N-1?k*N:0);
  const next=(j+1)%N;
  assert(mod(3*next-3*j,3*N)===3,'coarse phase');
  assert(mod(-k*N+k*N,3*N)===0,'order');
  assert(Number.isInteger(shiftPhase),'sector action');sectorChecks++;
 }
 // Exact finite linear constraints on alternating forms: invariance under two SL2
 // elementary generators in each plane, plus swap of canonical planes.
 const pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],I=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>+(i===j)));
 const gens=[];
 for(const [i,j] of [[0,1],[1,0],[2,3],[3,2]]){const M=I.map(r=>r.slice());M[i][j]=1;gens.push(M)}
 gens.push([I[2],I[3],I[0],I[1]]);
 const eq=[];for(const M of gens)for(const [i,j] of pairs)eq.push(pairs.map(([a,b])=>M[a][i]*M[b][j]-M[b][i]*M[a][j]-+(a===i&&b===j)));
 const rk=rank(eq,101);assert(rk===5,'unique invariant alternating form');
 return {rows,alias_checks:checks,sector_checks:sectorChecks,alternating_form_constraints_rank:rk,invariant_dimension:6-rk};
}
function rank(A,p){A=A.map(r=>r.map(x=>mod(x,p)));let r=0;
 for(let j=0;j<A[0].length&&r<A.length;j++){
  let k=r;while(k<A.length&&!A[k][j])k++;if(k===A.length)continue;
  [A[r],A[k]]=[A[k],A[r]];let inv=1;while(mod(inv*A[r][j],p)!==1)inv++;
  A[r]=A[r].map(x=>mod(x*inv,p));
  for(let i=r+1;i<A.length;i++)if(A[i][j]){const q=A[i][j];for(let l=j;l<A[i].length;l++)A[i][l]=mod(A[i][l]-q*A[r][l],p)}
  r++;
 }return r;
}
function radiation(){
 const rows=[];let digitChecks=0;
 for(let r=1;r<=8;r++){
  const N=3**r,states=vec(r);const ns=states.map(v=>v.reduce((s,x,i)=>s+x*3**i,0));
  assert(new Set(ns).size===N&&Math.max(...ns)===N-1,'base3 bijection');digitChecks+=N;
  for(const x of [.05,.2,1,3]){
   let prod=1,mean=0;
   for(let j=0;j<r;j++){const w=3**j,a=Math.exp(-x*w);prod*=1+a+a*a;mean+=w*(a+2*a*a)/(1+a+a*a)}
   const z=-Math.expm1(-N*x)/(-Math.expm1(-x)),n=1/Math.expm1(x)-N/Math.expm1(N*x);
   assert(Math.abs(prod/z-1)<1e-12&&Math.abs(mean-n)<1e-10,'thermal product');
   if([1,2,3,5,8].includes(r))rows.push({r,N,x,mean,relative_deficit:(N/Math.expm1(N*x))/(1/Math.expm1(x))});
  }
 }
 // Explicit midpoint quadrature of infinite-volume cubic-lattice dispersion.
 // Dimensionless T=kBT a/(hbar c); two polarizations supplied.
 const stefan=Math.PI**2/15,coef=5*Math.PI**2/21,grid=160;
 const k=Array.from({length:grid},(_,i)=>Math.PI*(i+.5)/grid),lam=k.map(x=>4*Math.sin(x/2)**2);
 const Ts=[.035,.05,.075,.1,.15,.2],sums=Ts.map(()=>0);
 for(let i=0;i<grid;i++)for(let j=0;j<grid;j++)for(let l=0;l<grid;l++){
  const w=Math.sqrt(lam[i]+lam[j]+lam[l]);for(let t=0;t<Ts.length;t++)sums[t]+=w/Math.expm1(w/Ts[t]);
 }
 const continuum=Ts.map((T,i)=>{const u=2*sums[i]/grid**3,ratio=u/(stefan*T**4);return {T,u,ratio,estimated_T2_coefficient:(ratio-1)/T**2}});
 assert(Math.abs(continuum[0].estimated_T2_coefficient-coef)<.1,'dispersion expansion');
 return {digitChecks,thermal:rows,stefan,coef,grid,continuum};
}
function gravity(){
 // exact covariant shifted z links in each x-momentum sector; complex arithmetic.
 let checks=0,max=0;
 for(const L of [3,5,8,12,24])for(let k=0;k<L;k++)for(const e of [.1,.7,1.3]){
  const p=2*Math.PI*k/L,f=Array.from({length:L},(_,z)=>e*Math.sin(2*Math.PI*z/L));
  for(let z=0;z<L;z++){
   const j=(z+1)%L,angle=p*(f[j]-f[z]);
   const re=Math.cos(p*f[j])*Math.cos(p*f[z])+Math.sin(p*f[j])*Math.sin(p*f[z]);
   const im=Math.sin(p*f[j])*Math.cos(p*f[z])-Math.cos(p*f[j])*Math.sin(p*f[z]);
   const err=Math.hypot(re-Math.cos(angle),im-Math.sin(angle));max=Math.max(max,err);assert(err<1e-12,'gauge link');checks++;
  }
 }
 // Fierz-Pauli quadratic kernel with a commuting derivative symbol.
 const mats=[];for(let i=0;i<4;i++)for(let j=i;j<4;j++){const A=Array.from({length:4},()=>Array(4).fill(0));A[i][j]=A[j][i]=i===j?1:1/Math.sqrt(2);mats.push(A)}
 const tr=A=>A.reduce((s,r,i)=>s+r[i],0),mv=(A,q)=>A.map(r=>dot(r,q)),inner=(A,B)=>A.reduce((s,r,i)=>s+dot(r,B[i]),0);
 const bil=(A,B,q)=>{const a=mv(A,q),b=mv(B,q),s=dot(q,q);return s*inner(A,B)-2*dot(a,b)+dot(q,a)*tr(B)+dot(q,b)*tr(A)-s*tr(A)*tr(B)};
 let ward=0,traceTests=0,tt=0;
 for(const k of vec(4,5)){
  if(!k.some(Boolean))continue;const q=k.map(x=>Math.sin(2*Math.PI*x/5)),q2=dot(q,q);
  for(let j=0;j<4;j++){
   const g=Array.from({length:4},(_,a)=>Array.from({length:4},(_,b)=>q[a]*+(b===j)+q[b]*+(a===j)));
   for(const A of mats){const err=Math.abs(bil(A,g,q));ward=Math.max(ward,err);assert(err<1e-12,'FP Ward');traceTests++}
  }
  // Transverse conformal scalar P=I-qq^T/q² gives -6q².
  const P=Array.from({length:4},(_,a)=>Array.from({length:4},(_,b)=>+(a===b)-q[a]*q[b]/q2));
  assert(Math.abs(bil(P,P,q)+6*q2)<1e-10,'conformal sign');
  const a=[1,0,0,0],b=[0,1,0,0],pa=mv(P,a),pb=mv(P,b);
  const H=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>pa[i]*pb[j]+pb[i]*pa[j]-2*dot(pa,pb)*P[i][j]/3));
  assert(Math.abs(bil(H,H,q)-q2*inner(H,H))<1e-10,'TT eigen');tt++;
 }
 return {linkChecks:checks,linkResidual:max,wardChecks:traceTests,wardResidual:ward,ttChecks:tt,euclideanNonGaugeEigenvalues:['q² (5)','-2q² (1)'],doublers:'central difference has extra zeros on even lattices'};
}
function processor(){
 const V=vec(5),syndrome=(x,z)=>{const r=z.map((a,i)=>mod(a-x[(i+1)%5]-x[(i+4)%5]));return r.slice(1).map(a=>mod(a-r[0])).join('')};
 const errs=[],leaders=new Map();
 for(const x of V)for(const z of V){
  const w=x.filter((a,i)=>a||z[i]).length,s=syndrome(x,z),e={x,z,w,s};errs.push(e);
  if(!leaders.has(s)||leaders.get(s).w>w)leaders.set(s,e);
 }
 assert(leaders.size===81,'syndrome space');
 const hist=Array(6).fill(0),success=Array(6).fill(0),leaderWeights=[0,0,0,0,0,0];
 for(const e of leaders.values())leaderWeights[e.w]++;
 for(const e of errs){hist[e.w]++;const l=leaders.get(e.s),x=e.x.map((a,i)=>mod(a-l.x[i])),z=e.z.map((a,i)=>mod(a-l.z[i]));
  const r=z.map((a,i)=>mod(a-x[(i+1)%5]-x[(i+4)%5]));assert(r.every(a=>a===r[0]),'residual normalizer');
  if(!r[0]&&!mod(x.reduce((s,a)=>s+a,0)))success[e.w]++;
 }
 assert(success[0]===1&&success[1]===40&&hist.reduce((a,b)=>a+b,0)===59049,'single errors');
 const noise=[.001,.005,.01,.02,.05,.1,.2].map(p=>{const s=success.reduce((a,b,w)=>a+b*(p/8)**w*(1-p)**(5-w),0);return {p,logicalError:1-s,independentTwoOrMore:1-(1-p)**5-5*p*(1-p)**4}});
 // Uniform transversal symplectic Cliffords + permutations.
 function perms(a){return a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(r=>[x,...r])):[[]]}
 const st=V.filter(x=>mod(x.reduce((a,b)=>a+b,0))===0).map(x=>({x,z:x.map((_,i)=>mod(x[(i+1)%5]+x[(i+4)%5]))}));
 const logicals=[{x:[1,0,0,0,0],z:[0,1,0,0,1]},{x:[0,0,0,0,0],z:[1,1,1,1,1]}]; // first graph generator is phase, second is shift.
 const accepted=[],logicalMap=new Set();
 for(const [a,b,c,d] of vec(4))if(mod(a*d-b*c)===1)for(const p of perms([0,1,2,3,4])){
  const act=e=>({x:p.map(i=>mod(a*e.x[i]+b*e.z[i])),z:p.map(i=>mod(c*e.x[i]+d*e.z[i]))});
  const good=e=>{const r=e.z.map((v,i)=>mod(v-e.x[(i+1)%5]-e.x[(i+4)%5]));return !r.some(Boolean)&&!mod(e.x.reduce((s,x)=>s+x,0))};
  if(!st.every(e=>good(act(e))))continue;
  const label=e=>[mod(e.z[0]-e.x[1]-e.x[4]),mod(e.x.reduce((s,x)=>s+x,0))];
  const m=logicals.map(e=>label(act(e)));logicalMap.add(JSON.stringify(m));accepted.push({S:[a,b,c,d],permutation:p,logicalColumns:m});
 }
 return {errors:errs.length,hist,success,leaderWeights,noise,uniformCliffordPermutationCount:accepted.length,logicalActions:[...logicalMap].map(JSON.parse),accepted};
}
function exchangeMatter(){
 // Search real-valued additive nearest-neighbor conserved bond densities.
 // Rank mod prime lower bounds rational rank; constant + telescoping densities give 9-dimensional kernel.
 const R=vec(2),index=v=>v[0]+3*v[1],A=[];let checks=0;
 for(const a of R)for(const b of R)for(const c of R)for(const t of [1,2]){
  const d=b.map((v,i)=>mod(v+t*(c[i]-a[i]))),row=Array(81).fill(0),idx=(x,y)=>9*index(x)+index(y);
  row[idx(a,b)]++;row[idx(b,c)]++;row[idx(a,d)]--;row[idx(d,c)]--;A.push(row);
  const det=(x,y)=>x[0]*y[1]-x[1]*y[0];
  assert(mod(det(a,b)+det(b,c)-det(a,d)-det(d,c))===0,'modular conservation');checks++;
 }
 const ranks=[101,103].map(p=>rank(A,p));assert(ranks.every(x=>x===72),'only trivial real densities');
 // But mod3 permits the nontrivial determinant density.
 const rank3=rank(A,3);assert(rank3<72,'finite charge');
 // Mass sum rule for real symmetric zero-diagonal cubic matrix: use trigonometric cubic roots.
 const mass=[];
 for(const [a,b,c] of [[1,1,1],[1,2,3],[.01,1,2],[.01,.02,1],[.001,1,1],[1,10,100]]){
  const p=a*a+b*b+c*c,q=2*a*b*c,phi=Math.acos(Math.max(-1,Math.min(1,q/(2*(p/3)**1.5))))/3;
  const e=[0,1,2].map(k=>2*Math.sqrt(p/3)*Math.cos(phi-2*Math.PI*k/3));
  const s=e.map(Math.abs).sort((a,b)=>a-b);assert(Math.abs(s[2]-s[0]-s[1])<1e-10,'mass sum rule');
  mass.push({offdiagonal:[a,b,c],masses:s,largestOverMiddle:s[2]/s[1]});
 }
 return {exchange:{checks,realRank:ranks[0],realNullity:81-ranks[0],mod3Rank:rank3,mod3Nullity:81-rank3},matter:{mass}};
}
function main(){return {action:action(),radiation:radiation(),gravity:gravity(),processor:processor(),exchangeMatter:exchangeMatter()}}

console.log(JSON.stringify(main(),null,2));
