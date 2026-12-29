// Actual coherent reciprocal boost quantum walks, Platonic port graphs, spectral certificates.
const assert=(p,m="assertion")=>{if(!p)throw Error(m)};
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],sc=(a,s)=>[a[0]*s,a[1]*s],conj=a=>[a[0],-a[1]],abs=a=>Math.hypot(...a),cis=t=>[Math.cos(t),Math.sin(t)];
function pow(a,k){let x=[1,0];for(let i=0;i<k;i++)x=mul(x,a);return x}
function bin(n,k){if(k<0||k>n)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return r}
const z=()=>[0,0],zeros=n=>Array.from({length:n},z),eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>[+(i===j),0]));
const matAdj=A=>Array.from({length:A[0].length},(_,j)=>A.map(row=>conj(row[j])));
function mv(A,v){return A.map(row=>row.reduce((s,a,i)=>add(s,mul(a,v[i])),z()))}
function mm(A,B){let r=Array.from({length:A.length},()=>zeros(B[0].length));for(let i=0;i<A.length;i++)for(let k=0;k<B.length;k++)for(let j=0;j<B[0].length;j++)r[i][j]=add(r[i][j],mul(A[i][k],B[k][j]));return r}
const mscale=(A,q)=>A.map(row=>row.map(a=>sc(a,q))),norm=v=>Math.sqrt(v.reduce((s,a)=>s+a[0]**2+a[1]**2,0));
function merror(A,B){return Math.max(...A.flatMap((row,i)=>row.map((a,j)=>abs(sub(a,B[i][j])))))}
function rep(M,N){return Array.from({length:N+1},(_,l)=>Array.from({length:N+1},(_,k)=>{let s=z();for(let a=Math.max(0,l-k);a<=Math.min(l,N-k);a++){let b=l-a;let t=mul(mul(pow(M[1][0],a),pow(M[0][0],N-k-a)),mul(pow(M[1][1],b),pow(M[0][1],k-b)));s=add(s,sc(t,bin(N-k,a)*bin(k,b)))}return sc(s,Math.sqrt(bin(N,k)/bin(N,l)))}))}
function boost(n,eta){let [x,y,z]=n,c=Math.cosh(eta/2),s=Math.sinh(eta/2);return [[[c+s*z,0],[s*x,-s*y]],[[s*x,s*y],[c-s*z,0]]]}
function rot(n,t){let [x,y,z]=n,c=Math.cos(t/2),s=Math.sin(t/2);return [[[c,-s*z],[-s*y,-s*x]],[[s*y,-s*x],[c,s*z]]]}
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),unit=a=>{let n=Math.hypot(...a);return a.map(x=>x/n)},neg=a=>a.map(x=>-x);
const tetra=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]].map(unit);
const axis=n=>Array.from({length:3},(_,i)=>+(i===n)),oct=[0,1,2].flatMap(i=>[axis(i),neg(axis(i))]),phi=(1+Math.sqrt(5))/2;
const icoAxes=[[0,1,phi],[0,1,-phi],[1,phi,0],[1,-phi,0],[phi,0,1],[-phi,0,1]].map(unit),ico=icoAxes.flatMap(v=>[v,neg(v)]);
const designs=[{name:"tetra",N:2,D:tetra,bip:true},{name:"octa",N:3,D:oct,bip:false},{name:"icosa",N:5,D:ico,bip:false}];
function lambda(N,eta){let s=0;for(let k=0;k<=N;k++)s+=Math.exp(eta*(N-2*k));return s/(N+1)}
function make(des,N,eta){let d=N+1,m=des.D.length,L=lambda(N,eta),parts=des.bip?2:1,Vs=Array.from({length:parts},(_,p)=>des.D.map(n=>mscale(rep(boost(p?neg(n):n,eta),N),1/Math.sqrt(m*L))).flat()),As=Vs.map(matAdj);
 let res=Math.max(...Vs.map((V,j)=>merror(mm(As[j],V),eye(d))));assert(res<1e-12,"complete V");return {des,N,eta,d,m,L,parts,Vs,As,res}}
function lift(A,F){let q=[];for(let p=0;p<A.parts;p++)q.push(...mv(A.Vs[p],F.slice(p*A.d,(p+1)*A.d)));return q}
function project(A,v){let q=[];for(let p=0;p<A.parts;p++)q.push(...mv(A.As[p],v.slice(p*A.m*A.d,(p+1)*A.m*A.d)));return q}
function shift(A,v,k){let q=zeros(v.length);for(let p=0;p<A.parts;p++)for(let i=0;i<A.m;i++){let destp=A.des.bip?1-p:p,desti=A.des.bip?i:i^1,phase=cis((p?-1:1)*dot(k,A.des.D[i]));for(let a=0;a<A.d;a++)q[(destp*A.m+desti)*A.d+a]=mul(phase,v[(p*A.m+i)*A.d+a])}return q}
function step(A,v,k){let q=lift(A,project(A,v));return shift(A,q.map((a,i)=>sub(sc(a,2),v[i])),k)}
function f(des,k){return des.D.reduce((s,n)=>add(s,sc(cis(dot(k,n)),1/des.D.length)),z())}
let spectral=[],totalEigs=0,maxDisc=0,maxInv=0,maxUnit=0,maxS=0;
for(let des of designs)for(let N of [1,des.N])for(let eta of [.1,.4,.9]){
 let A=make(des,N,eta),d=A.d,m=A.m,L=A.L,P=A.parts,errD=0,errEig=0,errS=0,errNorm=0;
 for(let k of [[0,0,0],[.3,.4,.1],[.9,1.3,-.7],[Math.PI,.2,.7],[2.3,-1.7,2.9]]){
 let c=f(des,k),mag=abs(c),fac=des.bip?mag:c[0],dd=d*P;
 for(let j=0;j<dd;j++){let F=zeros(dd);F[j]=[1,0];let actual=project(A,shift(A,lift(A,F),k)),target=zeros(dd);
 if(P===1)target[j]=[c[0]/L,0];else if(j<d)target[j+d]=sc(c,1/L);else target[j-d]=sc(conj(c),1/L);
 errD=Math.max(errD,...actual.map((a,i)=>abs(sub(a,target[i]))))}
 for(let sign of P===2?[1,-1]:[1])for(let j=0;j<d;j++){
 let F=zeros(dd);if(P===1)F[j]=[1,0];else{F[j]=[1/Math.sqrt(2),0];F[j+d]=sc(c,sign/(Math.max(mag,1e-300)*Math.sqrt(2)))}let mu=sign*fac/L,V=lift(A,F),SV=shift(A,V,k),omega=Math.acos(mu);
 for(let s of [1,-1]){let e=cis(s*omega),psi=V.map((a,i)=>sub(a,mul(e,SV[i]))),out=step(A,psi,k);errEig=Math.max(errEig,norm(out.map((a,i)=>sub(a,mul(e,psi[i]))))/norm(psi));totalEigs++}}
 let r=Array.from({length:A.m*A.d*P},(_,i)=>cis(i*.73));let rr=shift(A,shift(A,r,k),k),out=step(A,r,k);errS=Math.max(errS,...rr.map((a,i)=>abs(sub(a,r[i]))));errNorm=Math.max(errNorm,Math.abs(norm(out)-norm(r)));
 }
 assert(errD<1e-12&&errEig<1e-12&&errS<1e-12&&errNorm<1e-11);maxDisc=Math.max(maxDisc,errD);maxInv=Math.max(maxInv,errEig);maxUnit=Math.max(maxUnit,errNorm);maxS=Math.max(maxS,errS);
 spectral.push({name:des.name,N,eta,L,portDim:A.m*A.d*A.parts,phaseGap:Math.acos(1/L),darkComplementDimension:A.parts*A.d*(A.m-2),errD,errEig,errS,errNorm})
}
// Quantitative speeds and anisotropic leading orders.
let means=[],speedTests=0,maxSpeed=0,seed=20261229>>>0;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
for(let des of designs){let mom=[];for(let k=1;k<=8;k++){let a=des.D.reduce((s,n)=>s+(dot(n,[1,0,0]))**k,0)/des.D.length,b=des.D.reduce((s,n)=>s+(dot(n,unit([1,1,1])))**k,0)/des.D.length;mom.push({k,axis:a,diag:b,difference:a-b})}
 let max=0,min=1e10;for(let p of [.01,.1,.4,1.])for(let i=0;i<10000;i++){let k=Array.from({length:3},()=>6*(rand()-.5)),c=f(des,k),L=lambda(des.N,p),rho=des.bip?abs(c):c[0],phase=des.bip?Math.atan2(c[1],c[0]):0,g=[0,0,0];
 for(let n of des.D){let s=-Math.sin(dot(k,n)-phase)/des.D.length;for(let a=0;a<3;a++)g[a]+=s*n[a]}let v=Math.hypot(...g)/Math.sqrt(L*L-rho*rho);assert(v<=1/Math.sqrt(3)+1e-12,"speed bound");max=Math.max(max,v);maxSpeed=Math.max(maxSpeed,v);speedTests++}
 let scales=[];for(let eps of [.1,.05,.025,.0125]){let eta=eps*.7,k=unit([1,2,3]).map(x=>x*eps*.9),L=lambda(des.N,eta),c=f(des,k),r=des.bip?abs(c):c[0],omega=Math.acos(r/L),expansion=(des.N*(des.N+2)*eta**2+dot(k,k))/3;scales.push({eps,omegaSquared:omega**2,leading:expansion,residual:omega**2-expansion,scaledResidual:(omega**2-expansion)/eps**4})}
 means.push({name:des.name,mom,maxSpeed:max,scales})
}
// Finite causal propagation on actual abstract integer port graphs, no path-history reset.
function vertexStep(A,v,p){let q=mv(A.Vs[p],mv(A.As[p],v));return q.map((a,i)=>sub(sc(a,2),v[i]))}
function walk(des,steps){let A=make(des,des.N,.3),r=des.name==="icosa"?6:3,m=A.m,d=A.d,key=(x,p)=>x.join(",")+";"+p,initial=Array(r).fill(0),psi=zeros(d);psi[0]=[1,0];let M=new Map([[key(initial,0),{x:initial,p:0,v:mv(A.Vs[0],psi)}]]),rows=[];
 const pos=(x,p)=>{if(des.bip){let y=p?des.D[0].slice():[0,0,0];for(let j=0;j<3;j++)for(let a=0;a<3;a++)y[a]+=x[j]*(des.D[j+1][a]-des.D[0][a]);return y}
 let axes=des.name==="icosa"?icoAxes:[axis(0),axis(1),axis(2)],y=[0,0,0];for(let j=0;j<axes.length;j++)for(let a=0;a<3;a++)y[a]+=x[j]*axes[j][a];return y};
 for(let t=0;t<=steps;t++){
  let norm2=0,maxDist=0,maxGraph=0,occupied=0;for(let {x,p,v} of M.values()){let mass=norm(v)**2;norm2+=mass;if(mass>1e-24){occupied++;maxDist=Math.max(maxDist,Math.hypot(...pos(x,p)));maxGraph=Math.max(maxGraph,x.reduce((s,a)=>s+Math.abs(a),0));assert(Math.hypot(...pos(x,p))<=t+1e-12);if(!des.bip)assert(maxGraph<=t)}}
  assert(Math.abs(norm2-1)<1e-10);rows.push({t,norm2,vertices:M.size,occupied,maxDist,maxGraph});
  if(t===steps)break;let N=new Map;
  for(let {x,p,v} of M.values()){let u=vertexStep(A,v,p);for(let i=0;i<m;i++){let xx=x.slice(),pp=des.bip?1-p:p,j=des.bip?i:i^1;if(des.bip){if(i>0)xx[i-1]+=p?-1:1}else xx[i>>1]+=i%2?-1:1;let k=key(xx,pp),target=N.get(k);if(!target){target={x:xx,p:pp,v:zeros(m*d)};N.set(k,target)}for(let a=0;a<d;a++)target.v[j*d+a]=add(target.v[j*d+a],u[i*d+a])}}
  M=N
 }
 return {name:des.name,rows}
}
let walks=designs.map(x=>walk(x,5));
// Local reciprocal gauge-compatible edge products and spin lift, transformed frames.
let gaugeTests=0,maxGauge=0,maxLift=0;for(let des of designs){let N=des.N;for(let i=0;i<200;i++){let n=des.D[i%des.D.length],theta=rand()*6,eta=.1+rand(),G=rot(n,theta),U=rot(unit([rand(),rand(),rand()]),rand()*6),V=rot(unit([rand(),rand(),rand()]),rand()*6),Uk=rep(U,N),Vk=rep(V,N),Gk=rep(G,N),L=lambda(N,eta),m=des.D.length,A=mscale(rep(boost(n,eta),N),1/Math.sqrt(m*L)),B=mscale(rep(boost(neg(n),eta),N),1/Math.sqrt(m*L));
  let product=mm(B,mm(Gk,A)),expected=mscale(Gk,1/(m*L));maxGauge=Math.max(maxGauge,merror(product,expected));
  let Ap=mm(Uk,mm(A,matAdj(Uk))),Bp=mm(Vk,mm(B,matAdj(Vk))),Gp=mm(Vk,mm(Gk,matAdj(Uk))),P=mm(Bp,mm(Gp,Ap));maxGauge=Math.max(maxGauge,merror(P,mscale(Gp,1/(m*L))));
  let flipped=rep(mscale(G,-1),N);maxLift=Math.max(maxLift,merror(flipped,mscale(Gk,(-1)**N)));gaugeTests++
}}
assert(maxGauge<1e-12&&maxLift<1e-12);
let ballRows=[];for(let R of [1,2,4,8,16,32,64,128]){let count=(n)=>{let s=0;for(let k=0;k<=Math.min(R,n);k++)s+=2**k*bin(n,k)*bin(R,k);return s};ballRows.push({R,Z3:count(3),Z6:count(6),ratio:count(6)/count(3)})}
let fibRows=[];let a=0,b=1;for(let k=1;k<=24;k++){let c=a+b;a=b;b=c;let err=2*Math.abs(b-phi*a)/Math.sqrt(1+phi*phi),steps=2*(a+b);fibRows.push({k,F:a,Fnext:b,graphDistance:steps,projectedDistance:err,identityError:Math.abs(err-2*phi**(-k)/Math.sqrt(1+phi*phi))})}
assert(Math.max(...fibRows.map(x=>x.identityError))<1e-9);

// Spinor transport with nontrivial reciprocal link twists (genuine gauge-compatible U).
function shiftTwisted(A,v,k,theta){let q=zeros(v.length);for(let p=0;p<A.parts;p++)for(let i=0;i<A.m;i++){let destp=A.des.bip?1-p:p,desti=A.des.bip?i:i^1,phase=cis((p?-1:1)*dot(k,A.des.D[i])),G=rep(rot(p?neg(A.des.D[i]):A.des.D[i],theta),A.N),a=v.slice((p*A.m+i)*A.d,(p*A.m+i+1)*A.d),b=mv(G,a);for(let j=0;j<A.d;j++)q[(destp*A.m+desti)*A.d+j]=mul(phase,b[j])}return q}
function stepTwisted(A,v,k,theta){let q=lift(A,project(A,v));return shiftTwisted(A,q.map((a,i)=>sub(sc(a,2),v[i])),k,theta)}
function Fblock(des,N,eta,k,theta){let d=N+1,A=Array.from({length:d},()=>zeros(d));for(let n of des.D){let R=rep(rot(n,theta),N),c=sc(cis(dot(k,n)),1/(des.D.length*lambda(N,eta)));for(let i=0;i<d;i++)for(let j=0;j<d;j++)A[i][j]=add(A[i][j],mul(c,R[i][j]))}return A}
function herm2(H){let a=H[0][0][0],d=H[1][1][0],c=H[0][1],gap=Math.hypot((a-d)/2,...c),mid=(a+d)/2;if(gap<1e-14)return [{x:mid,v:[[1,0],[0,0]]},{x:mid,v:[[0,0],[1,0]]}];
 return [mid+gap,mid-gap].map(x=>{let v=[c,[x-a,0]];if(norm(v)<1e-14)v=[[1,0],[0,0]];else v=v.map(a=>sc(a,1/norm(v)));return {x,v}})
}
let twisted=[],twistedEigs=0,maxTwistD=0,maxTwistEig=0;const twist=.8,eta=.28;
for(let des of designs){let A=make(des,1,eta),d=2,L=A.L,omega0=Math.acos(Math.cos(twist/2)/L),vTheory=Math.sin(twist/2)/(3*L*Math.sin(omega0)),rows=[];
 for(let eps of [.16,.08,.04,.02,.01])for(let dir of [axis(0),unit([1,1,1]),unit([1,2,3])]){
 let k=dir.map(x=>eps*x),F=Fblock(des,1,eta,k,twist),err=0,eigs=[];
 for(let j=0;j<2*A.parts;j++){let x=zeros(2*A.parts);x[j]=[1,0];let actual=project(A,shiftTwisted(A,lift(A,x),k,twist)),target=zeros(actual.length);
 if(!des.bip)for(let i=0;i<2;i++)target[i]=F[i][j];else if(j<2)for(let i=0;i<2;i++)target[2+i]=F[i][j];else for(let i=0;i<2;i++)target[i]=conj(F[j-2][i]);err=Math.max(err,...target.map((a,i)=>abs(sub(a,actual[i]))))}
 if(!des.bip){assert(merror(F,matAdj(F))<1e-12);eigs=herm2(F)}else{for(let {x,v} of herm2(mm(matAdj(F),F))){let s=Math.sqrt(x),w=mv(F,v).map(c=>sc(c,1/s));for(let sign of [1,-1])eigs.push({x:sign*s,v:v.map(c=>sc(c,1/Math.sqrt(2))).concat(w.map(c=>sc(c,sign/Math.sqrt(2))))})}}
 maxTwistD=Math.max(maxTwistD,err);assert(err<1e-12);
 for(let {x:mu,v} of eigs){let V=lift(A,v),SV=shiftTwisted(A,V,k,twist),omega=Math.acos(mu);for(let sign of [1,-1]){let e=cis(sign*omega),psi=V.map((a,i)=>sub(a,mul(e,SV[i]))),out=stepTwisted(A,psi,k,twist),err=norm(out.map((a,i)=>sub(a,mul(e,psi[i]))))/norm(psi);maxTwistEig=Math.max(maxTwistEig,err);assert(err<1e-11);twistedEigs++}}
 let vals=eigs.map(e=>e.x).sort((a,b)=>b-a).slice(0,2),omegaA=Math.acos(vals[0]),omegaB=Math.acos(vals[1]),slope=(omegaB-omegaA)/(2*eps);rows.push({eps,dir,slope,vTheory,residual:slope-vTheory,phaseMid:(omegaA+omegaB)/2,omega0});
 }
 twisted.push({name:des.name,eta,twist,vTheory,rows})
}
// Octahedral exact Weyl-point chirality; icosahedral phason subspace and cubic splitting.
let corners=[];for(let mask=0;mask<8;mask++){let k=[0,1,2].map(i=>mask>>i&1?Math.PI:0),F=Fblock(designs[1],1,eta,k,twist),eig=herm2(F);assert(Math.abs(eig[0].x-eig[1].x)<1e-12);corners.push({k,chirality:(-1)**k.filter(x=>x>0).length,phase:Math.acos(eig[0].x)})}assert(corners.reduce((s,c)=>s+c.chirality,0)===0);
let P=icoAxes.map(a=>icoAxes.map(b=>dot(a,b)/2)),Q=P.map((r,i)=>r.map((x,j)=>+(i===j)-x));let pe=0;for(let i=0;i<6;i++)for(let j=0;j<6;j++)pe=Math.max(pe,Math.abs(P[i].reduce((s,a,k)=>s+a*P[k][j],0)-P[i][j]));let nullErr=0;for(let v of Q)for(let k=0;k<3;k++)nullErr=Math.max(nullErr,Math.abs(v.reduce((s,a,j)=>s+a*icoAxes[j][k],0)));assert(pe<1e-12&&nullErr<1e-12&&Math.abs(P.reduce((s,r,i)=>s+r[i],0)-3)<1e-12);
let phason=[];for(let a=0;a<3;a++){let v=unit(Q[a]);for(let eps of [.2,.1,.05,.025]){let th=v.map(x=>x*eps),L=lambda(1,eta),a0=Math.cos(twist/2)*th.reduce((s,x)=>s+Math.cos(x),0)/(6*L),b=[0,0,0];for(let j=0;j<6;j++)for(let k=0;k<3;k++)b[k]+=Math.sin(twist/2)*Math.sin(th[j])*icoAxes[j][k]/(6*L);let bb=Math.hypot(...b),split=(Math.acos(a0-bb)-Math.acos(a0+bb))/2;phason.push({a,eps,split,splitOverEps3:split/eps**3})}}
// Representation-dependent linear spin transport requires one higher design order.
function Jmat(N,a){let d=N+1,J=Array.from({length:d},()=>zeros(d));if(a===2){for(let k=0;k<d;k++)J[k][k]=[N/2-k,0]}else for(let k=0;k<N;k++){let c=Math.sqrt((N-k)*(k+1))/2;if(a===0)J[k+1][k]=J[k][k+1]=[c,0];else{J[k+1][k]=[0,c];J[k][k+1]=[0,-c]}}return J}
function derivativeMatrix(des,N,k){let d=N+1,A=Array.from({length:d},()=>zeros(d)),den=des.D.length*lambda(N,eta);for(let n of des.D){let R=rep(rot(n,twist),N),coef=[0,dot(k,n)/den];for(let i=0;i<d;i++)for(let j=0;j<d;j++)A[i][j]=add(A[i][j],mul(coef,R[i][j]))}return A}
function hermEig(H){let d=H.length,N=2*d,A=Array.from({length:N},()=>new Float64Array(N));for(let i=0;i<d;i++)for(let j=0;j<d;j++){let [a,b]=H[i][j];A[i][j]=A[i+d][j+d]=a;A[i][j+d]=-b;A[i+d][j]=b}
 for(let it=0;it<5000;it++){let p=0,q=1,m=0;for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)if(Math.abs(A[i][j])>m){m=Math.abs(A[i][j]);p=i;q=j}if(m<1e-13)break;let t=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(t),s=Math.sin(t),a=A[p][p],b=A[q][q],z=A[p][q];for(let i=0;i<N;i++)if(i!==p&&i!==q){let x=A[i][p],y=A[i][q];A[i][p]=A[p][i]=c*x-s*y;A[i][q]=A[q][i]=s*x+c*y}A[p][p]=c*c*a+s*s*b-2*c*s*z;A[q][q]=s*s*a+c*c*b+2*c*s*z;A[p][q]=A[q][p]=0}
 let e=A.map((r,i)=>r[i]).sort((a,b)=>a-b);return e.filter((_,i)=>i%2===0)}
let higher=[];for(let [des,N] of [[designs[1],1],[designs[1],3],[designs[2],3],[designs[2],5]]){let j=N/2,d=N+1,chip=0,tr=0;for(let k=0;k<=N;k++){let m=j-k;chip-=m*Math.sin(twist*m);tr+=m*m}let alpha=-chip/(3*lambda(N,eta)*tr),res=0;
 for(let a=0;a<3;a++)res=Math.max(res,merror(derivativeMatrix(des,N,axis(a)),mscale(Jmat(N,a),alpha)));
 let e1=hermEig(derivativeMatrix(des,N,axis(0))),e2=hermEig(derivativeMatrix(des,N,unit([1,1,1])));higher.push({name:des.name,N,alpha,res,axis:e1,diag:e2,anisotropy:Math.max(...e1.map((x,i)=>Math.abs(x-e2[i])))})
}
assert(higher[0].res<1e-12&&higher[2].res<1e-12&&higher[1].res>1e-5&&higher[3].res>1e-7);
// Directed two-path holonomy, actual spin representation and central sign.
let diamonds=[],maxPathFlip=0;for(let des of designs){let n=des.D[0],m=des.D[des.bip?1:2],l=des.D[2],paths=des.bip?[[n,neg(m),l],[l,neg(m),n]]:[[n,m],[m,n]],G=paths.map(P=>P.reduce((a,v)=>mm(rot(v,.7+.2*Math.abs(v[0])+.3*Math.abs(v[2])),a),eye(2))),H=mm(matAdj(G[0]),G[1]),R=rep(H,des.N),trace=R.reduce((s,r,i)=>add(s,r[i]),z()),P=(1+trace[0]/(des.N+1))/2,Rflip=rep(mscale(H,-1),des.N),pf=(1+Rflip.reduce((s,r,i)=>s+r[i][0],0)/(des.N+1))/2,expected=des.N%2?1-P:P;maxPathFlip=Math.max(maxPathFlip,Math.abs(pf-expected));assert(paths[0][0].some((x,j)=>x!==paths[1][0][j]));for(let a=0;a<3;a++)assert(Math.abs(paths[0].reduce((s,v)=>s+v[a],0)-paths[1].reduce((s,v)=>s+v[a],0))<1e-12);diamonds.push({name:des.name,N:des.N,steps:paths[0].length,P,pf,expected,H})}
assert(maxPathFlip<1e-12&&maxTwistD<1e-12&&maxTwistEig<1e-11);
let result={spectral,totalEigs,maxDisc,maxInv,maxUnit,maxS,speedTests,maxSpeed,means,walks,gaugeTests,maxGauge,maxLift,ballRows,fibRows,twisted,twistedEigs,maxTwistD,maxTwistEig,corners,pe,nullErr,phason,higher,diamonds,maxPathFlip};if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));