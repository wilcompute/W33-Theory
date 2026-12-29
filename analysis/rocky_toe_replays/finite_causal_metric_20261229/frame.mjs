
'use strict';
const assert=(c,msg)=>{if(!c)throw new Error(msg)};
const mat=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j)));
const diag=(a)=>a.map((x,i)=>x[i]);
const maxAbs=(a)=>Math.max(...a.flat(Infinity).map(Math.abs));
const sub=(a,b)=>a.map((v,i)=>Array.isArray(v)?sub(v,b[i]):v-b[i]);
const congr=(a,d)=>mat(a.length,(i,j)=>a[i][j]*d[i]*d[j]);
function inv(A){
 const n=A.length, a=A.map((r,i)=>r.concat(Array.from({length:n},(_,j)=>+(i===j))));
 for(let i=0;i<n;i++){
  let p=i; for(let j=i+1;j<n;j++)if(Math.abs(a[j][i])>Math.abs(a[p][i]))p=j;
  assert(Math.abs(a[p][i])>1e-12,'singular matrix'); [a[i],a[p]]=[a[p],a[i]];
  const t=a[i][i]; a[i]=a[i].map(x=>x/t);
  for(let j=0;j<n;j++)if(j!==i){const s=a[j][i]; a[j]=a[j].map((x,k)=>x-s*a[i][k]);}
 }
 return a.map(r=>r.slice(n));
}
function record(Q){
 const Sigma=inv(Q), sigma=diag(Sigma).map(Math.sqrt);
 const R=congr(Sigma,sigma.map(x=>1/x));
 // Positive correlations guaranteed by connected attractive SPD matrix.
 const I=mat(Q.length,(i,j)=>i===j?0:-Math.log1p(-(R[i][j]**2))/2);
 const measured=mat(Q.length,(i,j)=>i===j?1:Math.sqrt(-Math.expm1(-2*I[i][j])));
 return {P:inv(measured),sigma,R,miResidual:maxAbs(sub(R,measured))};
}
const complete=n=>({n,edges:Array.from({length:n},(_,i)=>Array.from({length:i},(_,j)=>[j,i])).flat()});
const cycle=n=>({n,edges:Array.from({length:n},(_,i)=>[i,(i+1)%n])});
const heawood=()=>({n:14,edges:Array.from({length:7},(_,i)=>[0,1,3].map(d=>[i,7+(i+d)%7])).flat()});
function freud(n){let edges=new Map();const id=(i,j,k)=>((i+n)%n)*n*n+((j+n)%n)*n+(k+n)%n;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)for(let d=1;d<8;d++){
  const u=id(i,j,k),v=id(i+(d&1),j+((d>>1)&1),k+((d>>2)&1));
  const a=Math.min(u,v),b=Math.max(u,v);edges.set(a+','+b,[a,b]);
 }
 return {n:n**3,edges:[...edges.values()]};
}
function signless(G){const L=mat(G.n,()=>0); for(const [i,j] of G.edges){L[i][i]++;L[j][j]++;L[i][j]++;L[j][i]++;}return L;}
function bipartition(G){
 const c=Array(G.n).fill(0), adj=Array.from({length:G.n},()=>[]);
 for(let [i,j] of G.edges){adj[i].push(j);adj[j].push(i);}
 c[0]=1;let q=[0],ok=true;for(let i=0;i<q.length;i++)for(let j of adj[q[i]]){
   if(c[j]===0){c[j]=-c[q[i]];q.push(j);}else if(c[j]===c[q[i]])ok=false;
 }
 assert(q.length===G.n,'connected graph required');return ok?c:null;
}
function gains(G,edgeLog){
 const A=signless(G), rhs=Array(G.n).fill(0);
 G.edges.forEach(([i,j],k)=>{rhs[i]+=edgeLog[k];rhs[j]+=edgeLog[k];});
 const Ai=inv(A);
 return Ai.map(r=>Math.exp(r.reduce((s,v,i)=>s+v*rhs[i],0)));
}
function gaugeAlign(G,P1,P2){
 const rel=gains(G,G.edges.map(([i,j])=>Math.log(P2[i][j]/P1[i][j])));
 return congr(P2,rel.map(x=>1/x));
}
function jacobiEigen(A){
 const n=A.length,M=A.map(r=>r.slice());
 for(let it=0;it<200*n*n;it++){
  let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let v=Math.abs(M[i][j]);if(v>m){m=v;p=i;q=j;}}
  if(m<1e-12)break;
  const t=.5*Math.atan2(2*M[p][q],M[q][q]-M[p][p]), c=Math.cos(t),s=Math.sin(t),a=M[p][p],b=M[q][q],d=M[p][q];
  for(let i=0;i<n;i++)if(i!==p&&i!==q){const x=M[i][p],y=M[i][q];M[i][p]=M[p][i]=c*x-s*y;M[i][q]=M[q][i]=s*x+c*y;}
  M[p][p]=c*c*a-2*c*s*d+s*s*b;M[q][q]=s*s*a+2*c*s*d+c*c*b;M[p][q]=M[q][p]=0;
 }
 return diag(M).sort((a,b)=>a-b);
}
let seed=0x1292026;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32;}
const graphs=[['tetrahedron',complete(4)],['Csaszar primal',complete(7)],['Heawood dual',heawood()],['Freudenthal 3x3x3',freud(3)],['odd cycle 7',cycle(7)],['even cycle 8',cycle(8)]];
const checks=[];
for(const [name,G] of graphs){
 const bip=bipartition(G), eig=jacobiEigen(signless(G));let maxError=0,maxMI=0,maxGain=0,maxAligned=0,maxInvariant=0,maxBoundRatio=0, maxNullResidual=0;
 for(let k=0;k<24;k++){
  const K=mat(G.n,()=>0);for(let [i,j] of G.edges){const c=.5+rand();K[i][j]=K[j][i]=-c;K[i][i]+=c;K[j][j]+=c;}
  for(let i=0;i<G.n;i++)K[i][i]+=1.2+rand(); // arbitrary common diagonal curvature/background
  const w=Array.from({length:G.n},()=>.4+2*rand());
  const s1=.25,s2=1.75, mk=s=>mat(G.n,(i,j)=>K[i][j]+(i===j?s*w[i]:0));
  const A=record(mk(s1)),B=record(mk(s2));maxMI=Math.max(maxMI,A.miResidual,B.miResidual);
  if(bip){
   const t=1.07,d=bip.map(z=>t**z), Qalt=congr(mk(s2),d);
   maxNullResidual=Math.max(maxNullResidual,maxAbs(sub(record(Qalt).R,B.R)));
   continue;
  }
  // Off-diagonals are the only calibrated entries.
  const sA=gains(G,G.edges.map(([i,j])=>Math.log(A.P[i][j]/K[i][j])));
  const sB=gains(G,G.edges.map(([i,j])=>Math.log(B.P[i][j]/K[i][j])));
  maxGain=Math.max(maxGain,maxAbs(sub(sA,A.sigma)),maxAbs(sub(sB,B.sigma)));
  const recovered=Array.from({length:G.n},(_,i)=>(B.P[i][i]/sB[i]**2-A.P[i][i]/sA[i]**2)/(s2-s1));
  maxError=Math.max(maxError,maxAbs(sub(recovered,w)));
  // No knowledge of K at all: two-probe alignment recovers W in the first normalizing gauge.
  const aligned=gaugeAlign(G,A.P,B.P);
  const eff=diag(sub(aligned,A.P)).map(x=>x/(s2-s1));
  maxAligned=Math.max(maxAligned,maxAbs(sub(eff,w.map((x,i)=>x*A.sigma[i]**2))));
  for(const [i,j] of G.edges){
   maxInvariant=Math.max(maxInvariant,Math.abs(eff[i]*eff[j]/A.P[i][j]**2-w[i]*w[j]/K[i][j]**2));
  }
  // Rigorous log-sensitivity bound; use measured perfect ratio plus synthetic edge log noise.
  const eta=G.edges.map(()=>.001*(2*rand()-1));
  const noisy=gains(G,G.edges.map(([i,j],h)=>Math.log(A.P[i][j]/K[i][j])+eta[h]));
  const l2=Math.sqrt(noisy.reduce((s,v,i)=>s+Math.log(v/sA[i])**2,0));
  const norm=Math.sqrt(eta.reduce((s,v)=>s+v*v,0));
  maxBoundRatio=Math.max(maxBoundRatio,l2*Math.sqrt(eig[0])/norm);
 }
 assert(maxMI<1e-12 && maxNullResidual<1e-12 && maxError<1e-9 && maxInvariant<1e-8,'verification failure');
 if(!bip)assert(maxBoundRatio<=1+1e-8 && eig[0]>0 && maxAligned<1e-9,'stability');
 checks.push({graph:name,sites:G.n,edges:G.edges.length,bipartite:!!bip,minSignlessEigenvalue:eig[0],samples:24,maxMassRulerError:maxError,maxMIReconstructionError:maxMI,maxGainError:maxGain,maxUncalibratedAlignError:maxAligned,maxInvariantError:maxInvariant,maxLogStabilityRatio:maxBoundRatio,maxBipartiteCorrelationResidual:maxNullResidual});
}
// Exact rational counterexample on Heawood. All diagonal values below computed from 21/20 rational.
const G=heawood(),b=bipartition(G),s1=1,s2=2,K=mat(G.n,(i,j)=>i===j?5:0);
for(const [i,j] of G.edges)K[i][j]=K[j][i]=-1;
const Q1=mat(G.n,(i,j)=>K[i][j]+(i===j?2:0)),Q2=mat(G.n,(i,j)=>K[i][j]+(i===j?4:0));
const t=21/20,Q2p=congr(Q2,b.map(z=>t**z)),wp=diag(sub(Q2p,Q1)),Kp=mat(G.n,(i,j)=>Q1[i][j]-(i===j?wp[i]:0));
assert(Math.min(...wp)>0&&Math.min(...diag(Kp))>3,'counterexample SPD');
assert(maxAbs(sub(record(Q2).R,record(Q2p).R))<1e-13,'identical normalized records');
const out={theorem:'Differential-mass calibration from normalized attractive Gaussian records',checks,explicitCounterexample:{graph:'Heawood',massSquared:[1,2],t:'21/20',originalW:2,alternativeW_A:'1169/400',alternativeW_B:'513/441',alternativeW:wp,alternativeKDiagonal:diag(Kp),bothProbeRecordResidual:maxAbs(sub(record(Q2).R,record(Q2p).R))},scope:'static Euclidean Gaussian precision, no dynamical gravitational derivation'};

// Exact graph analogue of the massless conformal and shift-symmetric scalar operators.
// L is the supplied reference graph Laplacian; -L approximates the Euclidean Laplacian.
// With chi_i=Omega_i*phi_i, the shift-invariant edge quadratic form has Qmin offdiag L,
// diagonal sum_j c_ij Omega_j/Omega_i and therefore Qmin*Omega=0.
// Define r_i = 6*(L Omega)_i/Omega_i, corresponding to Omega^2 R_g relative flat reference.
let conformalTests=0, maxOmegaError=0,maxCurvError=0,maxXiError=0,maxKernelError=0,maxMinEdgeResidual=0;
for(const [name,G] of graphs.filter(([name,G])=>!bipartition(G))){
 for(let k=0;k<12;k++){
  const L=mat(G.n,()=>0);for(const [i,j] of G.edges){const c=.5+rand();L[i][j]=L[j][i]=-c;L[i][i]+=c;L[j][j]+=c;}
  const Omega=Array.from({length:G.n},()=>.85+.3*rand());
  const r=L.map((row,i)=>6*row.reduce((s,v,j)=>s+v*Omega[j],0)/Omega[i]);
  const Qmin=mat(G.n,(i,j)=>L[i][j]-(i===j?r[i]/6:0));
  const shifted=congr(Qmin,Omega);
  for(let i=0;i<G.n;i++)maxKernelError=Math.max(maxKernelError,Math.abs(Qmin[i].reduce((s,v,j)=>s+v*Omega[j],0)));
  for(const [i,j] of G.edges)maxMinEdgeResidual=Math.max(maxMinEdgeResidual,Math.abs(shifted[i][j]-L[i][j]*Omega[i]*Omega[j]));
  const diagGain=P=>{
   const sig=gains(G,G.edges.map(([i,j])=>Math.log(P[i][j]/L[i][j])));
   return diag(P).map((v,i)=>v/sig[i]**2);
  };
  const Q=(xi,s)=>mat(G.n,(i,j)=>L[i][j]+(i===j?(xi-1/6)*r[i]+s*Omega[i]**2:0));
  // Mass difference cancels arbitrary xi, then calibrated second species detects the common curvature.
  for(const xi of [0,.1,1/6]){
   const m1=1,m2=2;
   const d1=diagGain(record(Q(xi,m1)).P),d2=diagGain(record(Q(xi,m2)).P);
   const recoveredOmega=d2.map((v,i)=>Math.sqrt((v-d1[i])/(m2-m1)));
   maxOmegaError=Math.max(maxOmegaError,maxAbs(sub(recoveredOmega,Omega)));
   const rr=L.map((row,i)=>6*row.reduce((s,v,j)=>s+v*recoveredOmega[j],0)/recoveredOmega[i]);
   maxCurvError=Math.max(maxCurvError,maxAbs(sub(rr,r)));
   const conformal=diagGain(record(Q(1/6,m1)).P);
   const estXi=1/6+rr.reduce((s,v,i)=>s+v*(d1[i]-conformal[i]),0)/rr.reduce((s,v)=>s+v*v,0);
   maxXiError=Math.max(maxXiError,Math.abs(estXi-xi));conformalTests++;
  }
 }
}
assert(Math.max(maxOmegaError,maxCurvError,maxXiError,maxKernelError,maxMinEdgeResidual)<1e-8,'conformal calibration');
out.graphConformalComparator={conformalTests,maxOmegaError,maxCurvError,maxXiError,maxKernelError,maxMinEdgeResidual,description:'L supplied graph reference Laplacian, r=6*(L Omega)/Omega; xi=0, 0.1 and 1/6 independently identifiable after supplied calibrated probes, not selected by geometry.'};

console.log(JSON.stringify(out,null,2));

