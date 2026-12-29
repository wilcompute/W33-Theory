// Compact product gauge-Higgs reference and bridge replica pinning.
// node photon.mjs
const assert=(x,s)=>{if(!x)throw Error(s)}
const step=[[-1,-1],[-1,1],[1,-1],[1,1]];
function h(a,b){
 let v=0;for(let k=-12;k<=12;k++)v+=Math.sqrt(2*Math.PI/a)*Math.exp(-((b+2*Math.PI*k)**2)/(2*a))
 return v;
}
let checks=0,heat=[];
for(const a of [.3,.5,1,2,3,4]){
 const N=8192,rs=Array(6).fill(0),is=Array(6).fill(0);let mn=Infinity,mx=0;
 for(let i=0;i<N;i++){let x=2*Math.PI*i/N,y=h(a,x);mn=Math.min(mn,y);mx=Math.max(mx,y);for(let j=0;j<6;j++){rs[j]+=y*Math.cos(j*x)/N;is[j]+=y*Math.sin(j*x)/N}}
 for(let j=0;j<6;j++){assert(Math.abs(rs[j]-Math.exp(-a*j*j/2))<2e-13&&Math.abs(is[j])<2e-13,'wrapped Fourier');checks++}
 let gaugeResid=0;for(let i=0;i<100;i++){let A=i*.127,phi=i*.73,psi=-i*.427,g=.67*i,t=.32*i;gaugeResid=Math.max(gaugeResid,Math.abs(Math.cos(A+psi-phi)-Math.cos(A+g-t+psi+t-phi-g)));checks++;}
 assert(gaugeResid<1e-12,'gauge invariance');
 heat.push({a,min:mn,max:mx,neutralGapLowerOverU:mn/(2*mx),singleLinkOverlap:Math.exp(-a/2),bareWilsonPerLinkLower:Math.exp(-a)})
}
// For fixed endpoint bridges, discrete time layered graph. DP pair states relative to same origin.
function dp(L,a){
 const M=L+1,S=M**4;
 const idx=(x,y,z,w)=>((x*M+y)*M+z)*M+w;
 let p=new Float64Array(S),d=new Float64Array(S);p[idx(0,0,0,0)]=1;
 let updates=0;
 for(let t=0;t<L;t++){
  let pp=new Float64Array(S),dd=new Float64Array(S);
  let lo=Math.max(0,t-L/2),hi=Math.min(t,L/2);
  let l2=Math.max(0,t+1-L/2),h2=Math.min(t+1,L/2)
  // Positions represented by number of + steps (two independent axes each).
  for(let x=lo;x<=hi;x++)for(let y=lo;y<=hi;y++)for(let z=lo;z<=hi;z++)for(let w=lo;w<=hi;w++){
   const i=idx(x,y,z,w);if(!p[i])continue;
   for(let s=0;s<4;s++)for(let r=0;r<4;r++){
    let X=x+(s>>1),Y=y+(s&1),Z=z+(r>>1),W=w+(r&1)
    if(Math.min(X,Y,Z,W)<l2||Math.max(X,Y,Z,W)>h2)continue;
    let contact=+(x===z&&y===w&&s===r),factor=(contact?Math.exp(a):1)/16,j=idx(X,Y,Z,W);
    pp[j]+=p[i]*factor; dd[j]+=(d[i]+contact*p[i])*factor;updates++;
   }
  }p=pp;d=dd;
 }
 let j=idx(L/2,L/2,L/2,L/2);return {Z:p[j],contact:d[j]/p[j],updates}
}
function enumPaths(L){
 let paths=[];
 function go(s,x,y,xs){
  if(s===L){if(x===0&&y===0)paths.push(xs);return}
  for(let j=0;j<4;j++){let [dx,dy]=step[j];if(Math.abs(x+dx)<=L-s-1&&Math.abs(y+dy)<=L-s-1)go(s+1,x+dx,y+dy,[...xs,[x,y,j]])}
 }
 go(0,0,0,[]);return paths;
}
function count(a,b){let c=0;for(let t=0;t<a.length;t++){let A=a[t],B=b[t];c+=+(A[0]===B[0]&&A[1]===B[1]&&A[2]===B[2])}return c;}
let enumCases=[],pairs=0;
for(const L of [2,4,6]){
 let paths=enumPaths(L),hist=Array(L+1).fill(0);for(const p of paths)for(const q of paths){hist[count(p,q)]++;pairs++;}
 for(const a of [.3,1,2,4]){
  const z=hist.reduce((s,c,j)=>s+c*Math.exp(a*j),0)/16**L;
  const con=hist.reduce((s,c,j)=>s+c*j*Math.exp(a*j),0)/16**L/z;
  let d=dp(L,a);assert(Math.abs(d.Z-z)<1e-9*Math.max(1,z)&&Math.abs(d.contact-con)<1e-12,'bridge DP');
  enumCases.push({L,a,paths:paths.length,replicaPairs:paths.length**2,Z:z,contact:con,dpUpdates:d.updates});
 }
}
function agm(a,b){for(let i=0;i<100;i++){let A=(a+b)/2,B=Math.sqrt(a*b);if(Math.abs(A-B)<1e-15*A)return A;a=A;b=B}throw Error('agm')}
// Green function G(1+delta) = [ (1+delta) AGM(1,sqrt(delta/(1+delta))) ]^-1.
function G(logd){let d=Math.exp(logd);return 1/((1+d)*agm(1,Math.sqrt(d/(1+d))))}
function solve(a){let v=Math.expm1(a)/4;let lo=-680,hi=Math.log(2+v);
 assert(v*G(lo)>1&&v*G(hi)<1,'bracket');
 for(let j=0;j<120;j++){let m=(lo+hi)/2;if(v*G(m)>1)lo=m;else hi=m}
 return (lo+hi)/2;
}
let limits=[];
for(const a of [.1,.2,.3,.5,.75,1,1.5,2,3,4]){
 let logd=solve(a),d=Math.exp(logd),v=Math.expm1(a)/4,e=1e-6;
 let dlog=(solve(a+e)-solve(a-e))/(2*e),density=d/(1+d)*dlog;
 assert(Math.abs(v*G(logd)-1)<1e-12&&density>0&&density<1,'positive pinning density');
 limits.push({a,logGap:logd,lambdaMinusOne:d,freeEnergy:Math.log1p(d),edgeContactDensity:density,dressedEnergyPerLayerOverU:density/2});
}
function finiteG(L,lambda){let g=0,gg=0,cs=Array.from({length:L},(_,i)=>Math.cos(Math.PI*i/L)**2);for(let x of cs)for(let y of cs){let z=1/(lambda-x*y);g+=z;gg+=z*z}return [g/L**2,gg/L**2]}
let finite=[];
for(const a of [.5,1,2,4])for(const L of [8,16,32,64,128,256]){
 let v=Math.expm1(a)/4,lo=1,hi=1+v+1;
 for(let j=0;j<60;j++){let m=(lo+hi)/2;if(v*finiteG(L,m)[0]>1)lo=m;else hi=m}
 let lambda=(lo+hi)/2, [g,gg]=finiteG(L,lambda);
 assert(Math.abs(v*g-1)<1e-8,'torus root');
 let density=Math.exp(a)/(4*lambda*v*v*gg);
 assert(density>0&&density<1,'torus density');
 finite.push({a,L,lambdaMinusOne:lambda-1,density});
}
let bridge=[];
for(const L of [8,12,16,24,32])for(const a of [.5,1,2,4]){
 let d=dp(L,a),d0=dp(L,0),p=Math.exp(-a*L)*d.Z/d0.Z;
 assert(p>0&&p<=1+1e-12,'norm');
 bridge.push({a,L,coherentNorm:p,minusLogNormPerLayer:-Math.log(p)/L,contactDensity:d.contact/L,energyPerLayerOverU:d.contact/(2*L),updates:d.updates});
}
// General transverse dimension threshold; central binomial Pascal moments.
// G_d(1)=sum [choose(2n,n)/4^n]^d; Wallis+integral tail bounds when d>2.
let critical=[];{
 const N=200000, dims=[3,4,5,6], sums=dims.map(()=>1);let pn=1;
 for(let n=1;n<=N;n++){pn*=1-1/(2*n);for(let i=0;i<dims.length;i++)sums[i]+=pn**dims[i]}
 for(let i=0;i<dims.length;i++){
  const d=dims[i],s=d/2,c=Math.PI**(-s);
  const lo=sums[i]+c*(N+1.5)**(1-s)/(s-1),hi=sums[i]+c*N**(1-s)/(s-1);
  assert(lo<=hi+1e-14&&hi-lo<2e-8,'Pascal Green tail');
  critical.push({transverseDimension:d,spaceDimension:d+1,N,Glower:lo,Gupper:hi,aCriticalLower:Math.log1p(2**d/hi),aCriticalUpper:Math.log1p(2**d/lo)});
 }
}
const result={heatKernelChecks:checks,heat,pairs,enumCases,limits,finite,bridge,critical};
if(typeof console!=='undefined')console.log(JSON.stringify(result,null,2));
