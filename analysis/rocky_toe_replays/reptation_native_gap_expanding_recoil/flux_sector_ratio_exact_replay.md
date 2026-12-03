# Nonbranching flux-sector endpoint ratio, exact sparse L2 calibration
Pinned control: 6ff608b98586988239c03145b8b0291858e59df4, conventional hard spin-1 cubic H=.02 sum E²−A with oriented plaquette moves. Let T=I−H/Λ with Λ=3L³. It is nonnegative at this μ, with positive diagonal. The deterministic replay builds the sparse graph from each straight-string source in W=0,1,2 (W=0 empty), with connected counts 146327,111264,50130. Prior independent full-sector census gave 16 additional W0 frozen isolated states, with positive energy .48; trial two-state connected projection already gives negative energy. The other connected counts match the full prior census.

With g(x)=exp(−alpha E²(x)), Z_W(n)=gᵀT_W^n|straight_W⟩/g(straight_W). Compute the endpoint quotient R_W(n)=Z_W(n)/Z_0(n), not an energy expectation or count. The normalizations at each power step are carried into logZ without approximation to propagation (floating arithmetic only). Perron–Frobenius in each connected sector implies lim (log R_W(n+b)−log R_W(n))/b=log(λ_W/λ0). Map to energy gap with −Λ λ0 expm1(slope), using λ0 from the baseline endpoint growth. No independent diagonalizations or mixed energy subtraction in this estimator. At power 320, log R1=−6.505115121957317, log R2=−24.569413640177032. Last-20 slopes give ΔE1=.8347370407090512 and ΔE2=3.153464548445352, matching prior sparse diagonalization. At powers 80 and 240 values respectively (.8348906594,3.1534386083) and (.834737040708,3.153464548319). No interval numerical certificate. The companion stochastic branching pilot tracks the identical quotient at L=2,3,4; no inference of bulk scaling.

Node replay:
```js
function exact(w,T=320,mu=.02,alpha=.075){
const L=2,M=24,P=Array.from({length:M},(_,i)=>3**i),id=(x,y,z)=>((x%2)*2+y%2)*2+z%2,Q=[];
for(let x=0;x<2;x++)for(let y=0;y<2;y++)for(let z=0;z<2;z++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let v=[x,y,z],p=[...v],q=[...v];p[i]++;q[j]++;let a=3*id(...v)+i,b=3*id(...p)+j,c=3*id(...q)+i,d=3*id(...v)+j;Q.push([a,b,c,d,P[a]+P[b]-P[c]-P[d]]);}
let start=(3**M-1)/2;for(let x=0;x<2;x++)for(let k=0;k<w;k++)start+=P[3*id(x,k,0)];
let keys=[start],map=new Map([[start,0]]),N=150000,offset=new Int32Array(N+1),degree=new Uint8Array(N),E=new Uint8Array(N),adj=new Int32Array(6500000),a=new Int8Array(M);
let z=0;for(let k=0;k<keys.length;k++){let key=keys[k],q=key,e=0;offset[k]=z;
for(let j=0;j<M;j++){let v=q%3-1;q=Math.floor(q/3);a[j]=v;e+=v*v;}E[k]=e;
for(let [i,j,l,m,d] of Q){let p=a[i],q=a[j],r=a[l],s=a[m];
if(p<1&&q<1&&r>-1&&s>-1){let n=key+d,t=map.get(n);if(t===undefined){t=keys.length;map.set(n,t);keys.push(n);}adj[z++]=t;}
if(p>-1&&q>-1&&r<1&&s<1){let n=key-d,t=map.get(n);if(t===undefined){t=keys.length;map.set(n,t);keys.push(n);}adj[z++]=t;}}
degree[k]=z-offset[k];}
N=keys.length;offset[N]=z;if(N>150000||z>adj.length)throw Error("capacity");
let v=new Float64Array(N),u=new Float64Array(N),g=Float64Array.from({length:N},(_,k)=>Math.exp(-alpha*E[k])),out=[];v[0]=1/g[0];let logZ=0;
for(let step=0;step<T;step++){let Z=0;for(let k=0;k<N;k++){let t=(M-mu*E[k])*v[k];for(let i=offset[k];i<offset[k+1];i++)t+=v[adj[i]];u[k]=t/M;Z+=u[k]*g[k];}for(let k=0;k<N;k++)u[k]/=Z;[v,u]=[u,v];logZ+=Math.log(Z);out.push([logZ,Z]);}return {w,N,edges:z,out};
}
let r=[0,1,2].map(w=>exact(w));
for(let b of [40,80,120,160,240,320]){let a=b-20;let s=r.map(x=>(x.out[b-1][0]-x.out[a-1][0])/20);
console.log({b,counts:r.map(x=>x.N),logratio:r.map(x=>x.out[b-1][0]-r[0].out[b-1][0]),gap:s.map(x=>-24*Math.exp(s[0])*Math.expm1(x-s[0]))});}
```
