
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

const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0)));
const trans=A=>A[0].map((_,j)=>A.map(r=>r[j]));
const select=(A,I,J)=>I.map(i=>J.map(j=>A[i][j]));
const corr=A=>congr(A,diag(A).map(v=>1/Math.sqrt(v)));
const add=(a,b)=>a.map((r,i)=>r.map((v,j)=>v+b[i][j]));
function condCov(R,A,B){let Raa=select(R,A,A);if(!B.length)return Raa;const Rab=select(R,A,B),Rbb=select(R,B,B);return sub(Raa,mul(mul(Rab,inv(Rbb)),trans(Rab)));}
function calibrate(G,P,K) {
 const sig=gains(G,G.edges.map(([i,j])=>Math.log(P[i][j]/K[i][j])));
 return diag(P).map((v,i)=>v/sig[i]**2);
}
function patchgraph(K,I){
 const edges=[];for(let i=0;i<I.length;i++)for(let j=i+1;j<I.length;j++)if(K[I[i]][I[j]]!==0)edges.push([i,j]);
 return {n:I.length,edges};
}
function precisionFromLocalR(R,I,B){return inv(corr(condCov(R,I,B)));}
const Gbig=freud(3),Kbig=signless(Gbig);for(let i=0;i<Gbig.n;i++)for(let j=0;j<Gbig.n;j++)if(i!==j)Kbig[i][j]*=-1;
const patchTests=[];
let maxCondQ=0,maxTwoMass=0,maxMI=0,maxMarginalBias=0,minMarginalEigen=Infinity,maxConcavityEigen=-Infinity,maxBoundaryResidual=0;
for(let k=0;k<24;k++){
 const w=Array.from({length:Gbig.n},()=>.5+1.5*rand());
 const K=Kbig.map(r=>r.slice());for(let i=0;i<K.length;i++)K[i][i]+=.7+rand();
 const Q=s=>mat(Gbig.n,(i,j)=>K[i][j]+(i===j?s*w[i]:0));
 const A=[0,9,12,13].map(v=>((Math.floor(v/9)+Math.floor(k/9))%3)*9+((Math.floor(v/3)%3+Math.floor(k/3)%3)%3)*3+(v%3+k%3)%3); // translates via a label shift; not always tetra clique, ensure nonbipartite alternative
 let G=patchgraph(K,A);if(bipartition(G)){throw Error('unexpected bipartite patch');}
 const B=Array.from({length:Gbig.n},(_,i)=>i).filter(i=>!A.includes(i)&&A.some(a=>K[a][i]!==0));
 const E=Array.from({length:Gbig.n},(_,i)=>i).filter(i=>!A.includes(i));
 const KA=select(K,A,A);
 const local=[],marg=[];
 for(const s of [1,2,3]){
   const Qs=Q(s),R=record(Qs).R,P=precisionFromLocalR(R,A,B),Pdirect=record(select(Qs,A,A)).P;
   maxCondQ=Math.max(maxCondQ,maxAbs(sub(P,Pdirect)));
   const fullSigma=inv(Qs),covB=condCov(fullSigma,A,B),covE=condCov(fullSigma,A,E);
   maxBoundaryResidual=Math.max(maxBoundaryResidual,maxAbs(sub(covB,covE)));
   const margQ=inv(select(fullSigma,A,A));marg.push(margQ);
   local.push(calibrate(G,P,KA));
 }
 const rec=local[1].map((v,i)=>v-local[0][i]);maxTwoMass=Math.max(maxTwoMass,maxAbs(sub(rec,A.map(i=>w[i]))));
 const diff=sub(marg[1],marg[0]),baseline=mat(A.length,(i,j)=>i===j?w[A[i]]:0);
 const excess=sub(diff,baseline);
 maxMarginalBias=Math.max(maxMarginalBias,...diag(excess));minMarginalEigen=Math.min(minMarginalEigen,jacobiEigen(excess)[0]);
 const second=add(sub(marg[2],marg[1]),sub(marg[0],marg[1]));maxConcavityEigen=Math.max(maxConcavityEigen,jacobiEigen(second).at(-1));
}
assert(maxCondQ<1e-12&&maxTwoMass<1e-10&&minMarginalEigen>=-1e-10&&maxConcavityEigen<1e-10,'global conditioning');
const K5=mat(5,(i,j)=>i===j?(i===4?2:5):i<4&&j<4?-1:Math.min(i,j)===0&&Math.max(i,j)===4?-1:0);
const A4=[0,1,2,3],K4=select(K5,A4,A4),GG=complete(4),naive=[];
for(let s of [1,2]){
 const Q=mat(5,(i,j)=>K5[i][j]+(i===j?s:0));
 const P=record(Q).R;naive.push(calibrate(GG,inv(select(P,A4,A4)),K4));
}
const witness=naive[1].map((v,i)=>v-naive[0][i]);
assert(Math.abs(witness[0]-13/12)<1e-12&&maxAbs(sub(witness.slice(1),[1,1,1]))<1e-12,'leaf marginal exact');
const localVsGlobal={tests:24,maxConditionalPrecisionResidual:maxCondQ,maxConditionalMassError:maxTwoMass,maxBoundaryVsAllOutsideCovarianceError:maxBoundaryResidual,maxMarginalDiagonalInflation:maxMarginalBias,minMarginalInflationEigenvalue:minMarginalEigen,maxSecondDifferenceEigenvalue:maxConcavityEigen,exactLeafWitness:{wTrue:[1,1,1,1],wNaive:witness,exact:'13/12 at linked vertex, 1 elsewhere'}};
// Abstract synchronization: 3 cyclic overlapping charts, each shared sample has an internally valid local ruler.

const chartValues=[[2,1,1],[1,3,1],[1,.2,1]], chartRecovered=[];
const TK=mat(3,(i,j)=>i===j?3:-1);
for(const ww of chartValues){
 const d=[1,2].map(s=>calibrate(complete(3),record(mat(3,(i,j)=>TK[i][j]+(i===j?s*ww[i]:0))).P,TK));
 chartRecovered.push(d[1].map((x,i)=>x-d[0][i]));
}
const inconsistent=[chartRecovered[0][0]/chartRecovered[1][0],chartRecovered[1][1]/chartRecovered[2][0],chartRecovered[2][1]/chartRecovered[0][1]],cycleProduct=inconsistent.reduce((a,b)=>a*b,1);

assert(Math.abs(cycleProduct-1.2)<1e-12,'nontrivial scale holonomy');
const LhDirections=Array.from({length:7},(_,i)=>[+(!!((i+1)&1)),+(!!((i+1)&2)),+(!!((i+1)&4))]);
const cube=Array.from({length:8},(_,i)=>[+(!!(i&1)),+(!!(i&2)),+(!!(i&4))]);
const cubeEdges=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){let d=cube[j].map((v,k)=>v-cube[i][k]);if(d.every(v=>v>=0)||d.every(v=>v<=0))cubeEdges.push([i,j]);}
const GC={n:8,edges:cubeEdges},BI=inv(signless(GC));
function cubeGains(edgeLog){const rhs=Array(8).fill(0);cubeEdges.forEach(([i,j],k)=>{rhs[i]+=edgeLog[k];rhs[j]+=edgeLog[k];});return BI.map(r=>Math.exp(r.reduce((s,v,i)=>s+v*rhs[i],0)));}
function cubeCal(P,Kscale){const sig=cubeGains(cubeEdges.map(([i,j])=>Math.log(P[i][j]/(-Kscale))));return diag(P).map((v,i)=>v/sig[i]**2);}
function torus(n){
 const N=n**3,h=2*Math.PI/n,xy=i=>[Math.floor(i/n/n),Math.floor(i/n)%n,i%n],id=(i,j,k)=>((i+n)%n)*n*n+((j+n)%n)*n+(k+n)%n;
 const jump=(i,d)=>id(...xy(i).map((v,k)=>v+d[k]));
 const u=[],trueR=[];
 for(let i=0;i<N;i++){
  const [x,y,z]=xy(i).map(v=>v*h),a=.17,b=.11,c=.045;
  u[i]=a*Math.cos(x)+b*Math.sin(2*y)+c*Math.cos(z+x);
  const lap=-4*a*Math.cos(x)-16*b*Math.sin(2*y)-12*c*Math.cos(z+x);
  const grad=[-a*Math.sin(x)-c*Math.sin(x+z),2*b*Math.cos(2*y),-c*Math.sin(x+z)];
  const ng=grad.reduce((s,a,i)=>s+grad.reduce((r,b,j)=>r+a*b*(i===j?4:2),0),0);
  trueR[i]=Math.exp(-2*u[i])*(-4*lap-2*ng);
 }
 const W=u.map(v=>Math.exp(2*v));
 const scales=Array.from({length:N},(_,i)=>Math.exp(.5*Math.sin(i*.37)+.2*Math.cos(i*.15)));
 let errLocal=0,errSharedFrame=0,badFrame=0;const patch=[];
 const stiff=1/(h*h);
 const K=mat(8,(i,j)=>i===j?14*stiff:0);for(const [i,j] of cubeEdges)K[i][j]=K[j][i]=-stiff;
 for(let p=0;p<N;p++){
   const sites=cube.map(d=>jump(p,d)),wp=sites.map(i=>W[i]),dd=[];
   for(let s of [1,2]){
    const Q=mat(8,(i,j)=>K[i][j]+(i===j?s*wp[i]:0));
    dd.push(cubeCal(record(Q).P,scales[p]*stiff));
   }
   const est=dd[1].map((v,i)=>v-dd[0][i]);errLocal=Math.max(errLocal,maxAbs(sub(est,wp.map(v=>scales[p]*v))));
   const log=est.map(Math.log);patch.push(log);
   // Independent supplied local clock rates b_p Omega, with arbitrary local clock calibration.
   const b=Math.exp(.3*Math.cos(.23*p)), lrat=est.map((w,i)=>Math.log(w/(b*b*wp[i])));
   errSharedFrame=Math.max(errSharedFrame,Math.max(...lrat)-Math.min(...lrat));
   const wrongRat=lrat.map((v,i)=>v-.2*Math.sin(h*xy(sites[i])[0]));badFrame=Math.max(badFrame,Math.max(...wrongRat)-Math.min(...wrongRat));
 }
 // Chart p to chart q along positive or negative axial neighbor. Their common four samples determine ratio.
 let errOverlap=0,errHol=0;
 const offset=(axis,sgn)=>Array.from({length:3},(_,k)=>k===axis?sgn:0);
 function logRatio(p,axis,sgn){
  const q=jump(p,offset(axis,sgn));const vals=[];
  for(let i=0;i<8;i++)if(cube[i][axis]===(sgn>0?1:0)){
   const j=i^(1<<axis);vals.push(patch[p][i]-patch[q][j]);
  }
  errOverlap=Math.max(errOverlap,Math.max(...vals)-Math.min(...vals));
  return vals.reduce((a,b)=>a+b,0)/4;
 }
 const loga=Array(N).fill(NaN);loga[0]=0;let queue=[0];
 for(let k=0;k<queue.length;k++)for(let axis=0;axis<3;axis++)for(const sgn of [-1,1]){
   const p=queue[k],q=jump(p,offset(axis,sgn)),b=loga[p]-logRatio(p,axis,sgn);
   if(Number.isNaN(loga[q])){loga[q]=b;queue.push(q);}else errHol=Math.max(errHol,Math.abs(loga[q]-b));
 }
 // All local weights now agree up to common scale. One external anchor used only to compare dimensionful R.
 let What=patch.map((x,p)=>Math.exp(x[0]-loga[p]));const norm=W[0]/What[0];What=What.map(v=>norm*v);
 const errGlued=maxAbs(sub(What,W));
 const v=What.map(x=>x**.25);
 const Lv=v.map((a,i)=>LhDirections.reduce((s,d)=>s+(2*a-v[jump(i,d)]-v[jump(i,d.map(x=>-x))])*stiff,0));
 const R=v.map((a,i)=>8*Lv[i]/a**5),wt=h**3/Math.sqrt(32);
 const volume=wt*v.reduce((s,x)=>s+x**6,0);
 const integrated=wt*R.reduce((s,x,i)=>s+x*v[i]**6,0);
 const energy=8*wt*v.reduce((s,a,i)=>s+LhDirections.reduce((r,d)=>r+stiff*(v[jump(i,d)]-a)**2,0),0);
 const Y=integrated/Math.cbrt(volume);
 const volumeTrue=wt*W.reduce((s,w)=>s+w**1.5,0);
 const Ytrue=wt*trueR.reduce((s,r,i)=>s+r*W[i]**1.5,0)/Math.cbrt(volumeTrue);
 const maxR=maxAbs(sub(R,trueR)),rms=Math.sqrt(sub(R,trueR).reduce((s,x)=>s+x*x,0)/N);
 assert(errLocal<1e-8&&errOverlap<1e-8&&errHol<1e-8&&errGlued<1e-8&&Math.abs(integrated-energy)<1e-7,'torus replay');
 return {n,sites:N,h,patches:N,conditionalMassProbeRuns:2*N,maxLocalMassRulerError:errLocal,maxSharedClockFrameResidual:errSharedFrame,maxIncompatibleClockFrameResidual:badFrame,maxOverlapLogResidual:errOverlap,maxCycleLogResidual:errHol,maxGluedWError:errGlued,maxR,RMSCurvatureError:rms,integratedR:integrated,positiveEnergyAction:energy,actionIdentityResidual:Math.abs(integrated-energy),dimensionlessY:Y,continuumSampleY:Ytrue,YError:Math.abs(Y-Ytrue)};
}
const refinements=[8,16,24].map(torus);
for(let i=1;i<refinements.length;i++)assert(refinements[i].RMSCurvatureError<refinements[i-1].RMSCurvatureError,'refinement convergence');
const out={scope:'static supplied Euclidean Gaussian nearest-neighbor action; known reference chart and probe masses, no Einstein dynamics',localVsGlobal,scaleHolonomyWitness:{localW:chartValues,reconstructedW:chartRecovered,chartRatios:inconsistent,closedProduct:cycleProduct},refinements};
console.log(JSON.stringify(out,null,2));

