// Node replay: finite spectral root correction, interacting Ising dimer, independent cells, 3D Gaussian lattice, source normalization.
import assert from "node:assert/strict";
const pi=Math.PI;
const close=(x,y,t=1e-10)=>assert(Math.abs(x-y)<t*Math.max(1,Math.abs(x),Math.abs(y)), `${x} != ${y}`);
function bisect(f,a,b){assert(f(a)*f(b)<0);for(let i=0;i<80;i++){let c=(a+b)/2;if(f(a)*f(c)<=0)b=c;else a=c;}return(a+b)/2;}
function Pvis(p,t){let x=0,y=0;for(let i=0;i<p.length;i++){x+=p[i]*Math.cos(i*t);y+=p[i]*Math.sin(i*t);}return Math.hypot(x,y);}
function recordSimpson(p,T,N){let mean=p.reduce((a,x,i)=>a+x*i,0),variance=p.reduce((a,x,i)=>a+x*(i-mean)**2,0),sum=variance/2;for(let i=1;i<=N;i++){let t=T*i/N,v=Pvis(p,t);sum+=(i===N?1:i%2?4:2)*(-Math.log(v)/t**2);}return 2/pi*(T/(3*N))*sum;}
const p=[.25,.5,0,.25], r=bisect(x=>1+2*x+x**3,-1,0);
const otherPairMod=Math.sqrt(-1/r);assert(otherPairMod>1);
const Q=1.25, defect=(1-r*r)/(1-r)**2, I=Q-defect;
const I_sim=recordSimpson(p,2000,400000), minV=.2; // not used: derive bound below from factored polynomial
// |P(e^it)|>= |1-r|? lower product by distances to circle
const Vmin=.25*(1-Math.abs(r))*(otherPairMod-1)**2;
const lastTail=2/pi*(-Math.log(Vmin))/2000;
assert(I_sim<=I+1e-8&&I-I_sim<=lastTail+1e-8);
const cell=[];
for(let N of [1,4,16,64])for(let p0 of [.6,.25]){
 let mean=(1-p0)*N, rec=Math.min(p0,1-p0)*N, deficit=mean-rec;
 const phaseDef=N*(p0<.5?1-2*p0:0);
 close(deficit,phaseDef);
 cell.push({N,p0,ground:p0**N,Q:mean,I:rec,deficit});
}
// Two-level case same visibility p and 1-p despite differing Q.
let maxErr=0;for(let i=0;i<1000;i++){let t=.017*i;maxErr=Math.max(maxErr,Math.abs(Pvis([.2,.8],t)-Pvis([.8,.2],t)));}assert(maxErr<1e-14);
// Gaussian displaced ground vacuum, 3D periodic lattice. Input j = q(delta_0 − 1/L³); modes standing/complex yield same squared amplitude q²/L³.
function gaussian(L,q){
 let xs=Array.from({length:L/2+1},(_,i)=>({sin2:Math.sin(pi*i/L)**2, n:i===0||i===L/2?1:2})), mu=0,Q=0,modes=[];
 let square=0,m=0;for(let i=0;i<xs.length;i++)for(let j=i;j<xs.length;j++)for(let k=j;k<xs.length;k++){
   if(!k)continue;
   const n=(i===k?1:i===j||j===k?3:6)*xs[i].n*xs[j].n*xs[k].n;
   const omega=2*Math.sqrt(xs[i].sin2+xs[j].sin2+xs[k].sin2), weight=n*q*q/(2*L**3*omega**3);
   modes.push([omega,weight]);mu+=weight;Q+=weight*omega;m+=n;square+=weight*omega*omega;
 }assert.equal(m,L**3-1);
 const D=t=>modes.reduce((sum,[w,v])=>sum+2*v*Math.sin(w*t/2)**2,0);
 let times=[1,2,4,8,16,32,64], temporal=times.map(t=>[t,D(t)]);for(let [t,d] of temporal)assert(d<=(13/32)*q*q*(5+Math.log(1+t)));
 const delta=.5,N=4095; // ≤ π/ωmax = .9069 ...
 let rec=0;for(let j=1;j<=N;j+=2)rec+=D(delta*j)/j**2;rec*=4/(pi*delta);
 const bound=13*q*q/(8*pi*delta*N)*(6+Math.log1p(N*delta));
 assert(Q>=rec-1e-11&&Q-rec<=bound+1e-10);
 const tighterBound=8*mu/(pi*delta*N);
 assert(Q-rec<=tighterBound+1e-10);
 return {L,q,mu,p0:Math.exp(-mu),Q,oddTicks:N,recordEstimate:rec,missing:Q-rec,bound,tighterBound,temporal};
}
const lattice=[8,16,32,64,128].map(L=>gaussian(L,4));
const slope=lattice.slice(1).map((x,i)=>(x.mu-lattice[i].mu)/Math.log(2));
const result={interactingDimer:{p,r,otherPairMod,Q,defect,I,I_sim,Vmin,lastTail,repeat2ground:p[0]**2,repeat2defect:2*defect},cell,visibilityAmbiguityMaxErr:maxErr,lattice,orthogonalityLogSlopes:slope,predictedLogSlope:16/(4*pi*pi)};
// Reflect the interior root into its outside counterpart, preserving physical nonnegative weights.
const a=-r,b=1/a, pOuter=[b/4,(1-a)/4,(1-a*a)/4,a/4];
const QOuter=pOuter.reduce((s,v,i)=>s+v*i,0);
close(pOuter.reduce((s,x)=>s+x,0),1);assert(pOuter.every(x=>x>0));close(QOuter,I);
let outerError=0;for(let i=0;i<2000;i++)outerError=Math.max(outerError,Math.abs(Pvis(pOuter,.013*i)-Pvis(p,.013*i)));
assert(outerError<1e-13);
result.interactingDimer.outerComparator={p:pOuter,Q:QOuter,visibilityMaxError:outerError};
console.log(JSON.stringify(result,null,2));
