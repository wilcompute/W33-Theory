# Coupled-population flux normalizer quotient (pilot)
Conventional hard spin-1 cubic E in {-1,0,1}, H=.02 sum E² minus allowed oriented elementary plaquette shifts. Start sector W from W straight positive x strings (separate y rows). Set Λ=3L³, T=I−H/Λ nonnegative and K(y,x)=T(y,x)g(y)/g(x), g=exp(−alpha sum E²). Column sum of K is one-step weight; normalize column to sample mutation, use systematic population resampling via weights. Same mutation uniforms and systematic offset across sectors; this is common random numbers, not a guaranteed strong coupling. Exact endpoint normalization of infinite population is Z_W(n)=gᵀT_W^n |straight_W>/g(straight_W), the same quantity as deterministic nonbranching calibration. Estimate log ratio by cumulative log incremental normalizer quotient; λ0 from W=0 base normalizer maps back to physical gap via -Λλ0 expm1(slope log ratio). No time discretization of eigenvalue relation; finite transfer projection and population can bias log slopes. Raw step ESS is not ancestry or independent error count. Do not infer Coulomb scaling.

Node replay:
```js
function run(L,N,T,seed,mu=.02,alpha=.12){
let rng=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296;};
let V=L**3,M=3*V,Q=[],id=(x,y,z)=>((x%L)*L+y%L)*L+z%L;
for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++)
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let v=[x,y,z],p=[...v],q=[...v];p[i]++;q[j]++;Q.push([3*id(...v)+i,3*id(...p)+j,3*id(...q)+i,3*id(...v)+j]);}
let S=[0,1,2].map(w=>Array.from({length:N},()=>{let a=new Int8Array(M);for(let x=0;x<L;x++)for(let k=0;k<w;k++)a[3*id(x,k,0)]=1;return {a,e:w*L};}));
let W=Array.from({length:5},(_,k)=>Math.exp(-alpha*(2*k-4))),out=[],tmp=new Float64Array(2*Q.length),ww=new Float64Array(N),nw=new Array(N),rr=new Float64Array(N),B=S.map(()=>Array(4).fill(0)),ess=1;
for(let t=0;t<T;t++){
for(let i=0;i<N;i++)rr[i]=rng();
let z=rng();
for(let k=0;k<S.length;k++){
let ps=S[k],sum=0,sq=0;
for(let i=0;i<N;i++){
let {a,e}=ps[i], diag=M-mu*e,tot=diag;
for(let j=0;j<Q.length;j++){let [l,m,n,o]=Q[j],p=a[l],q=a[m],r=a[n],s=a[o],x=p+q-r-s;
let u=(p<1&&q<1&&r>-1&&s>-1)?W[x+4]:0,d=(p>-1&&q>-1&&r<1&&s<1)?W[4-x]:0;
tmp[2*j]=u;tmp[2*j+1]=d;tot+=u+d;}
let u=rr[i]*tot-diag,j=0;
if(u>=0){for(;j<tmp.length-1&&u>=tmp[j];j++)u-=tmp[j];let [l,m,n,o]=Q[j>>1],d=j&1?-1:1;
a=new Int8Array(a);e+=4+2*d*(a[l]+a[m]-a[n]-a[o]);a[l]+=d;a[m]+=d;a[n]-=d;a[o]-=d;}
nw[i]={a,e};sum+=tot/M;sq+=(tot/M)**2;ww[i]=sum;}
ess=Math.min(ess,sum**2/sq/N);
let next=new Array(N),p=0;for(let i=0;i<N;i++){while(p<N-1&&ww[p]<(i+z)*sum/N)p++;next[i]=nw[p];}S[k]=next;B[k][Math.floor(4*t/T)]+=Math.log(sum/N);}
}
for(let b=0;b<4;b++){let s=Math.ceil((b+1)*T/4)-Math.ceil(b*T/4);let lambda0=Math.exp(B[0][b]/s),slope=B.map(q=>(q[b]-B[0][b])/s);out.push({lambda0,gap:slope.map(x=>-M*lambda0*Math.expm1(x)),slope});}
return {L,N,T,mu,alpha,ess,out};}
for(const [l,n,t,s,a] of [[2,1200,300,117,.075],[2,1200,300,709,.075],[3,800,420,117,.2],[3,800,420,709,.2],[4,400,560,117,.227],[4,400,560,709,.227]]) console.log(JSON.stringify(run(l,n,t,s,.02,a)));
```
