// Reciprocal Gaussian metric exchange, nonlinear mean, dynamical lock and spatial gauge obstruction.
// Node gravity.mjs; deterministic dependency-free.
const assert=(x,m)=>{if(!x)throw Error(m)};
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a)),sc=(a,s)=>a.map(x=>x*s),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),unit=a=>sc(a,1/norm(a));
const I=n=>Array.from({length:n*n},(_,i)=>+(i%n===Math.floor(i/n)));
const tr=(a,n=3)=>Array.from({length:n},(_,i)=>a[i*n+i]).reduce((s,x)=>s+x,0);
const T=(a,n=3)=>Array.from({length:n*n},(_,i)=>a[(i%n)*n+Math.floor(i/n)]);
const mul=(a,b,n=3)=>Array.from({length:n*n},(_,u)=>{const i=Math.floor(u/n),j=u%n;let s=0;for(let k=0;k<n;k++)s+=a[i*n+k]*b[k*n+j];return s});
const mv=(a,b,n=3)=>Array.from({length:n},(_,i)=>dot(a.slice(i*n,(i+1)*n),b));
const outer=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
const sym=a=>sc(add(a,T(a)),.5);
function eigh(A,n=3){
 A=A.slice();const U=I(n);
 for(let it=0;it<100*n*n;it++){
 let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i*n+j])>m){m=Math.abs(A[i*n+j]);p=i;q=j}
 if(m<1e-13)return {v:Array.from({length:n},(_,i)=>A[i*n+i]),U};
 const th=.5*Math.atan2(2*A[p*n+q],A[q*n+q]-A[p*n+p]),c=Math.cos(th),s=Math.sin(th);
 const x=A[p*n+p],y=A[q*n+q],z=A[p*n+q];
 for(let i=0;i<n;i++) {
 if(i!==p&&i!==q){const a=A[i*n+p],b=A[i*n+q];A[i*n+p]=A[p*n+i]=c*a-s*b;A[i*n+q]=A[q*n+i]=s*a+c*b}
 const a=U[i*n+p],b=U[i*n+q];U[i*n+p]=c*a-s*b;U[i*n+q]=s*a+c*b;
 }
 A[p*n+p]=c*c*x+s*s*y-2*c*s*z;A[q*n+q]=s*s*x+c*c*y+2*c*s*z;A[p*n+q]=A[q*n+p]=0;
 }
 throw Error("eigh");
}
function fn(A,f,n=3){const {v,U}=eigh(A,n);return mul(U.map((x,i)=>x*f(v[i%n])),T(U,n),n)}
const exp=A=>fn(A,Math.exp),log=A=>fn(A,Math.log),sqrt=A=>fn(A,Math.sqrt),inv=A=>fn(A,x=>1/x),isqrt=A=>fn(A,x=>1/Math.sqrt(x)),pow=(A,t)=>fn(A,x=>x**t);
const congr=(L,A)=>mul(mul(L,A),T(L)),sand=(L,A)=>mul(mul(L,A),L);
function gm(A,B,t=.5){const r=sqrt(A),d=isqrt(A);return sand(r,pow(sand(d,B),t))}
function balance(X,P){const s=sqrt(X),d=isqrt(X);return sand(d,sqrt(sand(s,P)))}
const det=A=>A[0]*(A[4]*A[8]-A[5]*A[7])-A[1]*(A[3]*A[8]-A[5]*A[6])+A[2]*(A[3]*A[7]-A[4]*A[6]);
const invL=A=>[A[4]*A[8]-A[5]*A[7],A[2]*A[7]-A[1]*A[8],A[1]*A[5]-A[2]*A[4],A[5]*A[6]-A[3]*A[8],A[0]*A[8]-A[2]*A[6],A[2]*A[3]-A[0]*A[5],A[3]*A[7]-A[4]*A[6],A[1]*A[6]-A[0]*A[7],A[0]*A[4]-A[1]*A[3]].map(x=>x/det(A));
const diag=(a,b,c)=>[a,0,0,0,b,0,0,0,c],mean=As=>As.reduce((s,A)=>add(s,sc(A,1/As.length)),Array(9).fill(0));
let seed=20261229;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
const randomSym=s=>sc(unit(sym(Array.from({length:9},()=>2*rnd()-1))),s),randomSPD=s=>exp(randomSym(s));
let pairErr=0,balanceErr=0,purityErr=0,covarianceErr=0,inverseErr=0,energyErr=0,groupEnergyErr=0;
const pairSamples=[];
for(let i=0;i<100;i++){
 const A=randomSPD(1.1),B=randomSPD(1.7),X=sc(add(inv(A),inv(B)),.25),P=sc(add(A,B),.25),M=balance(X,P),G=gm(A,B);
 pairErr=Math.max(pairErr,norm(sub(M,G)));balanceErr=Math.max(balanceErr,norm(sub(sand(M,X),P)));
 const nu=eigh(sand(sqrt(X),P)).v.map(Math.sqrt).sort((a,b)=>a-b),l=eigh(sand(isqrt(A),B)).v;
 const nue=l.map(x=>.5*Math.cosh(.5*Math.log(x))).sort((a,b)=>a-b);
 purityErr=Math.max(purityErr,norm(sub(nu,nue)));
 const purity=nu.reduce((a,x)=>a/(2*x),1),ent=nu.reduce((z,x)=>z+(x+.5)*Math.log(x+.5)-(x-.5)*Math.log(x-.5),0);
 const L=add(I(3),Array.from({length:9},()=>.3*(2*rnd()-1))),Ap=congr(L,A),Bp=congr(L,B);
 covarianceErr=Math.max(covarianceErr,norm(sub(gm(Ap,Bp),congr(L,M))));
 inverseErr=Math.max(inverseErr,norm(sub(gm(inv(A),inv(B)),inv(M))));
 const H=randomSym(.6),W=sand(sqrt(M),exp(H)),S=sand(sqrt(M),X),E=.5*(tr(mul(W,X))+tr(mul(inv(W),P))),Epred=tr(mul(S,sc(add(exp(H),exp(sc(H,-1))),.5)));
 energyErr=Math.max(energyErr,Math.abs(E-Epred));assert(E>tr(S),"strict energy min");
 const LL=invL(L),Xp=congr(T(LL),X),Pp=congr(L,P),Wp=congr(L,W),Ep=.5*(tr(mul(Wp,Xp))+tr(mul(inv(Wp),Pp)));
 groupEnergyErr=Math.max(groupEnergyErr,Math.abs(E-Ep));
 if(i<3)pairSamples.push({nu,purity,ent});
}
assert(Math.max(pairErr,balanceErr,purityErr,covarianceErr,inverseErr,energyErr,groupEnergyErr)<1e-10,"pair analytic checks");
// Exact nonassociative midpoint from actual noncommuting 2x2 shears embedded in 3x3.
const Xs=diag(1,-1,0),Ys=[0,1,0,1,0,0,0,0,0],comm=(a,b)=>sub(mul(a,b),mul(b,a));
const triple=add(comm(Xs,comm(Xs,Ys)),comm(Ys,comm(Ys,Xs)));
const merge=[];
for(const e of [.005,.02,.1,.3,1]){
 const A=exp(sc(Xs,e)),B=exp(sc(Ys,e)),C=I(3),left=gm(gm(A,B),C),right=gm(gm(A,C),gm(B,C));
 const diff=sub(log(left),log(right)),expected=sc(triple,-(e**3)/128); // JS unary exponent fixed below
 merge.push({e,diff:norm(diff),scaled:norm(diff)/e**3,predicted:norm(expected)/e**3,error:norm(sub(diff,expected))});
}
const phi=(1+Math.sqrt(5))/2,axes=[[0,1,phi],[0,-1,phi],[1,phi,0],[-1,phi,0],[phi,0,1],[phi,0,-1]].map(unit),Baxis=n=>sc(sub(outer(n,n),sc(I(3),1/3)),Math.sqrt(1.5)),Bs=axes.map(Baxis);
const logs=h=>Bs.map(B=>sc(sub(h,sc(B,dot(h,B))),5/4));
const ports=As=>({X:sc(mean(As.map(inv)),.5),P:sc(mean(As),.5)});
const optical=As=>{const {X,P}=ports(As);return balance(X,P)};
function karcher(As){let G=exp(mean(As.map(log)));for(let n=0;n<500;n++){let s=sqrt(G),d=isqrt(G),r=mean(As.map(A=>log(sand(d,A))));if(norm(r)<1e-12)return {G,iterations:n};G=sand(s,exp(r))}throw Error("Karcher");}
let multiErr=0,volumeErr=0,fullRecoveryErr=0,covariantMultiErr=0;
const volumeCases=[];
for(const [name,H] of [["aligned",Bs[0]],["axisZ",Baxis([0,0,1])],["random",randomSym(1)]]){
 // explicitly remove trace again so random case remains tracefree
 const h0=unit(sub(H,sc(I(3),tr(H)/3)));
 const cubic= -tr(mul(mul(h0,h0),h0))/192-25*Bs.reduce((z,b)=>z+dot(b,h0)**3/6,0)/(192*Math.sqrt(6));
 for(const e of [.01,.05,.2,.7,1.2]){
 const h=sc(h0,e),hs=logs(h),As=hs.map(exp),M=optical(As),K=karcher(As);
 const v=Math.log(det(M)),corr=sc(M,Math.exp(-v/3));
 volumeErr=Math.max(volumeErr,Math.abs(det(corr)-1));
 const out=ports(As);
 // Actual six-mode Helmert mixing first uniform row, all relative ports retained.
 const U=[Array(6).fill(1/Math.sqrt(6))];
 for(let k=1;k<6;k++)U.push(Array.from({length:6},(_,j)=>j<k?1/Math.sqrt(k*(k+1)):j===k?-k/Math.sqrt(k*(k+1)):0));
 for(const list of [As.map(A=>sc(inv(A),.5)),As.map(A=>sc(A,.5))]){
  const C=U.map(u=>U.map(v=>list.reduce((s,A,j)=>add(s,sc(A,u[j]*v[j])),Array(9).fill(0))));
  const expected=mean(list);multiErr=Math.max(multiErr,norm(sub(C[0][0],expected)));
  for(let a=0;a<6;a++)for(let b=0;b<6;b++){
   let z=Array(9).fill(0);for(let i=0;i<6;i++)for(let j=0;j<6;j++)z=add(z,sc(C[i][j],U[i][a]*U[j][b]));
   fullRecoveryErr=Math.max(fullRecoveryErr,norm(sub(z,a===b?list[a]:Array(9).fill(0))));
  }
 }
 const L=[1.15,.12,.02,-.06,.91,.1,.02,-.05,1.07],Ms=optical(As.map(A=>congr(L,A)));
 covariantMultiErr=Math.max(covariantMultiErr,norm(sub(Ms,congr(L,M))));
 volumeCases.push({name,e,logDet:v,cubic,cubicRatio:v/e**3,karcherMetricGap:norm(sub(M,K.G)),volumeCorrectedKarcherGap:norm(sub(corr,K.G)),karcherDet:det(K.G),iterations:K.iterations,arithmeticInverseGap:norm(sub(mean(As.map(inv)),exp(sc(h,-1))))});
 }
}
assert(Math.max(multiErr,volumeErr,fullRecoveryErr,covariantMultiErr)<1e-10,"multiport");
assert(Math.abs(volumeCases[0].cubic+5/(192*Math.sqrt(6)))<1e-12,"aligned cubic");
assert(Math.abs(volumeCases[5].cubic+13/(1536*Math.sqrt(6)))<1e-12,"axis Z cubic");
// Nonlinear reciprocal scalar Gaussian lock (positive classical-coordinate+Gaussian dynamics).
const deriv=(z,I_m)=>{const [q,p,X,P,C]=z,g=Math.exp(q);return [p/I_m,.5*(P/g-g*X),2*C/g,-2*g*C,P/g-g*X]};
const energy=(z,I_m)=>{const [q,p,X,P]=z,g=Math.exp(q);return p*p/(2*I_m)+.5*(g*X+P/g)};
function rk4(z,dt,I_m){const a=deriv(z,I_m),b=deriv(add(z,sc(a,dt/2)),I_m),c=deriv(add(z,sc(b,dt/2)),I_m),d=deriv(add(z,sc(c,dt)),I_m);return add(z,sc(add(add(a,sc(b,2)),add(sc(c,2),d)),dt/6))}
const lockRuns=[];
for(const nu of [.5,.8,1.3])for(const I_m of [.7,2])for(const amp of [.001,.3]){
 let z=[amp,0,nu,nu,0],E=energy(z,I_m),D=nu**2,J=0,er=0,dr=0,jr=0,tzero=[],prev=-amp,dt=.005;
 for(let i=1;i<=12000;i++){
  z=rk4(z,dt,I_m);const [q,p,X,P,C]=z;
  er=Math.max(er,Math.abs(energy(z,I_m)-E));dr=Math.max(dr,Math.abs(X*P-C*C-D));jr=Math.max(jr,Math.abs(p-C/2-J));
  const d=.5*Math.log(P/X)-q;if(prev<0&&d>=0)tzero.push((i-1-prev/(d-prev))*dt);prev=d;
 }
 const freq=2*Math.PI*(tzero.length-1)/(tzero[tzero.length-1]-tzero[0]),pred=Math.sqrt(4+nu/I_m);
 if(amp===.001)assert(Math.abs(freq-pred)<1e-4,"linearized lock frequency");
 assert(Math.max(er,dr,jr)<1e-6,"reciprocal Hamiltonian conservation");
 lockRuns.push({nu,I_m,amp,freq,pred,energyResidual:er,detResidual:dr,affineChargeResidual:jr});
}
// Internal affine moment-map bracket exact integer arithmetic.
let affineChecks=0;
const intMat=()=>Array.from({length:9},()=>Math.floor(rnd()*5)-2);
const intSym=()=>{const u=intMat();return add(u,T(u))};
const jfun=(A,G,Pi,x,p)=>2*tr(mul(mul(G,Pi),A))-dot(x,mv(A,p));
for(let i=0;i<1000;i++){
 const A=intMat(),B=intMat(),G=intSym(),Pi=intSym(),x=intMat().slice(0,3),p=intMat().slice(0,3);
 const grad=(A)=>[add(mul(Pi,A),T(mul(Pi,A))),add(mul(A,G),T(mul(A,G))),sc(mv(A,p),-1),sc(mv(T(A),x),-1)];
 const a=grad(A),b=grad(B),z=dot(a[0],b[1])-dot(a[1],b[0])+dot(a[2],b[3])-dot(a[3],b[2]);
 assert(z===jfun(comm(A,B),G,Pi,x,p),"gl moment map");affineChecks++;
}
// Actual valid Gaussian triangles with identical one/two-party spectra and arbitrary loop.
const Rz=t=>[Math.cos(t),-Math.sin(t),0,Math.sin(t),Math.cos(t),0,0,0,1];
const block=(A,i,j,n)=>Array.from({length:9},(_,z)=>A[(3*i+Math.floor(z/3))*n+3*j+z%3]);
const p0=1,epsilon=.1,chi=1,triangles=[];
let pairSpecErr=0,loopErr=0,transportErr=0;
for(const theta of [0,.2,.9,1.7,Math.PI]){
 const O=[[I(3),I(3),T(Rz(theta))],[I(3),I(3),I(3)],[Rz(theta),I(3),I(3)]];
 const P=Array.from({length:81},(_,z)=>{let i=Math.floor(z/9),j=z%9,a=Math.floor(i/3),b=Math.floor(j/3);return (a===b?p0:epsilon)*O[a][b][3*(i%3)+j%3]});
 const ev=eigh(P,9).v.sort((a,b)=>a-b),pred=[];
 for(const th of [0,theta,-theta])for(let k=0;k<3;k++)pred.push(p0+2*epsilon*Math.cos((th+2*Math.PI*k)/3));pred.sort((a,b)=>a-b);
 assert(norm(sub(ev,pred))<1e-10&&chi*ev[0]>=.25,"valid covariance/spectral holonomy");
 const links=O.map((row,i)=>row.map((o,j)=>{
  if(i===j)return I(3);
  const C=block(P,i,j,9),Ot=mul(C,isqrt(mul(T(C),C)));
  return Ot;
 }));
 loopErr=Math.max(loopErr,norm(sub(mul(mul(links[0][1],links[1][2]),links[2][0]),Rz(theta))));
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
  const ids=[3*i,3*i+1,3*i+2,3*j,3*j+1,3*j+2],Pij=ids.flatMap(a=>ids.map(b=>P[a*9+b])),ee=eigh(Pij,6).v.sort((a,b)=>a-b);
  pairSpecErr=Math.max(pairSpecErr,norm(sub(ee,[...Array(3).fill(p0-epsilon),...Array(3).fill(p0+epsilon)])));
  const L=add(I(3),Array.from({length:9},()=>.2*(2*rnd()-1))),K=add(I(3),Array.from({length:9},()=>.2*(2*rnd()-1)));
  const Gi=congr(L,I(3)),Gj=congr(K,I(3)),C=mul(mul(L,block(P,i,j,9)),T(K));
  const Z=mul(mul(isqrt(Gi),C),isqrt(Gj)),pol=mul(Z,isqrt(mul(T(Z),Z))),link=mul(mul(sqrt(Gi),pol),isqrt(Gj));
  const expected=mul(mul(L,links[i][j]),invL(K));transportErr=Math.max(transportErr,norm(sub(link,expected)),norm(sub(congr(link,Gj),Gi)));
 }
 triangles.push({theta,loopTrace:1+2*Math.cos(theta),Pmin:ev[0],globalSymplectic:ev.map(x=>Math.sqrt(chi*x))});
}
assert(Math.max(pairSpecErr,loopErr,transportErr)<1e-10,"Gaussian spatial transport");
// Nonlinear finite graph gauge moment maps on independent link cotangents.
let linkChecks=0,linkInvariantErr=0,zeroWireErr=0,logMeanFail=0,dthreeErr=0;
const affineDistance=(A,B)=>{const r=isqrt(A);return norm(log(sand(r,B)))**2};
for(let z=0;z<100;z++){
 const G=randomSPD(.8),H=randomSPD(.7),L=add(I(3),Array.from({length:9},()=>.25*(2*rnd()-1))),Pi=Array.from({length:9},()=>2*rnd()-1);
 const A=add(I(3),Array.from({length:9},()=>.25*(2*rnd()-1))),B=add(I(3),Array.from({length:9},()=>.25*(2*rnd()-1)));
 const Gn=congr(A,G),Hn=congr(B,H),Ln=mul(mul(A,L),invL(B)),Pin=mul(mul(T(invL(A)),Pi),T(B));
 const kin=(G,H,Pi)=>tr(mul(mul(mul(G,Pi),inv(H)),T(Pi)))/2;
 linkInvariantErr=Math.max(linkInvariantErr,Math.abs(kin(G,H,Pi)-kin(Gn,Hn,Pin)),Math.abs(affineDistance(G,congr(L,H))-affineDistance(Gn,congr(Ln,Hn))));
 const O=Rz(rnd()*6),compat=mul(mul(sqrt(G),O),isqrt(H));zeroWireErr=Math.max(zeroWireErr,affineDistance(G,congr(compat,H)));
 const old=exp(mean([log(G),log(H)])),oldn=exp(mean([log(congr(A,G)),log(congr(A,H))]));
 logMeanFail=Math.max(logMeanFail,norm(sub(oldn,congr(A,old))));
 // Probe actual 3D covariance dynamics and log metric force close to S, q=0.
 const S=diag(.5,.8,1.3),q=randomSym(1e-4),dx=randomSym(1e-4),dp=randomSym(1e-4),X=add(S,dx),P=add(S,dp),gg=exp(q);
 const cd=sub(mul(inv(gg),P),mul(X,gg)),pred=sub(sub(dp,dx),add(mul(q,S),mul(S,q)));
 const V=unit(randomSym(.8)),ee=1e-5,energyQ=q=>{const g=exp(q);return .5*tr(add(mul(g,X),mul(inv(g),P)))};
 const grad=(energyQ(add(q,sc(V,ee)))-energyQ(sub(q,sc(V,ee))))/(2*ee);
 const gradPred=.5*dot(V,sub(add(mul(q,S),mul(S,q)),sub(dp,dx)));
 dthreeErr=Math.max(dthreeErr,norm(sub(cd,pred)),Math.abs(grad-gradPred));
}
for(let z=0;z<1000;z++){
 const A=intMat(),B=intMat(),L=intMat(),P=intMat();
 const jl=(A)=>dot(P,mul(A,L)),jr=(A)=>-dot(P,mul(L,A));
 const gl=(A)=>[mul(T(A),P),mul(A,L)],gr=(A)=>[sc(mul(P,T(A)),-1),sc(mul(L,A),-1)];
 const bracket=(a,b)=>dot(a[0],b[1])-dot(a[1],b[0]);
 assert(bracket(gl(A),gl(B))===jl(comm(A,B))&&bracket(gr(A),gr(B))===jr(comm(A,B))&&bracket(gl(A),gr(B))===0,"link moment maps");
 linkChecks+=3;
}
assert(linkInvariantErr<1e-10&&zeroWireErr<1e-20&&dthreeErr<1e-7&&logMeanFail>1e-4,"finite link nonlinear checks");
const result={linkChecks,linkInvariantErr,zeroWireErr,logMeanFail,dthreeErr,pairErr,balanceErr,purityErr,covarianceErr,inverseErr,energyErr,groupEnergyErr,pairSamples,merge,multiErr,volumeErr,fullRecoveryErr,covariantMultiErr,volumeCases,lockRuns,affineChecks,pairSpecErr,loopErr,transportErr,triangles};
console.log(JSON.stringify(result,null,2));
