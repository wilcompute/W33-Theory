// Directional completeness vs covariance, exact 10-node design and finite exchange damping.
const assert=(x,m)=>{if(!x)throw Error(m)};
const z=(r=0,i=0)=>[r,i], add=(a,b)=>[a[0]+b[0],a[1]+b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], conj=a=>[a[0],-a[1]],sc=(a,k)=>[a[0]*k,a[1]*k],abs=a=>Math.hypot(...a);
const cpow=(a,n)=>{let r=z(1);for(let j=0;j<n;j++)r=mul(r,a);return r};
const zero=n=>Array.from({length:n},()=>Array.from({length:n},()=>z()));
const ident=n=>{let a=zero(n);for(let i=0;i<n;i++)a[i][i]=z(1);return a};
const mm=(a,b)=>{let n=a.length,c=zero(n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)c[i][j]=add(c[i][j],mul(a[i][k],b[k][j]));return c};
const dagger=a=>a.map((r,i)=>r.map((_,j)=>conj(a[j][i])));
const mscale=(a,k)=>a.map(r=>r.map(v=>sc(v,k)));
const madd=(a,b)=>a.map((r,i)=>r.map((v,j)=>add(v,b[i][j])));
const mdiff=(a,b)=>Math.max(...a.flatMap((r,i)=>r.map((v,j)=>abs(add(v,sc(b[i][j],-1))))));
const frob2=a=>a.flat().reduce((s,v)=>s+v[0]**2+v[1]**2,0);
const det2=a=>add(mul(a[0][0],a[1][1]),sc(mul(a[0][1],a[1][0]),-1));
const det3=a=>{let out=z();for(let i=0;i<3;i++)out=add(out,sc(mul(a[0][i],add(mul(a[1][(i+1)%3],a[2][(i+2)%3]),sc(mul(a[1][(i+2)%3],a[2][(i+1)%3]),-1))),1));return out};
const C=(n,k)=>{if(k<0||k>n)return 0;let a=1;for(let j=1;j<=k;j++)a*= (n-j+1)/j;return a};
function sym(A,N){
 let d=N+1,M=zero(d);
 for(let k=0;k<=N;k++)for(let l=0;l<=N;l++){
  let s=z();
  for(let r=0;r<=N-k;r++){
   let v=l-r;if(v<0||v>k)continue;
   let p=mul(mul(cpow(A[0][0],N-k-r),cpow(A[1][0],r)),mul(cpow(A[0][1],k-v),cpow(A[1][1],v)));
   s=add(s,sc(p,C(N-k,r)*C(k,v)));
  }
  M[l][k]=sc(s,Math.sqrt(C(N,k)/C(N,l)));
 }
 return M;
}
const norm=x=>{let d=Math.hypot(...x);return x.map(v=>v/d)};
const boost=(eta,n)=>{const c=Math.cosh(eta/2),s=Math.sinh(eta/2);return [[z(c+s*n[2]),z(s*n[0],-s*n[1])],[z(s*n[0],s*n[1]),z(c-s*n[2])]]};
const lambda=(N,eta)=>Array.from({length:N+1},(_,k)=>Math.exp(eta*(N-2*k))).reduce((a,b)=>a+b)/(N+1);
const signs=[-1,1], tetra=signs.flatMap(a=>signs.map(b=>norm([a,b,a*b]))),cube=signs.flatMap(a=>signs.flatMap(b=>signs.map(c=>norm([a,b,c]))));
const octa=Array.from({length:3},(_,a)=>signs.map(s=>Array.from({length:3},(_,j)=>j===a?s:0))).flat();
const phi=(1+Math.sqrt(5))/2;
const cyclic=(a,b)=>[[0,a,b],[b,0,a],[a,b,0]];
const icosa=signs.flatMap(a=>signs.flatMap(b=>cyclic(a,b*phi))).map(norm);
const dodeca=cube.concat(signs.flatMap(a=>signs.flatMap(b=>cyclic(a/phi,b*phi))).map(norm));

const ten=[{n:[0,0,1],w:1/12},{n:[0,0,-1],w:1/12}];
for(let pole of [-1,1])for(let k=0;k<4;k++){
 const a=k*Math.PI/2+(pole===1?0:Math.PI/4);
 ten.push({n:[2*Math.cos(a)/Math.sqrt(5),2*Math.sin(a)/Math.sqrt(5),pole/Math.sqrt(5)],w:5/48});
}
const df=n=>{let x=1;for(let i=n;i>=1;i-=2)x*=i;return x};
const sphereMoment=(a,b,c)=>[a,b,c].some(k=>k%2)?0:df(a-1)*df(b-1)*df(c-1)/df(a+b+c+1);
let momentErr=0,momentCount=0,maxDegree5=0;
for(let a=0;a<=5;a++)for(let b=0;b<=5-a;b++)for(let c=0;c<=5-a-b;c++){
 let m=ten.reduce((s,o)=>s+o.w*o.n[0]**a*o.n[1]**b*o.n[2]**c,0),e=Math.abs(m-sphereMoment(a,b,c));
 if(a+b+c<=4){momentErr=Math.max(momentErr,e);momentCount++}else maxDegree5=Math.max(maxDegree5,e);
}
assert(momentErr<1e-14&&maxDegree5>.01,"ten moments");
const weighted=pts=>pts.map(n=>({n,w:1/pts.length}));
const pts=[{name:"antipodal",p:weighted([[0,0,1],[0,0,-1]]),t:1},{name:"tetra",p:weighted(tetra),t:2},{name:"octa",p:weighted(octa),t:3},{name:"cube",p:weighted(cube),t:3},{name:"ten",p:ten,t:4},{name:"icosa",p:weighted(icosa),t:5},{name:"dodeca",p:weighted(dodeca),t:5}];
const rotate=(n,a,b)=>{let x=Math.cos(a)*n[0]-Math.sin(a)*n[1],y=Math.sin(a)*n[0]+Math.cos(a)*n[1],z=n[2];return [Math.cos(b)*x+Math.sin(b)*z,y,-Math.sin(b)*x+Math.cos(b)*z]};
function kraus(N,eta,P){const L=lambda(N,eta);return P.map(o=>mscale(sym(boost(eta,o.n),N),Math.sqrt(o.w/L)))}
function channel(ks,A){let R=zero(A.length);for(const K of ks)R=madd(R,mm(mm(K,A),dagger(K)));return R;}
function choi(N,eta,P){let d=N+1,R=zero(d*d);for(const K of kraus(N,eta,P)){
 let v=K.flat();for(let i=0;i<v.length;i++)for(let j=0;j<v.length;j++)R[i][j]=add(R[i][j],sc(mul(v[i],conj(v[j])),1/d));
}return R}
let maxTP=0,maxCov=0,minNoncov=Infinity,tests=[];
for(const D of pts)for(const eta of [.15,.5,.9])for(let N=1;N<=Math.min(5,D.t);N++){
 const K=kraus(N,eta,D.p),sum=K.reduce((s,k)=>madd(s,mm(dagger(k),k)),zero(N+1)),err=mdiff(sum,ident(N+1));
 maxTP=Math.max(maxTP,err);assert(err<1e-11,"TP");
 const J=choi(N,eta,D.p);let diff=0;
 for(const [a,b] of [[.43,.71],[1.24,.51],[.19,2.01]]){const Q=D.p.map(o=>({n:rotate(o.n,a,b),w:o.w}));diff=Math.max(diff,mdiff(J,choi(N,eta,Q)))}
 if(2*N<=D.t){maxCov=Math.max(maxCov,diff);assert(diff<1e-12,"isotropy")}
 else {minNoncov=Math.min(minNoncov,diff);assert(diff>1e-10,"anisotropic negative control")}
 tests.push({design:D.name,d:N+1,eta,TP:err,covariance:2*N<=D.t,rotationChoiDifference:diff});
}
function coherent(N,n){
 let a=Math.sqrt(Math.max(0,(1+n[2])/2)),b;
 if(a>1e-12)b=z(n[0]/(2*a),n[1]/(2*a));else b=z(1);
 return Array.from({length:N+1},(_,k)=>sc(mul(cpow(z(a),N-k),cpow(b,k)),Math.sqrt(C(N,k))));
}
const outer=v=>v.map(x=>v.map(y=>mul(x,conj(y))));
const inner=(a,b)=>a.reduce((s,x,k)=>add(s,mul(conj(x),b[k])),z());
const mv=(M,v)=>M.map(r=>r.reduce((s,x,k)=>add(s,mul(x,v[k])),z()));
function survival(N,eta,P,u){
 const ket=coherent(N,u),K=kraus(N,eta,P);return K.reduce((s,k)=>s+abs(inner(ket,mv(k,ket)))**2,0)
}
const surv=[];
for(const eta of [.01,.03,.1,.25,.5,.9,1.5]){
 const v=tetra[0],nv=v.map(x=>-x),axis=[0,0,1],L=lambda(2,eta),c=Math.cosh(eta/2),s=Math.sinh(eta/2);
 const plus=survival(2,eta,weighted(tetra),v),minus=survival(2,eta,weighted(tetra),nv),p=16*c*s**3/(9*L);
 const cubeDiff=survival(2,eta,weighted(cube),v)-survival(2,eta,weighted(cube),axis),q=4*s**4/(27*L);
 const tenDiff=survival(2,eta,ten,v)-survival(2,eta,ten,nv);
 assert(Math.abs(plus-minus-p)<1e-12&&Math.abs(cubeDiff-q)<1e-12&&Math.abs(tenDiff)<1e-12,"survival formula");
 surv.push({eta,tetraContrast:plus-minus,pred:p,tetraScale:(plus-minus)/eta**3,cubeContrast:cubeDiff,cubePred:q,cubeScale:cubeDiff/eta**4,tenContrast:tenDiff});
}
const Jz=zero(3),Jp=zero(3);Jz[0][0]=z(1);Jz[2][2]=z(-1);Jp[0][1]=z(Math.SQRT2);Jp[1][2]=z(Math.SQRT2);
const Jm=dagger(Jp),Jx=mscale(madd(Jp,Jm),.5),Jy=madd(Jp.map(r=>r.map(v=>mul(v,z(0,-.5)))),Jm.map(r=>r.map(v=>mul(v,z(0,.5)))));
const Js=[Jx,Jy,Jz],Qs=[];for(let i=0;i<3;i++)for(let j=i;j<3;j++)Qs.push(madd(mscale(madd(mm(Js[i],Js[j]),mm(Js[j],Js[i])),.5),mscale(ident(3),i===j?-2/3:0)));
const rates=c=>[(2*c*c+2*c-1)/(4*c*c-1),(2*c*c+6*c+7)/(5*(4*c*c-1))];
const ray=v=>v.flat();
let maxMode=0,maxChoi=0,modeRows=[];
for(const eta of [.01,.03,.1,.25,.5,.8,1,1.5,2,3,5]){
 const c=Math.cosh(eta),s=Math.sinh(eta),a=c-1,L=lambda(2,eta),[l1,l2]=rates(c);
 const C0=((1+2*c)/3)**2/L,C1=2*s*s/(9*L),C2=2*a*a/(45*L);
 assert(C0>0&&C1>0&&C2>0&&Math.abs(C0+3*C1+5*C2-1)<1e-14,"Choi sectors");
 let mode=0,cho=0;
 for(const design of [ten,weighted(icosa)]){
  const K=kraus(2,eta,design),C=choi(2,eta,design);
  for(const J of Js){mode=Math.max(mode,mdiff(channel(K,J),mscale(J,l1)));let v=ray(J);cho=Math.max(cho,...mv(C,v).map((x,k)=>abs(add(x,sc(v[k],-C1)))))}
  for(const Q of Qs){mode=Math.max(mode,mdiff(channel(K,Q),mscale(Q,l2)));let v=ray(Q);cho=Math.max(cho,...mv(C,v).map((x,k)=>abs(add(x,sc(v[k],-C2)))))}
  let v=ray(ident(3));cho=Math.max(cho,...mv(C,v).map((x,k)=>abs(add(x,sc(v[k],-C0)))));
 }
 maxMode=Math.max(maxMode,mode);maxChoi=Math.max(maxChoi,cho);
 assert(mode<1e-11&&cho<1e-11&&l1**3>l2,"mode law");
 modeRows.push({eta,l1,l2,ratio:Math.log(l2)/Math.log(l1),C0,C1,C2,modeResidual:mode,choiResidual:cho});
}
const finite=[];
for(const T of [.2,1,4])for(const m of [1,2,4,16,64,256,1024,4096]){
 const eta=Math.sqrt(T/m),[l1,l2]=rates(Math.cosh(eta)),d1=Math.pow(l1,m),d2=Math.pow(l2,m),logcontrast=m*(Math.log(l2)-3*Math.log(l1)),pred=-(2/15)*T*T/m;
 assert(logcontrast<0,"finite tick");
 finite.push({T,m,eta,d1,d2,weak1:Math.exp(-T/3),weak2:Math.exp(-T),logcontrast,pred,ratio:logcontrast/pred});
}
function R(eta){let [a,b]=rates(Math.cosh(eta));return Math.log(b)/Math.log(a)}
const etaA=1.65,target=R(etaA);let lo=2.5,hi=20;assert(R(lo)>target&&R(hi)<target,"ratio bracket");
for(let k=0;k<80;k++){let m=(lo+hi)/2;if(R(m)>target)lo=m;else hi=m}
const etaB=(lo+hi)/2,collision={etaA,etaB,ratioA:target,ratioB:R(etaB)};
assert(Math.abs(collision.ratioA-collision.ratioB)<1e-13&&etaB-etaA>1,"noninjective ratio");

const equivalent=[];
for(const eta of [.1,.5,1,2,3,5,8,12]){
 const L=lambda(2,eta),s=Math.sinh(eta);let pair=[];
 for(const [name,points] of [["ten",ten],["ico",weighted(icosa)],["dodeca",weighted(dodeca)]]){
  let p=0,anti=0,maxPathErr=0;
  for(const a of points)for(const b of points){
   let dot=a.n.reduce((x,u,k)=>x+u*b.n[k],0);const ant=dot<-1+1e-12;
   if(ant){dot=-1;anti+=a.w*b.w}
   let x=1+s*s*(1+dot),r=Math.acosh(Math.max(1,x));p+=a.w*b.w*Math.exp(-2*r);
   if(eta<=5){let g=mm(boost(eta,b.n),boost(eta,a.n));maxPathErr=Math.max(maxPathErr,Math.abs(frob2(g)/2-x)/(1+x));}
  }
  pair.push({name,scaledRecovery:p,recovery:p/(L*L),anti,maxPathErr});
 }
 let err=0;if(eta<=8){let J=choi(2,eta,ten);for(const P of [weighted(icosa),weighted(dodeca)])err=Math.max(err,mdiff(J,choi(2,eta,P)));assert(err<1e-11,"same channel")}
 assert(Math.abs(pair[0].anti-1/72)<1e-14&&Math.abs(pair[1].anti-1/12)<1e-14&&Math.abs(pair[2].anti-1/20)<1e-14,"antipodal counting");
 equivalent.push({eta,channelDifference:eta<=8?err:null,pair,icoTenRatio:pair[1].scaledRecovery/pair[0].scaledRecovery});
}

const out={equivalent,ten:{momentCount,momentErr,maxDegree5,points:ten},covariance:{tests,maxTP,maxCov,minNoncov},survival:surv,modes:{rows:modeRows,maxMode,maxChoi},finite,collision};
if(typeof console!=="undefined")console.log(JSON.stringify(out,null,2));