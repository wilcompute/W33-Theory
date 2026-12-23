
const assert=require("node:assert/strict");
const mod=(x,n)=>(x%n+n)%n;
function conv(a,b){let n=a.length,c=Array(n).fill(0);for(let i=0;i<n;i++)for(let j=0;j<n;j++)c[(i+j)%n]+=a[i]*b[j];return c;}
function flat(n,delta){let u=Math.exp(-delta);let logq=n*(Math.log1p(-u)-Math.log1p((n-1)*u));let q=Math.exp(logq),oneMinusQ=-Math.expm1(logq),p0=1-(1-1/n)*oneMinusQ,w=oneMinusQ/(1+(n-1)*q);return {n,delta,p0,globalNonzero:1-p0,w};}
function heat(n,t,K=100){let v=Array(n).fill(0),p=Array(n).fill(0),w=Math.exp(-2*t);v[0]=1;
 for(let k=0;k<K;k++){for(let i=0;i<n;i++)p[i]+=w*v[i];v=v.map((_,i)=>(v[mod(i-1,n)]+v[(i+1)%n])/2);w*=2*t/(k+1)}return p;}
let tests=0;
for(let n of [2,3,4,6,8,12])for(let d of [0.2,1,3,10]){let u=Math.exp(-d),f=Array(n).fill(u/(1+(n-1)*u));f[0]=1/(1+(n-1)*u);let p=f;for(let k=1;k<n;k++)p=conv(p,f);let x=flat(n,d);assert(Math.abs(p[0]-x.p0)<1e-11);assert(Math.abs(p[1]/p[0]-x.w)<1e-11);tests++;}
for(let n of [2,3,4,6,8,12])for(let t of [.01,.05,.1,.3]){let f=heat(n,t),p=f;for(let k=1;k<n;k++)p=conv(p,f);let q=heat(n,n*t);assert(Math.max(...p.map((x,i)=>Math.abs(x-q[i])))<1e-11);assert(1-q[0]<=2*n*t+1e-12);tests++;}
function route(n){let par=Array.from({length:n},(_,i)=>i===0?-1:Math.floor((i-1)/2)),z=Array(n).fill(0),b=Array(n).fill(0),maxFailures=0,maxEnergy=0,moves=0;
function check(){let q=z.map(x=>-x);for(let i=1;i<n;i++){q[i]+=b[i];q[par[i]]-=b[i];}maxFailures=Math.max(maxFailures,q.filter(x=>mod(x,n)!==0).length);
maxEnergy=Math.max(maxEnergy,b.slice(1).reduce((s,_,i)=>s+(z[i+1]-z[par[i+1]])**2,0));return q;}
for(let i=0;i<n;i++){z[i]++;moves++;check();for(let j=i;j!==0;j=par[j]){b[j]++;moves++;check();}}
assert(z.every(x=>x===1)&&check().every(x=>mod(x,n)===0)&&maxFailures<=2);
return {n,moves,maxFailures,maxGradientEnergy:maxEnergy};}
let routes=[2,3,4,7,12,31,64].map(route),N=27360,P=6*16**4,A=4.432614569867758e-9,B0=1+A*A/(1-A),flatRows=[];
function cutBound(w){let a=A*A/(1-A),b=w*A/(1-A);return Math.exp(P*Math.log1p(a))*Math.expm1(P*Math.log1p(b/(1+a)));}
for(let d of [15,20,22,24,26,30,34]){let f=flat(N,d);flatRows.push({...f,TVbadNoGradientUpper:-Math.expm1(P*Math.log(f.p0)),TVbadEta15Upper:Math.min(1,cutBound(f.w)),flatGaussPathUpper:2*d});}
// N is enormous but for these small total Poisson means the zero probability
// can be evaluated on Z: wrapping tails (>=N jumps) are negligible.
function returnProb(t){let w=Math.exp(-2*t),s=w;for(let m=1;m<300;m++){w*=t*t/(m*m);s+=w;}return s;}
let heatRows=[];
for(let t of [1e-4,1e-6,1e-8,1e-9,1e-11,1e-13]){let p0=returnProb(N*t),w=Math.min(1,Math.expm1(2*N*t));heatRows.push({t,tau:N*t,p0,TVbadNoGradientUpper:Math.min(1,2*N*t*P),TVbadEta15Upper:Math.min(1,cutBound(w)),midpointModularBarrierLower:N/2*Math.log(1/(2*t))-2*N*t});}
let hist=[1,4,25,858,5800,7232,13440];assert.equal(hist.reduce((a,b)=>a+b,0),N);
let sumD=hist.reduce((s,x,i)=>s+i*x,0);
console.log(JSON.stringify({sumTests:tests,routes,flatRows,heatRows,native:{N,P,sumDistance:sumD,commonUnitMoves:N+sumD,gradientBarrierLower:.15*N/4,gradientRouteUpper:85050}},null,2));
