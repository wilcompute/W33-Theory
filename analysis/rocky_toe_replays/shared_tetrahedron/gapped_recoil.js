// node fcc_stueckelberg.js
const N=4, Dirs=[[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]];
const M=5, C=.8, e2=.4, gamma=.3, kap=.25, mass2=1, quartic=3;
const x=[];for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++)if(!( (i+j+k)%2 ))x.push([i,j,k]);
const ID=new Map(x.map((v,i)=>[v.join(),i])), n=x.length, m=6*n;
const sh=(p,a,s)=>ID.get(x[p].map((v,i)=>(v+s*Dirs[a][i]+N)%N).join());
const plus=x.map((_,p)=>Dirs.map((_,a)=>sh(p,a,1))), minus=x.map((_,p)=>Dirs.map((_,a)=>sh(p,a,-1)));
const dot=(u,v)=>u.reduce((s,a,i)=>s+a*v[i],0), sum=u=>u.reduce((s,a)=>s+a,0);
const lap=(v,p)=>Dirs.reduce((s,_,a)=>s+2*v[p]-v[plus[p][a]]-v[minus[p][a]],0);
const D=(v,p,i)=>kap/2*Dirs.reduce((s,a,j)=>s+a[i]*(v[plus[p][j]]-v[minus[p][j]]),0);
const star=(F,p)=>Dirs.reduce((s,_,a)=>s+F[a*n+minus[p][a]]-F[a*n+p],0);
const bs=2*n, ps=bs+3*m, len=ps+3*m;
const split=s=>[s.slice(0,n),s.slice(n,2*n),[0,1,2].map(i=>s.slice(bs+i*m,bs+(i+1)*m)),[0,1,2].map(i=>s.slice(ps+i*m,ps+(i+1)*m))];
function parts(s){
 const [phi,pi,B,Pi]=split(s), dp=[0,1,2].map(i=>phi.map((_,p)=>D(phi,p,i)));
 const Q=dp.map(v=>v.map((z,p)=>-pi[p]*z)), X=Pi.map(v=>phi.map((_,p)=>star(v,p)));
 const R=X.map((v,i)=>v.map((z,p)=>-z-Q[i][p])), V=R.map(v=>v.map(z=>z/M));
 return {phi,pi,B,Pi,dp,Q,X,R,V};
}
function rhs(s){
 const {phi,pi,B,Pi,dp,Q,X,R,V}=parts(s), dz=new Float64Array(len);
 const mult=V.map(v=>v.map((z,p)=>z*pi[p]));
 for(let p=0;p<n;p++){
  dz[p]=pi[p]+dp.reduce((z,v,i)=>z+v[p]*V[i][p],0);
  dz[n+p]=-mass2*phi[p]-kap*lap(phi,p)-quartic*phi[p]**3/6+mult.reduce((z,v,i)=>z+D(v,p,i),0);
 }
 for(let i=0;i<3;i++){
  const S=phi.map((_,p)=>star(B[i],p));
  for(let a=0;a<6;a++){
   const L=B[i].slice(a*n,(a+1)*n);
   for(let p=0;p<n;p++){
    const z=a*n+p, j=plus[p][a], curl2=lap(L,p)-(S[j]-S[p]);
    dz[bs+i*m+z]=e2*Pi[i][z]-V[i][j]+V[i][p];
    dz[ps+i*m+z]=-C*B[i][z]-gamma*curl2;
   }
  }
 }
 return dz;
}
function obs(s){
 const {phi,pi,B,Pi,dp,Q,X,R,V}=parts(s);
 let energy=0;
 for(let p=0;p<n;p++){
  energy+=(pi[p]**2+mass2*phi[p]**2)/2+quartic*phi[p]**4/24+M/2*V.reduce((z,v)=>z+v[p]**2,0);
  for(let a=0;a<6;a++)energy+=kap/2*(phi[plus[p][a]]-phi[p])**2;
 }
 for(let i=0;i<3;i++){
  for(let a=0;a<6;a++)for(let p=0;p<n;p++){
   const z=a*n+p;
   energy+=e2*Pi[i][z]**2/2+C*B[i][z]**2/2;
   for(let b=a+1;b<6;b++){
    const curl=B[i][b*n+plus[p][a]]-B[i][b*n+p]-B[i][a*n+plus[p][b]]+B[i][a*n+p];
    energy+=gamma*curl**2/2;
   }
  }
 }
 let ward=0;
 const [, , , derivPi]=split(rhs(s));
 for(let i=0;i<3;i++)for(let p=0;p<n;p++)ward=Math.max(ward,Math.abs(star(derivPi[i],p)+C*star(B[i],p)));
 return {energy,ward,Q:Q.map(sum),R:R.map(sum),P:X.map(v=>-sum(v))};
}
const add=(x,y,d)=>x.map((v,i)=>v+d*y[i]);
function integrate(dt){
 let s=new Float64Array(len), moms=[[1,0,1],[0,1,0],[0,1,1],[1,0,0]];
 for(let p=0;p<n;p++)for(let i=0;i<4;i++){
  const k=moms[i].map(z=>Math.PI*z/2), th=dot(x[p],k)+[.21,.51,-.31,.91][i], amp=[.31,.24,.29,.18][i];
  const en=Math.sqrt(mass2+2*kap*Dirs.reduce((z,a)=>z+1-Math.cos(dot(k,a)),0));
  s[p]+=amp*Math.cos(th);s[n+p]+=amp*en*Math.sin(th);
 }
 for(let i=0;i<3*m;i++){s[bs+i]=.025*Math.sin(.9*i);s[ps+i]=.02*Math.cos(.3*i);}
 let pre=obs(s), err={energy:0,Ward:0,P:0};
 for(let j=0;j<3/dt;j++){
  const a=rhs(s),b=rhs(add(s,a,dt/2)),c=rhs(add(s,b,dt/2)),d=rhs(add(s,c,dt));
  s=s.map((z,i)=>z+dt/6*(a[i]+2*b[i]+2*c[i]+d[i]));
  const o=obs(s);err.energy=Math.max(err.energy,Math.abs(o.energy-pre.energy));err.Ward=Math.max(err.Ward,o.ward);err.P=Math.max(err.P,...o.P.map(Math.abs));
 }
 const o=obs(s);return {sites:n,dt,err,DQ:o.Q.map((v,i)=>v-pre.Q[i]),DR:o.R.map((v,i)=>v-pre.R[i])};
}
function spec(k,w){
 const l=2*Dirs.reduce((s,a)=>s+1-Math.cos(dot(a,k)),0);
 const L=C*(e2+l/M),T=e2*(C+gamma*l);
 const P=C*l/(M*(L-w*w)),R=P-1;
 // For X=d†Pi=-P, d†B= -i*w*P/C from dot P=C d†B.
 return {k,w,lambda:l,longitudinalGap:Math.sqrt(L),transverseGap:Math.sqrt(T),P,R,contactFreeR:P};
}
console.log(JSON.stringify({recoil:[integrate(.02),integrate(.01)],modes:[spec([0,0,0],.1),spec([0,0,.003],.003),spec([.003/Math.sqrt(3),.003/Math.sqrt(3),.003/Math.sqrt(3)],.003),spec([.25,.31,-.18],.15)]},null,2));

