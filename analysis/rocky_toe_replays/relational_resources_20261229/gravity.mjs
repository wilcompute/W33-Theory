// Material rods, finite scalar spatial Lie closure, reciprocal Gaussian network holonomy.
// Node gravity.mjs; deterministic dependency-free.
const assert=(p,m)=>{if(!p)throw Error(m)};
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a)),sc=(a,s)=>a.map(x=>s*x),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]);
const I=n=>Array.from({length:n*n},(_,i)=>+(i%n===Math.floor(i/n)));
const T=(a,n=3)=>Array.from({length:n*n},(_,i)=>a[(i%n)*n+Math.floor(i/n)]);
const mul=(a,b,n=3)=>{const c=Array(n*n).fill(0);for(let i=0;i<n;i++)for(let k=0;k<n;k++){const m=a[i*n+k];for(let j=0;j<n;j++)c[i*n+j]+=m*b[k*n+j]}return c};
const mv=(a,b,n=3)=>Array.from({length:n},(_,i)=>dot(a.slice(i*n,(i+1)*n),b));
const tr=(a,n=3)=>Array.from({length:n},(_,i)=>a[i*n+i]).reduce((s,x)=>s+x,0);
const outer=(a,b)=>a.flatMap(x=>b.map(y=>x*y)),sym=a=>sc(add(a,T(a)),.5),congr=(L,A)=>mul(mul(L,A),T(L)),sand=(L,A)=>mul(mul(L,A),L);
function eigh(A,n=3){A=A.slice();const U=I(n);for(let it=0;it<100*n*n;it++){
 let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i*n+j])>m){m=Math.abs(A[i*n+j]);p=i;q=j}
 if(m<1e-13)return {v:Array.from({length:n},(_,i)=>A[i*n+i]),U};
 const th=.5*Math.atan2(2*A[p*n+q],A[q*n+q]-A[p*n+p]),c=Math.cos(th),s=Math.sin(th),x=A[p*n+p],y=A[q*n+q],z=A[p*n+q];
 for(let i=0;i<n;i++){if(i!==p&&i!==q){let a=A[i*n+p],b=A[i*n+q];A[i*n+p]=A[p*n+i]=c*a-s*b;A[i*n+q]=A[q*n+i]=s*a+c*b}
 let a=U[i*n+p],b=U[i*n+q];U[i*n+p]=c*a-s*b;U[i*n+q]=s*a+c*b}
 A[p*n+p]=c*c*x+s*s*y-2*c*s*z;A[q*n+q]=s*s*x+c*c*y+2*c*s*z;A[p*n+q]=A[q*n+p]=0;
 }throw Error("eigh");}
function fn(A,f,n=3){const {v,U}=eigh(A,n);return mul(U.map((x,i)=>x*f(v[i%n])),T(U,n),n)}
const det=A=>A[0]*(A[4]*A[8]-A[5]*A[7])-A[1]*(A[3]*A[8]-A[5]*A[6])+A[2]*(A[3]*A[7]-A[4]*A[6]);
const invL=A=>[A[4]*A[8]-A[5]*A[7],A[2]*A[7]-A[1]*A[8],A[1]*A[5]-A[2]*A[4],A[5]*A[6]-A[3]*A[8],A[0]*A[8]-A[2]*A[6],A[2]*A[3]-A[0]*A[5],A[3]*A[7]-A[4]*A[6],A[1]*A[6]-A[0]*A[7],A[0]*A[4]-A[1]*A[3]].map(x=>x/det(A));
const SQ=A=>fn(A,Math.sqrt),IS=A=>fn(A,x=>1/Math.sqrt(x)),inv=A=>invL(A);
function balance(X,P){return sand(IS(X),SQ(sand(SQ(X),P)))}
let seed=20261229;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
const randomMat=(s=1)=>Array.from({length:9},()=>s*(2*rnd()-1)),randomVec=()=>randomMat().slice(0,3),randL=()=>add(I(3),randomMat(.2)),randSPD=()=>fn(sym(randomMat(.8)),Math.exp);
let rodOneFormErr=0,rodGaugeErr=0,rodMatterErr=0,rodGaussErr=0,linkOneFormErr=0,linkGaugeErr=0,kineticErr=0;
for(let z=0;z<200;z++){
 const E=randL(),q=randSPD(),qi=inv(q),G=congr(E,qi),Pi=sym(randomMat()),PE=randomMat(),dE=randomMat(),dq=sym(randomMat()),Ei=inv(E),dG=sub(add(mul(mul(dE,qi),T(E)),mul(mul(E,qi),T(dE))),congr(E,sand(qi,dq)));
 const pq=sc(sand(qi,mul(mul(T(E),Pi),E)),-1),TE0=add(T(PE),sc(mul(mul(qi,T(E)),Pi),2));
 let TE=TE0.slice(),old=dot(Pi,dG)+dot(PE,dE),actual=dot(pq,dq),sumPX=Array(9).fill(0);
 for(let k=0;k<3;k++){
  const xi=randomVec(),pi=randomVec(),dxi=randomVec(),x=mv(T(Ei),xi),p=mv(E,pi),dx=sub(mv(T(Ei),dxi),mv(T(Ei),mv(T(dE),x)));
  old+=dot(p,dx);actual+=dot(pi,dxi);TE=sub(TE,mul(outer(pi,xi),Ei));
  sumPX=add(sumPX,outer(p,x));
  rodMatterErr=Math.max(rodMatterErr,Math.abs(dot(p,mv(inv(G),p))+dot(x,mv(G,x)) -dot(pi,mv(q,pi))-dot(xi,mv(qi,xi))));
 }
 actual+=tr(mul(TE,dE));rodOneFormErr=Math.max(rodOneFormErr,Math.abs(old-actual));
 const A=randL(),Ep=mul(A,E),Gp=congr(A,G);
 rodGaugeErr=Math.max(rodGaugeErr,norm(sub(mul(mul(T(Ep),inv(Gp)),Ep),q)));
 const J=add(sub(sc(mul(G,Pi),2),sumPX),mul(E,T(PE)));
 rodGaussErr=Math.max(rodGaussErr,norm(sub(J,mul(E,TE))));
 // Choose rod momentum to set gauge momentum (Gauss) identically zero.
 const PEzero=T(sub(T(PE),TE)),Jzero=add(sub(sc(mul(G,Pi),2),sumPX),mul(E,T(PEzero)));
 rodGaussErr=Math.max(rodGaussErr,norm(Jzero));
 // Canonical independent links after material gauge quotient.
 const F=randL(),dF=randomMat(),Lmat=randL(),dLm=randomMat(),L=mul(mul(E,Lmat),inv(F)),R=randomMat();
 const dL=sub(add(mul(mul(dE,Lmat),inv(F)),mul(mul(E,dLm),inv(F))),mul(mul(L,dF),inv(F)));
 const Rmat=mul(mul(T(E),R),T(inv(F))),TElink=mul(mul(Lmat,inv(F)),T(R)),TFlink=sc(mul(mul(inv(F),T(R)),L),-1);
 linkOneFormErr=Math.max(linkOneFormErr,Math.abs(dot(R,dL)-dot(Rmat,dLm)-tr(mul(TElink,dE))-tr(mul(TFlink,dF))));
 const B=randL(),Lp=mul(mul(A,L),inv(B)),Fp=mul(B,F);
 linkGaugeErr=Math.max(linkGaugeErr,norm(sub(mul(mul(inv(Ep),Lp),Fp),Lmat)));
 const a=.2+rnd(),b=.2+rnd(),S=sym(randomMat()),U=sc(S,-b/(b+4*a)),V=sc(S,2*a/(b+4*a)),eff=a*b/(b+4*a);
 kineticErr=Math.max(kineticErr,norm(sub(sub(sc(V,2),U),S)),Math.abs(a*dot(U,U)+b*dot(V,V)-eff*dot(S,S)));
}
assert(Math.max(rodOneFormErr,rodGaugeErr,rodMatterErr,rodGaussErr,linkOneFormErr,linkGaugeErr,kineticErr)<1e-10,"rod cotangent identities");
// Exact open-chain edge shifts and spatial closure.
const comm=(A,B,n)=>sub(mul(A,B,n),mul(B,A,n)),e=(n,i)=>Array.from({length:n},(_,j)=>+(j===i));
const exact=(a,b)=>a.every((x,i)=>x===b[i]);
let closureChecks=0,lapseChecks=0;const spatial=[];
for(let n=3;n<=20;n++){
 const m=n-1,u=Array.from({length:m},(_,i)=>add(e(n,i),e(n,i+1))),v=Array.from({length:m},(_,i)=>sub(e(n,i+1),e(n,i)));
 const gens=u.map((w,i)=>outer(w,v[i])),Omega=Array.from({length:m*m},(_,z)=>dot(v[Math.floor(z/m)],u[z%m]));
 assert(exact(T(Omega,m),sc(Omega,-1)),"skew Ω");
 for(let i=0;i<m;i++){
  let C=gens[i];for(let j=i+1;j<m;j++){
   C=comm(C,gens[j],n);assert(exact(C,add(outer(u[i],v[j]),outer(u[j],v[i]))),"nested nonlocal shift");closureChecks++;
  }
 }
 // H[N] with half p², edge average of N, half difference².
 for(let trial=0;trial<30;trial++){
  const ints=()=>Array.from({length:n},()=>Math.floor(rnd()*7)-3),N=ints(),M=ints(),p=ints(),x=ints();
  const grad=(N)=>{const g=Array(n).fill(0);for(let i=0;i<m;i++){const f=(N[i]+N[i+1])*(x[i+1]-x[i]);g[i]-=f;g[i+1]+=f}return g}; // twice coordinate gradient
  const actual=dot(grad(N),M.map((q,i)=>q*p[i]))-dot(grad(M),N.map((q,i)=>q*p[i]));
  let expected=0;for(let i=0;i<m;i++)expected+=(N[i]*M[i+1]-M[i]*N[i+1])*(p[i]+p[i+1])*(x[i+1]-x[i]);
  assert(actual===expected,"exact lattice scalar lapse bracket");lapseChecks++;
 }
 spatial.push({n,m,lieDimension:m*(m+1)/2,spIsomorphism:m%2===0,longestEndpointSeparation:n-1});
}
// Finite-field reduction at five nodes, generated transvections on m=4 coordinates.
const mod=x=>(x%3+3)%3,n=5,m=4;
const us=Array.from({length:m},(_,i)=>add(e(n,i),e(n,i+1))),vs=Array.from({length:m},(_,i)=>sub(e(n,i+1),e(n,i))),Omega=Array.from({length:m*m},(_,z)=>mod(dot(vs[Math.floor(z/m)],us[z%m])));
const gs=Array.from({length:m},(_,i)=>{const a=I(m);for(let j=0;j<m;j++)a[i*m+j]=mod(a[i*m+j]+Omega[i*m+j]);return a});
for(const g of gs)assert(exact(mul(mul(T(g,m),Omega,m),g,m).map(mod),Omega),"finite symplectic transvection");
const key=a=>{let s=0,p=1;for(const x of a){s+=x*p;p*=3}return s};
const seen=new Set([key(I(m))]),queue=[I(m)];
// Left multiplication by a transvection changes one row only.
for(let h=0;h<queue.length;h++)for(let i=0;i<m;i++){
 const g=queue[h],a=g.slice();for(let k=0;k<m;k++){let z=g[i*m+k];for(let j=0;j<m;j++)z+=Omega[i*m+j]*g[j*m+k];a[i*m+k]=mod(z)}
 const id=key(a);if(!seen.has(id)){seen.add(id);queue.push(a)}
}
assert(queue.length===51840,"full Sp(4,3) generation");
const projective=x=>{const y=x.map(mod),k=y.find(z=>z!==0);assert(k!==undefined,"zero projective");return y.map(z=>mod(k*z))};
const rays=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){const x=[a,b,c,d];if(x.some(Boolean)&&x.find(Boolean)===1)rays.push(x)}
assert(rays.length===40,"40 rays");
const raySet=new Set(queue.map(g=>key(projective(mv(g,[1,0,0,0],4)))));
assert(raySet.size===40,"transitive points");
const lines=new Set();for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){
 const x=rays[i],y=rays[j];if(mod(dot(x,mv(Omega,y,4)))!==0)continue;
 const line=new Set([key(x),key(y),key(projective(add(x,y))),key(projective(sub(x,y)))]);assert(line.size===4,"projective line");lines.add([...line].sort((a,b)=>a-b).join(","));
}
assert(lines.size===40,"W33 line count");
const incidence=rays.map(x=>[...lines].filter(l=>l.split(",").map(Number).includes(key(x))).length);
assert(incidence.every(x=>x===4),"GQ incidence");
const adjacent=(x,y)=>!exact(x,y)&&mod(dot(x,mv(Omega,y,4)))===0;
let srgChecks=0;
for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){
 const count=rays.filter(z=>adjacent(z,rays[i])&&adjacent(z,rays[j])).length;
 assert(count===(adjacent(rays[i],rays[j])?2:4),"W33 exact SRG");
 srgChecks++;
}
const stdBasis=[1,1,0,0,0,0,1,0,0,1,0,0,0,0,0,1]; // columns e1,e3+e1,e2,e4
const standard=[0,0,1,0,0,0,0,1,2,0,0,0,0,2,0,0];
assert(exact(mul(mul(T(stdBasis,4),Omega,4),stdBasis,4).map(mod),standard),"explicit symplectic basis");
// Gaussian actual triangle with only positive symmetric material edge blocks.
const diag=(a,b,c)=>[a,0,0,0,b,0,0,0,c],S0=diag(2,1,1),S1=[1,.4,0,.4,1,0,0,0,1],S1c=diag(1.4,1,1);
const buildA=(commuting=false)=>{const blocks=[[Array(9).fill(0),S0,I(3)],[S0,Array(9).fill(0),commuting?S1c:S1],[I(3),commuting?S1c:S1,Array(9).fill(0)]];return Array.from({length:81},(_,z)=>blocks[Math.floor(z/27)][Math.floor((z%9)/3)][3*(Math.floor(z/9)%3)+z%3])};
const block=(A,i,j)=>Array.from({length:9},(_,z)=>A[(3*i+Math.floor(z/3))*9+3*j+z%3]);
const blocksDiag=L=>Array.from({length:81},(_,z)=>Math.floor(z/27)===Math.floor((z%9)/3)?L[Math.floor(z/27)][3*(Math.floor(z/9)%3)+z%3]:0);
function observe(X,P){
 const G=[0,1,2].map(i=>balance(block(X,i,i),block(P,i,i)));
 const Rs=[[0,1],[1,2],[2,0]].map(([i,j])=>{const Z=mul(mul(IS(G[i]),block(P,i,j)),IS(G[j]));return mul(Z,IS(mul(T(Z),Z)))});
 const proper=Rs.every(r=>det(r)>0);
 const loop=mul(mul(Rs[0],Rs[1]),Rs[2]),angle=Math.atan2((loop[3]-loop[1])/2,(tr(loop)-1)/2);
 return {angle:det(loop)>0?angle:null,loopDet:det(loop),proper,trace:tr(loop),metricDeviation:Math.max(...G.map(g=>norm(sub(g,I(3)))))};
}
const optical=[];
for(const commuting of [false,true])for(const eps of [.001,.003,.01,.03,.08])for(const t of [.3,.7,1.1,Math.PI/2]){
 const K=add(I(9),sc(buildA(commuting),eps)),minK=Math.min(...eigh(K,9).v);assert(minK>0,"positive oscillator stiffness");
 const X=fn(K,k=>.5*(1+(1/k-1)*Math.sin(Math.sqrt(k)*t)**2),9),P=fn(K,k=>.5*(1+(k-1)*Math.sin(Math.sqrt(k)*t)**2),9),C=fn(K,k=>.5*(1/Math.sqrt(k)-Math.sqrt(k))*Math.cos(Math.sqrt(k)*t)*Math.sin(Math.sqrt(k)*t),9);
 const covErr=norm(sub(sub(mul(X,P,9),mul(C,C,9)),sc(I(9),.25))),obs=observe(X,P),pred=commuting?0:.2*t/Math.tan(t);
 assert(obs.proper,"proper early-time links");if(commuting)assert(Math.abs(obs.angle)<1e-9,"commuting holonomy control");
 if(eps===.001)assert(Math.abs(obs.angle/eps-pred)<.001,"holonomy expansion coefficient");
 assert(covErr<1e-10&&Math.abs(.5*tr(add(P,mul(K,X,9)),9)-4.5)<1e-10,"Gaussian unitary");
 optical.push({commuting,eps,t,angle:obs.angle,coefficient:obs.angle/eps,pred,metricDeviation:obs.metricDeviation,covErr,oddPhaseNorm:norm(C)});
}
// Nonlinear reciprocal metric+Gaussian Hamiltonian in material gauge, q_i SPD and canonical pi_i.
function derivative(Z,eps,rigid=false,I_m=1){
 const qs=Z.slice(0,27).map(x=>x),ps=Z.slice(27,54),X=Z.slice(54,135),P=Z.slice(135,216),C=Z.slice(216),Q=[0,1,2].map(i=>qs.slice(9*i,9*i+9)),Pi=[0,1,2].map(i=>ps.slice(9*i,9*i+9)),Qi=Q.map(inv),Tm=blocksDiag(Q),K=add(blocksDiag(Qi),sc(buildA(false),eps));
 const dQ=[],dPi=[];
 for(let i=0;i<3;i++){
  dQ.push(...(rigid?Array(9).fill(0):sc(sand(Q[i],Pi[i]),1/I_m)));
  dPi.push(...(rigid?Array(9).fill(0):add(sc(sand(Pi[i],Q[i]),-1/I_m),sc(sub(block(P,i,i),sand(Qi[i],block(X,i,i))),-.5))));
 }
 return [...dQ,...dPi,...add(mul(Tm,T(C,9),9),mul(C,Tm,9)),...sc(add(mul(K,C,9),mul(T(C,9),K,9)),-1),...sub(mul(Tm,P,9),mul(X,K,9))];
}
function step(Z,dt,e,rigid){const a=derivative(Z,e,rigid),b=derivative(add(Z,sc(a,dt/2)),e,rigid),c=derivative(add(Z,sc(b,dt/2)),e,rigid),d=derivative(add(Z,sc(c,dt)),e,rigid);return add(Z,sc(add(add(a,sc(b,2)),add(sc(c,2),d)),dt/6))}
function totalEnergy(Z,e){
 const Q=[0,1,2].map(i=>Z.slice(9*i,9*i+9)),Pi=[0,1,2].map(i=>Z.slice(27+9*i,36+9*i)),X=Z.slice(54,135),P=Z.slice(135,216),K=add(blocksDiag(Q.map(inv)),sc(buildA(false),e));
 return Q.reduce((s,q,i)=>{const v=mul(q,Pi[i]);return s+.5*tr(mul(v,v))},0)+.5*tr(add(mul(blocksDiag(Q),P,9),mul(K,X,9)),9);
}
const dynamic=[];
for(const eps of [.03,.08])for(const rigid of [true,false]){
 let Z=[...I(3),...I(3),...I(3),...Array(27).fill(0),...sc(I(9),.5),...sc(I(9),.5),...Array(81).fill(0)],dt=.005,E=totalEnergy(Z,eps),er=0,pr=0;
 for(let i=1;i<=1200;i++){
 Z=step(Z,dt,eps,rigid);er=Math.max(er,Math.abs(totalEnergy(Z,eps)-E));
 if(i%200===0){
 const X=Z.slice(54,135),P=Z.slice(135,216),C=Z.slice(216),Q=[0,1,2].map(i=>Z.slice(9*i,9*i+9));
 const pur=norm(sub(sub(mul(X,P,9),mul(C,C,9)),sc(I(9),.25)));pr=Math.max(pr,pur);
 assert(Q.every(q=>Math.min(...eigh(sym(q)).v)>0),"metric SPD");
 // For pure Gaussian covariance X P−C C = I/4; with general time-dependent q the cross is C C, not C C^T.
 const obs=observe(X,P);
 dynamic.push({eps,rigid,t:i*dt,energyResidual:er,pureResidual:pr,metricDeviation:Math.max(...Q.map(q=>norm(sub(q,I(3))))),metricEstimateDeviation:obs.metricDeviation,loopAngle:obs.angle,loopDet:obs.loopDet,properLinks:obs.proper});
 }
 }
 assert(er<1e-7&&pr<1e-7,"reciprocal Gaussian conservation");
}
// Three zero-mean optical reference records as a relational rod cross covariance.
let rodShearSymplectic=0,rodShearRecover=0,rodShearCovariance=0;
const rodSamples=[];
for(let k=0;k<100;k++){
 const E=randL(),F=Array.from({length:36},(_,z)=>{const i=Math.floor(z/6),j=z%6;return i<3&&j>=3?E[i*3+j-3]:i>=3&&j<3?E[j*3+i-3]:0});
 const S=I(12),Sminus=I(12),J=Array(144).fill(0);
 for(let i=0;i<6;i++)for(let j=0;j<6;j++){S[(i+6)*12+j]=F[i*6+j];Sminus[(i+6)*12+j]=-F[i*6+j]}
 for(let i=0;i<6;i++){J[i*12+i+6]=1;J[(i+6)*12+i]=-1}
 rodShearSymplectic=Math.max(rodShearSymplectic,norm(sub(mul(mul(S,J,12),T(S,12),12),J)));
 const C=sc(mul(S,T(S,12),12),.5),cross=Array.from({length:9},(_,z)=>C[(6+Math.floor(z/3))*12+3+z%3]),Eread=sc(cross,2);
 rodShearCovariance=Math.max(rodShearCovariance,norm(sub(Eread,E)));
 const Cback=mul(mul(Sminus,C,12),T(Sminus,12),12);
 rodShearRecover=Math.max(rodShearRecover,norm(sub(Cback,sc(I(12),.5))));
 if(k===0)rodSamples.push({E,read:Eread,det:det(Eread)});
}
assert(Math.max(rodShearSymplectic,rodShearRecover,rodShearCovariance)<1e-12,"Gaussian rod shear");
const result={srgChecks,rodShearSymplectic,rodShearRecover,rodShearCovariance,rodSamples,rodOneFormErr,rodGaugeErr,rodMatterErr,rodGaussErr,linkOneFormErr,linkGaugeErr,kineticErr,closureChecks,lapseChecks,spatial,finiteSpOrder:queue.length,pointOrbit:raySet.size,finiteFieldLines:lines.size,incidence,optical,dynamic};
console.log(JSON.stringify(result,null,2));