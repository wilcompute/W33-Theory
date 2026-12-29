import assert from "node:assert/strict";
// Exact certificate on n=4 strong opposing-field quench.
let n=4,d=1<<n,u=["5414443256","2814151534","2814151534","2120008740","2814151534","1543037101","2120008740","1721602977","2814151534","2120008740","1543037101","1721602977","2120008740","1721602977","1721602977","2100158647"].map(BigInt),A=new Array(d*d).fill(0n),K=new Array(d*d).fill(0n),sq=x=>x*x;
// Integer matrices are 20 H0 and 20 (H1+11I). H0=-sum(X+2/5 ZZ+3/20 Z); H1=H0+4Z0.
for(let s=0;s<d;s++){let v=0n;for(let i=0;i<n;i++){let zi=BigInt(1-2*((s>>i)&1)),zj=BigInt(1-2*((s>>((i+1)%n))&1));v-=8n*zi*zj+3n*zi;A[s*d+(s^(1<<i))]=K[s*d+(s^(1<<i))]=-20n;}A[s*d+s]=v;K[s*d+s]=v+80n*BigInt(1-2*(s&1))+220n;}
const mv=(M,v)=>v.map((_,i)=>v.reduce((s,x,j)=>s+M[i*d+j]*x,0n)),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
let norm=dot(u,u),Au=mv(A,u),ray=dot(u,Au),num=Au.reduce((s,x,i)=>s+sq(x*norm-ray*u[i]),0n),den=400n*norm**3n;assert(num*10n**16n<den); // exact residual <1e-8
let threshold=-72n,L=A.map((x,i)=>x-(Math.floor(i/d)===i%d?threshold:0n)),prev=1n,piv=[];
for(let k=0;k<d;k++){let p=L[k*d+k];assert(p!==0n);piv.push(p*prev>0n?1:-1);for(let i=k+1;i<d;i++)for(let j=k+1;j<d;j++){let num=L[i*d+j]*p-L[i*d+k]*L[k*d+j];assert(num%prev===0n);L[i*d+j]=num/prev;}prev=p;}assert(piv.filter(x=>x<0).length===1);
assert(threshold*norm-ray>10n*norm); // ground separation > .5, normalized vector error <3e-8
// K=(H1+11I), positive and norm<22 from triangle norm, so complex exponent contracts in lower-half plane.
const t0=41819946n,y0=2614872n,scale=100000000n,R=80,D=20n*scale;
assert(t0*t0+y0*y0<scale*scale/4n);
let fac=[1n],dp=[1n],mom=[norm],zpow=[[1n,0n]],Ku=u;
for(let k=1;k<=R+1;k++){fac.push(fac[k-1]*BigInt(k));dp.push(dp[k-1]*D);Ku=mv(K,Ku);mom.push(dot(u,Ku));let [a,b]=zpow[k-1];zpow.push([-a*y0+b*t0,-a*t0-b*y0]);}
let ex=0n,ey=0n,dx=0n,dy=0n;for(let k=0;k<=R;k++){let f=fac[R]/fac[k]*dp[R-k],[a,b]=zpow[k];ex+=f*mom[k]*a;ey+=f*mom[k]*b;dx+=f*mom[k+1]*b;dy-=f*mom[k+1]*a;}
let dd=norm*fac[R]*dp[R],derd=20n*dd;
assert((ex*ex+ey*ey)*10n**10n<dd*dd); // Taylor |F|<1e-5
assert(dx*dx+dy*dy>4n*derd*derd); // Taylor |F'|>2
assert(2n*11n**81n*10n**30n<fac[81]); // exact exp Taylor tail < 1e-30
// State error <3e-8 gives F error <6e-8 and derivative <1.32e-6. Conservative 1e-6/1e-4.
// Therefore Rouché margin > r*(2-1e-4) - (1e-5+1e-6) - r²*22²/2 > .00018 for r=1e-4.
const rnum=1e-4, margin=rnum*(2-1e-4)-1.1e-5-rnum*rnum*22*22/2;
assert(20000n-1n-1100n-242n>18000n); // margin numerator on denominator 1e8
const rr=10000n, numPair=4n*(y0-rr)*scale,denPair=(t0+rr)**2n+(y0+rr)**2n;assert(numPair*100000n>59315n*denPair); // exact pair defect exceeds 0.59315
let result={n,scale:scale.toString(),u:u.map(String),threshold:threshold.toString(),inertia:piv,groundResidualBound:1e-8,rayleigh:Number(ray)/Number(20n*norm),groundDistanceBound:3e-8,z:[Number(t0)/Number(scale),-Number(y0)/Number(scale)],diskRadius:rnum,marginLower:margin,pairDefectLower:4*(Number(y0)/Number(scale)-rnum)/((Number(t0)/Number(scale)+rnum)**2+(Number(y0)/Number(scale)+rnum)**2),exactInteger:true};
console.log(JSON.stringify(result,null,2));
