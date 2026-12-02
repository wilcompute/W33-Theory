const N=6, a=[[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]];
const M=5, C=.8, kap=.25, m2=1, lam=3;
const ns=[];for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++)if((i+j+k)%2===0)ns.push([i,j,k]);
const id=new Map(ns.map((r,i)=>[r.join(),i])), m=ns.length, off=[0,m,2*m,5*m];
const nb=ns.map(r=>a.map(v=>[1,-1].map(s=>id.get(r.map((x,i)=>(x+s*v[i]+N)%N).join()))));
const dot=(x,y)=>x.reduce((s,z,i)=>s+z*y[i],0);
const D=(x,n,i)=>kap/2*a.reduce((s,v,b)=>s+v[i]*(x[nb[n][b][0]]-x[nb[n][b][1]]),0);
const Lap=(x,n)=>nb[n].reduce((s,[p,q])=>s+2*x[n]-x[p]-x[q],0);
const vec=(x,j)=>x.slice(off[j],off[j]+m*(j<2?1:3));
const add=(x,y,f)=>Float64Array.from(x,(v,i)=>v+f*y[i]);
function observ(s){
 const phi=vec(s,0),pi=vec(s,1),uAll=vec(s,2),PAll=vec(s,3);
 const u=[0,1,2].map(i=>uAll.slice(m*i,m*(i+1)));
 const P=[0,1,2].map(i=>PAll.slice(m*i,m*(i+1)));
 const Dp=[0,1,2].map(i=>phi.map((_,n)=>D(phi,n,i)));
 const Q=Dp.map(d=>d.map((v,n)=>-pi[n]*v));
 const v=P.map((p,i)=>p.map((x,n)=>(x-Q[i][n])/M));
 return {phi,pi,u,P,Q,v,Dp};
}
function diff(s,freeze=false){
 const {phi,pi,u,P,Q,v,Dp}=observ(s), f=new Float64Array(s.length);
 const pv=v.map(x=>x.map((z,n)=>z*pi[n]));
 for(let n=0;n<m;n++){
  f[n]=pi[n]+(freeze?0:dot(v.map(x=>x[n]),Dp.map(x=>x[n])));
  f[m+n]=-m2*phi[n]-kap*Lap(phi,n)-lam*phi[n]**3/6+(freeze?0:pv.reduce((t,x,i)=>t+D(x,n,i),0));
  if(!freeze)for(let i=0;i<3;i++){f[2*m+i*m+n]=v[i][n];f[5*m+i*m+n]=-C*Lap(u[i],n);}
 }
 return f;
}
const sum=x=>x.reduce((p,q)=>p+q,0);
function trace(s,freeze=false){
 const o=observ(s);let H=0;
 for(let n=0;n<m;n++){
 const {phi,pi,u,P,Q,v}=o;
 H+=.5*(pi[n]**2+m2*phi[n]**2)+lam*phi[n]**4/24+ (freeze?0:M/2*sum(v.map(x=>x[n]**2)));
 for(const [j] of nb[n])H+=kap/2*(phi[j]-phi[n])**2+C/2*sum(u.map(x=>(x[j]-x[n])**2));
 }return {H,P:o.P.map(sum),Q:o.Q.map(sum),R:o.v.map(x=>freeze?0:M*sum(x))};
}
function run(dt,freeze=false){
 let s=new Float64Array(8*m), p0=Math.PI/3, Qs=[[1,0,1],[0,1,0],[0,1,1],[1,0,0]], amps=[.35,.3,.25,.21], phases=[.21,.51,-.31,.91];
 for(let n=0;n<m;n++)for(let j=0;j<4;j++){
  const k=Qs[j].map(z=>p0*z), th=dot(ns[n],k)+phases[j], E=Math.sqrt(m2+2*kap*a.reduce((t,v)=>t+1-Math.cos(dot(v,k)),0));
  s[n]+=amps[j]*Math.cos(th);s[m+n]+=amps[j]*E*Math.sin(th);
 }
 // Start with mechanics at rest: its initial canonical momentum is Q.
 const ini=observ(s);for(let i=0;i<3;i++)for(let n=0;n<m;n++)s[5*m+i*m+n]=ini.Q[i][n];
 const tr0=trace(s,freeze);let maxP=0,maxH=0,maxQ=0;
 for(let i=0;i<Math.round(6/dt);i++){
  const k1=diff(s,freeze),k2=diff(add(s,k1,dt/2),freeze),k3=diff(add(s,k2,dt/2),freeze),k4=diff(add(s,k3,dt),freeze);
  s=Float64Array.from(s,(x,i)=>x+dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]));
  const z=trace(s,freeze);maxP=Math.max(maxP,...z.P.map((x,i)=>Math.abs(x-tr0.P[i])));maxH=Math.max(maxH,Math.abs(z.H-tr0.H));
  maxQ=Math.max(maxQ,...z.Q.map((x,i)=>Math.abs(x-tr0.Q[i])));
 }
 const z=trace(s,freeze);
 return {m,dt,freeze,maxP,maxH,maxQ,dQ:z.Q.map((x,i)=>x-tr0.Q[i]),dR:z.R.map((x,i)=>x-tr0.R[i])};
}
function response(k,omega){
 const L=2*a.reduce((s,v)=>s+1-Math.cos(dot(k,v)),0), omega2=C/M*L;
 const R=-(omega**2)/(omega**2-omega2), U=-(omega)/(M*(omega**2-omega2)); // u=i U Q
 return {k,Omega:Math.sqrt(omega2),R,cont:-omega*(1+R)+C*L*U};
}
console.log([run(.01),run(.005),run(.01,true)]);console.log([response([0,0,0],.4),response([0,0,.003],.003),response([.003,0,0],.003),response([.003/Math.sqrt(3),.003/Math.sqrt(3),.003/Math.sqrt(3)],.003)]);

// Central-force alternative: main nearest central springs and added axial length-2 bonds.
function solve3(A,b){
 const X=A.map((r,i)=>[...r,b[i]]);
 for(let i=0;i<3;i++){
  let p=i;for(let j=i+1;j<3;j++)if(Math.abs(X[j][i])>Math.abs(X[p][i]))p=j;
  [X[p],X[i]]=[X[i],X[p]];const v=X[i][i];X[i]=X[i].map(x=>x/v);
  for(let j=0;j<3;j++)if(i!==j){const f=X[j][i];X[j]=X[j].map((x,k)=>x-f*X[i][k]);}
 }
 return X.map(x=>x[3]);
}
function central(k,src,withAx){
 const d=k.map(x=>.003*x/Math.hypot(...k)), w=.003;
 const bonds=[...a.map(e=>[e,C]), ...(withAx?[[[2,0,0],C/4],[[0,2,0],C/4],[[0,0,2],C/4]]:[])];
 const K=[0,1,2].map(i=>[0,1,2].map(j=>bonds.reduce((s,[e,c])=>s+2*c*(1-Math.cos(dot(d,e)))*e[i]*e[j]/dot(e,e),0)));
 const U=solve3(K.map((r,i)=>r.map((x,j)=>x-(i===j?M*w*w:0))),src.map(x=>w*x)); // u=i U
 const R=U.map(x=>M*w*x);
 return {k,src,withAx,RoverQ:dot(R,src)/dot(src,src),cont:Math.max(...K.map((r,i)=>Math.abs(dot(r,U)-w*(R[i]+src[i]))))};
}
console.log([false,true].flatMap(t=>[[[0,0,1],[1,-1,0]],[[1,1,1],[1,-1,0]],[[1,1,1],[1,1,1]]].map(([k,q])=>central(k,q,t))));

