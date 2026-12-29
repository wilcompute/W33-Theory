import assert from "node:assert/strict";
const pi=Math.PI;
function H(n,f=0){let d=1<<n,A=new Float64Array(d*d);for(let s=0;s<d;s++){let v=0;for(let i=0;i<n;i++){let zi=1-2*((s>>i)&1),zj=1-2*((s>>((i+1)%n))&1);v-=.4*zi*zj+.15*zi;A[s*d+(s^(1<<i))]=-1;}A[s*d+s]=v-f*(1-2*(s&1));}return A;}
function eig(A0){const d=Math.sqrt(A0.length),A=A0.slice(),V=new Float64Array(d*d);for(let i=0;i<d;i++)V[i*d+i]=1;
let max=Infinity,sweep;for(sweep=0;sweep<25;sweep++){max=0;let threshold=sweep<4?.001*.1**sweep:1e-13;for(let p=0;p<d;p++)for(let q=p+1;q<d;q++){let ap=A[p*d+q];max=Math.max(max,Math.abs(ap));if(Math.abs(ap)<threshold)continue;let app=A[p*d+p],aqq=A[q*d+q],tau=(aqq-app)/(2*ap),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;
A[p*d+p]=app-t*ap;A[q*d+q]=aqq+t*ap;A[p*d+q]=A[q*d+p]=0;
for(let k=0;k<d;k++){if(k!==p&&k!==q){let x=A[k*d+p],y=A[k*d+q];A[k*d+p]=A[p*d+k]=c*x-s*y;A[k*d+q]=A[q*d+k]=s*x+c*y;}let x=V[k*d+p],y=V[k*d+q];V[k*d+p]=c*x-s*y;V[k*d+q]=s*x+c*y;}}
if(max<1e-12)break;}assert(max<1e-10);
let perm=Array.from({length:d},(_,i)=>i).sort((i,j)=>A[i*d+i]-A[j*d+j]),e=perm.map(i=>A[i*d+i]),vec=perm.map(j=>Float64Array.from({length:d},(_,i)=>V[i*d+j]));
let resid=0,orth=0;for(let j=0;j<d;j++){let r2=0;for(let i=0;i<d;i++){let av=0;for(let k=0;k<d;k++)av+=A0[i*d+k]*vec[j][k];r2+=(av-e[j]*vec[j][i])**2;}resid=Math.max(resid,Math.sqrt(r2));for(let k=0;k<=j;k++){let a=0;for(let i=0;i<d;i++)a+=vec[j][i]*vec[k][i];orth=Math.max(orth,Math.abs(a-(j===k?1:0)));}}
assert(resid<1e-9&&orth<1e-9);return {e,vec,resid,orth};}
function spec(n,f,init){let {e,vec,resid,orth}=eig(H(n,f));let p=vec.map(v=>v.reduce((s,x,i)=>s+x*init.vec[0][i],0)**2),w=e.map(x=>x-init.e[0]),g=e.map(x=>x-e[0]);assert(Math.abs(p.reduce((s,x)=>s+x,0)-1)<1e-9);
let moment=k=>p.reduce((s,x,i)=>s+x*w[i]**k,0),mean=moment(1),varP=moment(2)-mean*mean,Q=mean-w[0],v=Math.abs(f),c=2*v;
assert(moment(2)<=v*v+1e-9);assert(moment(4)<=(c+v*v)**2+1e-9);
let m3=p.reduce((s,x,i)=>s+x*Math.abs(w[i])**3,0);assert(m3<=v*(c+v*v)+1e-9);
let gap0=init.e[1]-init.e[0],z=gap0-2*v,certificate=z>0?Math.max(0,1-varP/z**2):0;
assert(p[0]>=certificate-1e-9);return {n,f,p,w,g,Q,mean,varP,m2:moment(2),m3,m4:moment(4),gap0,gap1:e[1]-e[0],p0:p[0],certificate,resid,orth};}
function F(e,p,t,y=0,der=false){let x=0,z=0,u=0,v=0;for(let i=0;i<p.length;i++){if(p[i]===0)continue;let a=p[i]*Math.exp(-e[i]*y),C=Math.cos(e[i]*t),S=-Math.sin(e[i]*t);x+=a*C;z+=a*S;if(der){u+=e[i]*a*S;v-=e[i]*a*C;}}return [x,z,u,v];}
function roots(S){let e=S.g,p=S.p,ans=[];for(let t0=.15;t0<10;t0+=.28)for(let y0 of [.03,.12,.35,.8]){let t=t0,y=y0;for(let j=0;j<20;j++){let [x,z,u,v]=F(e,p,t,y,true),D=u*u+v*v;
if(x*x+z*z<1e-22){if(t>0&&y>1e-5&&!ans.some(a=>Math.hypot(t-a.t,y-a.y)<1e-5)){let r=Math.min(1e-4,y/4),M=p.reduce((s,a,i)=>s+a*e[i]**2*Math.exp(-e[i]*(y-r)),0),margin=r*Math.sqrt(D)-Math.hypot(x,z)-r*r*M/2;if(margin>1e-8)ans.push({t,y,r,margin,pairLower:4*(y-r)/((t+r)**2+(y+r)**2)});}break;}
if(D<1e-18)break;let dt=(x*u+z*v)/D,dy=(z*u-x*v)/D;t-=dt;y+=dy;if(t<0||t>12||y<-.1||y>3||Math.abs(dt)>4||Math.abs(dy)>4)break;}}
ans.sort((a,b)=>a.t-b.t);return ans;}
function phaseFilter(S){let {w,p,f,mean,p0,Q}=S,v=Math.abs(f),c=2*v,eps=.001,eta=.0001,promise=Math.min(.2,p0*.8),B=4*v/Math.sqrt(promise),maxE=v+1,d=.95*pi/(B+maxE),N=512,err=eps+eta*v,alias=v*v/(B*B),resolution=2/d*Math.asin(2/(N*Math.sqrt(promise))),h=Math.min(resolution/32,.01);
assert(err+alias<promise/4);assert(promise*(1-(N*d*h)**2/8)-err>promise/2);
let samples=[];for(let n=0;n<N;n++){let jitter=n?eta*Math.sin(1.371*n):0,[x,y]=F(w,p,n*d+jitter);samples.push([x+(n?eps*Math.cos(1.37*n):0),y+(n?eps*Math.sin(1.37*n):0)]);}
let response=E=>{let r=samples[0][0]/N;for(let n=1;n<N;n++)r+=2*(N-n)/(N*N)*(samples[n][0]*Math.cos(n*d*E)-samples[n][1]*Math.sin(n*d*E));return r;};
let ell=-maxE;while(ell<=maxE&&response(ell)<promise/2)ell+=h;assert(ell<maxE);
let ground=[ell-h,ell+resolution];assert(w[0]>=ground[0]-1e-9&&w[0]<=ground[1]+1e-9);
let t=Math.min(.2,Math.pow(3*err/(v*(c+v*v)),1/3)),[x,y]=F(w,p,t+eta*Math.sin(.42)),mu=-(y+eps*Math.sin(1.57))/t,muerr=v*(c+v*v)*t*t/6+err/t;
let q=[mu-muerr-ground[1],mu+muerr-ground[0]];assert(Q>=q[0]-1e-9&&Q<=q[1]+1e-9);
return {pPromise:promise,eps,eta,v,B,bandTail:alias,actualBandTail:p.reduce((s,a,i)=>s+(Math.abs(w[i])>B?a:0),0),d,N,resolution,ground,actualGround:w[0],mu,muerr,q,actualQ:Q,earliestCrossing:ell};}
function integrate(S,T=80,N=8000){let s=S.varP/2;for(let i=1;i<=N;i++){let t=T*i/N,[x,y]=F(S.g,S.p,t);s+=(i===N?1:i%2?4:2)*(-Math.log(Math.hypot(x,y))/t**2);}return 2/pi*T/(3*N)*s;}
let out=[];for(let n of [4,6,8]){let init=eig(H(n));for(let f of n===8?[.2,-4]:[.2,.46,-1,-2,-4]){let S=spec(n,f,init),r=S.p0<.5?roots(S):[],lower=r.reduce((s,a)=>s+a.pairLower,0);assert(lower<=S.Q+1e-8);let phase=phaseFilter(S),I=integrate(S);
out.push({...S,p:undefined,w:undefined,g:undefined,roots:r,defectLower:lower,I_truncated:I,phase});}}
console.log(JSON.stringify(out,null,2));
