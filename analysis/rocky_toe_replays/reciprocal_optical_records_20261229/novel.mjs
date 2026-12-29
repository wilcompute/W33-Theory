// Spin-j Lorentz-filter spherical design and qutrit record geometry.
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
const designs=[{name:"antipodal",pts:[[0,0,1],[0,0,-1]],t:1},{name:"tetra",pts:tetra,t:2},{name:"octa",pts:octa,t:3},{name:"cube",pts:cube,t:3},{name:"icosa",pts:icosa,t:5},{name:"dodeca",pts:dodeca,t:5}];
let maxComplete=0,minFailed=Infinity,designCases=[];
for(const {name,pts,t} of designs)for(const eta of [.15,.5,.9])for(let N=1;N<=6;N++){
 let d=N+1,M=zero(d),L=lambda(N,eta);
 for(const n of pts){let A=sym(boost(2*eta,n),N);M=madd(M,mscale(A,1/(pts.length*L)))}
 let err=mdiff(M,ident(d));
 if(N<=t){maxComplete=Math.max(maxComplete,err);assert(err<1e-11,"complete "+name+" "+N)}
 else {minFailed=Math.min(minFailed,err);assert(err>1e-12,"failed-design negative control "+name+" "+N)}
 designCases.push({name,eta,d,valid:N<=t,residual:err,lambda:L});
}
let orthoErr=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++){let dot=tetra[i].reduce((s,v,k)=>s+v*tetra[j][k],0);orthoErr=Math.max(orthoErr,Math.abs((1+3*dot)/4-(i===j?1:0)))}
assert(orthoErr<1e-14,"tetra tight frame");
let seed=20261229,rnd=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/4294967296};
const randn=()=>{let z=2*rnd()-1,phi=2*Math.PI*rnd();return [Math.sqrt(1-z*z)*Math.cos(phi),Math.sqrt(1-z*z)*Math.sin(phi),z]};
let multErr=0;
for(let j=0;j<500;j++){let N=1+j%6,A=boost(.3*rnd(),randn()),B=boost(.3*rnd(),randn());multErr=Math.max(multErr,mdiff(sym(mm(A,B),N),mm(sym(A,N),sym(B,N))))}
assert(multErr<1e-10,"representation composition");
const minus=mscale(ident(2),-1),central=[];
for(let N=1;N<=6;N++){let err=mdiff(sym(minus,N),mscale(ident(N+1),(-1)**N));assert(err<1e-14,"spin sign");central.push({d:N+1,sign:(-1)**N,residual:err})}
const rotate=(n,a,b)=>{let x=Math.cos(a)*n[0]-Math.sin(a)*n[1],y=Math.sin(a)*n[0]+Math.cos(a)*n[1],z=n[2];return [Math.cos(b)*x+Math.sin(b)*z,y,-Math.sin(b)*x+Math.cos(b)*z]};
let history=[],maxSym=0,maxDet=0,maxH=0;
for(const m of [1,2,4,6,7])for(const policy of [0,1]){
 let eta=Array.from({length:m},(_,j)=>.2+.04*(j%3)),M=eta.reduce((a,e)=>a*lambda(2,e),1),mass=0,Gmean=0,rec=0,paths=0;
 function dfs(g,R,p,k,hist){
   if(k===m){paths++;const x=frob2(g)/2,r=Math.acosh(Math.max(1,x)),h=(4*x*x-1)/3,pborn=h/(4**m*M);
    maxSym=Math.max(maxSym,mdiff(R,sym(g,2)));
    maxDet=Math.max(maxDet,abs(add(det3(R),z(-1))));
    maxH=Math.max(maxH,Math.abs(frob2(R)/3-h),Math.abs(p-pborn));
    mass+=p;Gmean+=p/h;rec+=Math.exp(-2*r)/(4**m*M);return;}
   let axes=tetra.map(n=>policy?rotate(n,(hist%17)*.39,k*.31):n),e=eta[k],L=lambda(2,e),old=frob2(R);
   for(let i=0;i<4;i++){let B=boost(e,axes[i]),G=mm(B,g),S=mm(sym(B,2),R);dfs(G,S,p*frob2(S)/(old*4*L),k+1,4*hist+i)}
 }
 dfs(ident(2),ident(3),1,0,0);
 assert(Math.abs(mass-1)<1e-10 &&Math.abs(Gmean-1/M)<1e-10,"record law");
 history.push({m,policy,paths,mass,Gmean,prediction:1/M,rec});
}
assert(maxH<1e-10&&maxSym<1e-10&&maxDet<1e-10,"record matrix checks");
function erfc(x){if(x<0)return 2-erfc(-x);let t=1/(1+.5*x);return t*Math.exp(-x*x-1.26551223+t*(1.00002368+t*(.37409196+t*(.09678418+t*(-.18628806+t*(.27886807+t*(-1.13520398+t*(1.48851587+t*(-.82215223+t*.17087277)))))))))}
const limit=(N,T)=>{let t=T/6;return .5*((N+1)*erfc((N+1)*Math.sqrt(t))-(N-1)*Math.exp(-4*N*t)*erfc((N-1)*Math.sqrt(t)))};
const radial=[];
const samples=12000;
for(const T of [.5,2,6])for(const m of [16,64,256,1024])for(const pol of [0,1,2]){
 const eta=Math.sqrt(T/m),c=Math.cosh(eta),s=Math.sinh(eta),L=lambda(2,eta)**m;
 let sum=0,sum2=0,rm=0,hmean=0;
 for(let j=0;j<samples;j++){
   let x=1,hist=0;
   for(let k=0;k<m;k++){
     let i=Math.floor(4*rnd()),u=0;
     if(pol===0)u=tetra[i][2]; // Z axis relative to Cartesian tetra: +/-1/sqrt3
     else if(pol===1)u=i===0?1:-1/3; // radial axis aligned with a vertex
     else {let sgn=(hist%2===0?1:-1);u=sgn*(i===0?1:-1/3);hist=hist*4+i;hist%=65521;}
     x=Math.max(1,c*x+s*Math.sqrt(Math.max(0,x*x-1))*u);
   }
   let r=Math.acosh(x),p=Math.exp(-2*r)/L;sum+=p;sum2+=p*p;rm+=r;hmean+=(4*x*x-1)/3/L;
 }
 let mean=sum/samples,SE=Math.sqrt(Math.max(0,(sum2/samples-mean*mean)/(samples-1)));
 radial.push({T,m,policy:pol,samples,mean,SE,limit:limit(2,T),zscore:(mean-limit(2,T))/SE,meanR:rm/samples,normHsample:hmean/samples});
}
const limits=[];for(let N=1;N<=6;N++)for(let T of [.1,.5,1,2,6,12])limits.push({N,d:N+1,T,recovery:limit(N,T),G:Math.exp(-N*(N+2)*T/6)});

const choi=[];
for(const eta of [.01,.15,.5,.9,1.5,3,6]){
 const L=lambda(2,eta),Ks=tetra.map(n=>mscale(sym(boost(eta,n),2),1/Math.sqrt(4*L)));
 const G=Ks.map(a=>Ks.map(b=>a.flat().reduce((s,v,k)=>add(s,mul(conj(v),b.flat()[k])),z()).map(x=>x/3)));
 const F=(2*Math.cosh(eta)+1)/(3*(2*Math.cosh(eta)-1)),b=(F-.25)/3;
 let err=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++)err=Math.max(err,abs(add(G[i][j],z(-(i===j?.25:b)))));
 assert(err<1e-10 && F>1/3 && F<1,"choi tetra Gram");
 choi.push({eta,F,triplet:(1-F)/3,residual:err});
}

const out={choi,designs:{cases:designCases,maxComplete,minFailed,orthoErr,multErr,central},records:{history,totalPaths:history.reduce((a,b)=>a+b.paths,0),maxSym,maxDet,maxH},weak:{radial,limits,samplesTotal:radial.length*samples}};
if(typeof console!=="undefined")console.log(JSON.stringify(out,null,2));
