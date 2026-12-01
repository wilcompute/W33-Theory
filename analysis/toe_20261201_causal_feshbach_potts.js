function run(){
const I=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s},ok=(v,m)=>{if(!v)throw Error(m)};
function chain(L){let N=3**L,diag=new Float64Array(N),adj=I(2*L).map(()=>new Int32Array(N));for(let s=0;s<N;s++){let x=I(L).map(i=>Math.floor(s/3**i)%3);diag[s]=-x.reduce((z,v,i)=>z+(v===x[(i+1)%L]?2:-1),0);for(let i=0;i<L;i++)for(let j=1;j<=2;j++)adj[2*i+j-1][s]=s+((x[i]+j)%3-x[i])*3**i}
function apply(x){let y=new Float64Array(N);for(let i=0;i<N;i++){let v=diag[i]*x[i];for(let a of adj)v-=x[a[i]];y[i]=v}return y}
function project(v,charged){for(let i=0;i<N;i++)if(i%3===0){let j=globalShift[i],k=globalShift[j],m=(v[i]+v[j]+v[k])/3;if(charged){v[i]-=m;v[j]-=m;v[k]-=m}else v[i]=v[j]=v[k]=m}return v}
const globalShift=Int32Array.from(I(N).map(s=>I(L).reduce((a,j)=>a+((Math.floor(s/3**j)+1)%3)*3**j,0)));
function lanczos(seed,M,charged=false){project(seed,charged);let norm=Math.sqrt(dot(seed,seed)),q=Float64Array.from(seed,v=>v/norm),Q=[],a=[],b=[];for(let k=0;k<M;k++){Q.push(q);let v=project(apply(q),charged),d=dot(q,v);a.push(d);for(let i=0;i<N;i++)v[i]-=d*q[i]+(k?b[k-1]*Q[k-1][i]:0);for(let j=0;j<=k;j++){let p=dot(Q[j],v);for(let i=0;i<N;i++)v[i]-=p*Q[j][i]}project(v,charged);let t=Math.sqrt(dot(v,v));if(t<1e-8||k===M-1)break;b.push(t);q=Float64Array.from(v,x=>x/t)}return {Q,a,b,norm}}
function low(a,b){let lo=Math.min(...a.map((v,i)=>v-(b[i]||0)-(b[i-1]||0)))-1,hi=Math.min(...a);for(let k=0;k<70;k++){let e=(lo+hi)/2,p=a[0]-e,n=+(p<0);for(let i=1;i<a.length;i++){if(Math.abs(p)<1e-14)p=-1e-14;p=a[i]-e-b[i-1]**2/p;n+=+(p<0)}if(n)hi=e;else lo=e}let E=(lo+hi)/2,n=a.length,x=I(n).map(()=>1);for(let k=0;k<4;k++){let d=a.map(v=>v-E+1e-8),y=x.slice();for(let i=1;i<n;i++){let t=b[i-1]/d[i-1];d[i]-=t*b[i-1];y[i]-=t*y[i-1]}y[n-1]/=d[n-1];for(let i=n-2;i>=0;i--)y[i]=(y[i]-b[i]*y[i+1])/d[i];let norm=Math.sqrt(dot(y,y));x=y.map(v=>v/norm)}return {E,x}}
function vec(k,e){let y=new Float64Array(N);for(let j=0;j<e.x.length;j++)for(let i=0;i<N;i++)y[i]+=e.x[j]*k.Q[j][i];return y}
function residual(x,E){let y=apply(x);for(let i=0;i<N;i++)y[i]-=E*x[i];return Math.sqrt(dot(y,y))}
let g=lanczos(new Float64Array(N).fill(1),L<=6?60:90),eg=low(g.a,g.b),psi=vec(g,eg),res0=residual(psi,eg.E);ok(res0<1e-7,"ground residual "+res0);
let seed=Float64Array.from(psi,(v,i)=>v*(i%3===0?1:-.5)),v0=dot(seed,psi);for(let i=0;i<N;i++)seed[i]-=v0*psi[i];let k=lanczos(seed,L<=6?70:100,true),ex=low(k.a,k.b),res1=residual(vec(k,ex),ex.E);ok(res1<1e-6&&ex.E-eg.E>.1,"charged residual or gap "+res1);
function gf(zr,zi,depth){let r=0,i=0;for(let j=depth-1;j>=0;j--){let a=zr-k.a[j]-(j<depth-1?k.b[j]**2*r:0),b=zi-(j<depth-1?k.b[j]**2*i:0),den=a*a+b*b;r=a/den;i=-b/den}return [r,i]}
let z=ex.E,eta=.03,full=gf(z,eta,k.a.length),depths=[1,2,4,8,16,32,64].filter(d=>d<=k.a.length).map(d=>{let a=gf(z,eta,d),e=low(k.a.slice(0,d),k.b.slice(0,d-1));return {depth:d,pole:e.E-eg.E,resolvent_error:Math.hypot(a[0]-full[0],a[1]-full[1])}});
return {L,N,ground:eg.E,charge_gap:ex.E-eg.E,L_gap:L*(ex.E-eg.E),ground_residual:res0,charged_residual:res1,individual_ritz_weight:ex.x[0]**2,total_pole_weight_estimate:-1e-5*gf(ex.E,1e-5,k.a.length)[1],observable_total_pole_weight_estimate:-1e-5*k.norm**2*gf(ex.E,1e-5,k.a.length)[1],depths,full_resolvent:full,chain_diagonal:k.a.map(v=>v-eg.E),chain_offdiagonal:k.b}}
let rows=[4,6,8,10].map(chain);return {rows,z_fit:-Math.log(rows[3].charge_gap/rows[1].charge_gap)/Math.log(10/6),cft_Lgap:2*Math.PI*(3*Math.sqrt(3)/2)*(2/15)}
}
console.log(JSON.stringify(run(),null,2));
