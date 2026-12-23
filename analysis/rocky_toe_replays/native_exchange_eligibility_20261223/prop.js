
const A=(x,m='assert')=>{if(!x)throw Error(m)};
const key=(a,b,c)=>a+','+b+','+c, parse=k=>k.split(',').map(Number);
const C=n=>new Map([['0,0,0',BigInt(n)]]);
const X=i=>new Map([[key(...[0,1,2].map(k=>+(k===i))),1n]]);
function add(...ps){let q=new Map();for(let p of ps)for(let [k,v] of p){let t=(q.get(k)||0n)+v;if(t)q.set(k,t);else q.delete(k)}return q}
function scale(p,n){return new Map([...p].map(([k,v])=>[k,v*BigInt(n)]))}
function mul(a,b){let q=new Map();for(let [ka,va] of a)for(let [kb,vb] of b){let x=parse(ka),y=parse(kb),k=key(...x.map((v,i)=>v+y[i]));q.set(k,(q.get(k)||0n)+va*vb)}return new Map([...q].filter(([,v])=>v))}
function diff(a,i){let q=new Map();for(let [ka,va] of a){let x=parse(ka),v=x[i];if(v){x[i]--;q.set(key(...x),va*BigInt(v))}}return q}
const x=[0,1,2].map(X), S=add(...x), Fn=add(...x.map(z=>scale(mul(z,add(C(1),scale(z,-1))),12)),scale(mul(S,S),4));
const gn=x.map(z=>add(C(3),scale(z,-3),S)), Q=gn.reduce(mul,C(1)), K=add(C(6),scale(S,-1)), M=mul(Q,Fn);
let P=scale(M,4*54*54);
for(let i=0;i<3;i++){let v=add(scale(mul(diff(K,i),M),2),mul(K,diff(M,i)));P=add(P,scale(mul(mul(x[i],add(C(1),scale(x[i],-1))),mul(v,v)),-1))}
const bin=(n,r)=>{if(r<0||r>n)return 0n;let a=1n;for(let i=1;i<=r;i++)a=a*BigInt(n-i+1)/BigInt(i);return a};const fac=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
const D=[0,1,2].map(i=>Math.max(...[...P.keys()].map(k=>parse(k)[i]))), Ns=D.map(d=>d+1);let size=Ns.reduce((a,b)=>a*b), mulden=D.map(fac).reduce((a,b)=>a*b),idx=(i,j,k)=>(i*Ns[1]+j)*Ns[2]+k;
let B=Array(size).fill(0n);for(let i=0;i<Ns[0];i++)for(let j=0;j<Ns[1];j++)for(let k=0;k<Ns[2];k++){let c=0n;for(let [ky,val] of P){let v=parse(ky),t=[i,j,k],den=v.reduce((a,u,l)=>a*bin(D[l],u),1n),n=v.reduce((a,u,l)=>a*bin(t[l],u),1n);c+=val*n*(mulden/den)}B[idx(i,j,k)]=c}
let min=B.reduce((a,b)=>a<b?a:b);const initialNegative=B.filter(x=>x<0).length;
function split(B,ax){let left=B.slice(),right=B.slice(),d=D[ax],others=[0,1,2].filter(i=>i!==ax);for(let i=0;i<Ns[others[0]];i++)for(let j=0;j<Ns[others[1]];j++){let t=[0,0,0];t[others[0]]=i;t[others[1]]=j;let inds=Array.from({length:d+1},(_,s)=>{t[ax]=s;return idx(...t)}),row=inds.map(l=>B[l]);left[inds[0]]=row[0]*2n**BigInt(d);right[inds[d]]=row[d]*2n**BigInt(d);for(let r=1;r<=d;r++){row=row.slice(0,-1).map((v,k)=>v+row[k+1]);left[inds[r]]=row[0]*2n**BigInt(d-r);right[inds[d-r]]=row.at(-1)*2n**BigInt(d-r)}}return [left,right]}
let count=0,leaves=0,maxdepth=0,fail=0;const H=64n,totdeg=Math.max(...[...P.keys()].map(k=>parse(k).reduce((a,b)=>a+b)));let neg=0n;for(let [k,v] of P)if(v<0n){let n=parse(k).reduce((a,b)=>a+b);A(n>=3);neg-=v*H**BigInt(totdeg-n)}let pos=(P.get('2,0,0'))*H**BigInt(totdeg-2);A(neg<pos);const originBoundRatio=Number(neg)/Number(pos);A(P.get('2,0,0')===P.get('0,2,0')&&P.get('2,0,0')===P.get('0,0,2'));let originCert=0;
function rec(b,d,orig=true){count++;if(orig && d===18){originCert++;return;}if(b.every(v=>v>=0)){leaves++;maxdepth=Math.max(maxdepth,d);return}if(d>18){fail++;return}let ax=d%3;let c=split(b,ax);rec(c[0],d+1,orig);rec(c[1],d+1,false)}
rec(B,0);A(fail===0 && leaves===18 && originCert===1);const bern={D,initialNegative,count,leaves,maxdepth,fail,originCert,originBoundRatio};



function bands(k,scale=true){
 let s=k.map(Math.sin),w=k.map(t=>1-Math.cos(t)),S=w.reduce((a,b)=>a+b),G=w.map(x=>1-x/2+S/6),Q=G.reduce((a,b)=>a*b),R=1-S/12,d=s.concat(S/Math.sqrt(3)),E=Math.hypot(...d);
 return {E:E*(scale?R*Q:1),n:d.map(x=>x/E),Q,R,F:E*E}
}
function response(L,q){
 let N=L**3,chi=0,f=0,chi0=0,f0=0,dc=0,dc0=0,chiOm=0,minD=Infinity,weight=0;
 const ang=j=>2*Math.PI*(j+.5)/L;
 for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let l=0;l<L;l++){
  let k=[ang(i),ang(j),ang(l)],kp=k.map((x,i)=>x+q[i]),km=k.map((x,i)=>x-q[i]),a=bands(k),b=bands(kp),c=bands(km),a0=bands(k,false),b0=bands(kp,false),c0=bands(km,false);
  let dot=a.n.reduce((s,r,i)=>s+r*b.n[i],0),dotm=a.n.reduce((s,r,i)=>s+r*c.n[i],0),W=Math.max(0,1-dot),D=a.E+b.E,D0=a0.E+b0.E;
  A(D>0 && D0>0 && D<=D0+1e-12); minD=Math.min(minD,D);weight+=W;
  chi+=2*W/D;f+=2*W*D;chi0+=2*W/D0;f0+=2*W*D0;chiOm+=2*W*D/(D*D+1);
  dc+=4*a.E-2*b.E*dot-2*c.E*dotm;
  dc0+=4*a0.E-2*b0.E*dot-2*c0.E*dotm;
 }
 for(let z of [chi,chi0])A(z>0);A(chi>=chi0-1e-10&&f<=f0+1e-10);
 A(Math.abs(dc-f)<1e-8*N&&Math.abs(dc0-f0)<1e-8*N);
 let t=bands(q),bareRatio=t.R*t.R*t.Q,screen=[];
 for(let g of [0.1,0.5,1,2,10]){
  let Cu=g*g*t.Q/t.F,Cv=bareRatio*Cu,u=Cu/(1+Cu*chi/N),v=Cv/(1+Cv*chi/N);
  A(v/u>=bareRatio-1e-12&&v/u<1+1e-12);
  screen.push({g,ratio:v/u,Cu,Cv,screenedU:u,screenedV:v})
 }
 return {L,q,chi:chi/N,chiUnscaled:chi0/N,chiRatio:chi/chi0,chiOmega1:chiOm/N,f:f/N,fUnscaled:f0/N,fRatio:f/f0,sumRuleResidual:Math.abs(dc-f)/N,weight:weight/N,minD,bareRatio,screen}
}
let rows=[];for(let L of [8,16,32])for(let q of [[Math.PI,0,0],[Math.PI,Math.PI,Math.PI],[2*Math.PI/L,0,0],[2*Math.PI/L,2*Math.PI/L,2*Math.PI/L]])rows.push(response(L,q));

/* Approximate selfdual matching: rigorous Taylor tail plus independent samples. */
let approximants=[];for(let deg of [2,4,8,16,32]){
 let uMax=11/27,err=(27/32)*uMax**(deg+1),deriv=.5*((deg+1)*uMax**deg/(1-uMax)+uMax**(deg+1)/(1-uMax)**2),maxError=0,sum=0,samples=0,minP=1;
 for(let i=0;i<=24;i++)for(let j=i;j<=24;j++)for(let l=j;l<=24;l++){
  let k=[i,j,l].map(a=>a*Math.PI/24),m=bands(k);if(!m.F)continue;
  let u=1-m.Q,coeff=.5,p=1;for(let n=1;n<=deg;n++){p-=coeff*u**n;coeff*=((n-.5)/(n+1))}
  let exact=m.R*Math.sqrt(m.Q*m.F),approx=m.R*p*Math.sqrt(m.F);A(p>=Math.sqrt(m.Q)-1e-12);minP=Math.min(minP,p);let e=approx-exact;A(e<=Math.sqrt(12)*err+1e-12);maxError=Math.max(maxError,e);samples++;
 }
 approximants.push({degree:deg,range:3*deg+2,maxEnergyError:maxError,uniformEnergyErrorBound:Math.sqrt(12)*err,groupVelocityExcessBound:(Math.sqrt(3)+.5)*err+18*deriv,minP,samples})
}
console.log(JSON.stringify({bern,approximants,responseRows:rows},null,2));