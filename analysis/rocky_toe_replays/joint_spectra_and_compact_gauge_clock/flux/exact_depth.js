function exact(w,T=320,mu=.02,alpha=.075){
const L=2,M=24,P=Array.from({length:M},(_,i)=>3**i),id=(x,y,z)=>((x%2)*2+y%2)*2+z%2,Q=[];
for(let x=0;x<2;x++)for(let y=0;y<2;y++)for(let z=0;z<2;z++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let v=[x,y,z],p=[...v],q=[...v];p[i]++;q[j]++;let a=3*id(...v)+i,b=3*id(...p)+j,c=3*id(...q)+i,d=3*id(...v)+j;Q.push([a,b,c,d,P[a]+P[b]-P[c]-P[d]]);}
let start=(3**M-1)/2;for(let x=0;x<2;x++)for(let k=0;k<w;k++)start+=P[3*id(x,k,0)];
if(process.argv[2]==='bend')start+=(w?-1:1)*Q[1][4];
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
let r=[0,1,2].map(w=>exact(w,64));
for(let b of [16,32,48,64]){let a=b-16;let s=r.map(x=>(x.out[b-1][0]-(a?x.out[a-1][0]:0))/16);
console.log({b,counts:r.map(x=>x.N),logratio:r.map(x=>x.out[b-1][0]-r[0].out[b-1][0]),gap:s.map(x=>-24*Math.exp(s[0])*Math.expm1(x-s[0]))});}
