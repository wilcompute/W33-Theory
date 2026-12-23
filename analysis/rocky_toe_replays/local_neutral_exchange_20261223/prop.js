
const A=(x,m='assert')=>{if(!x)throw Error(m)};
const key=(a,b,c)=>a+','+b+','+c, parse=k=>k.split(',').map(Number);
const C=n=>new Map([['0,0,0',BigInt(n)]]);
const X=i=>new Map([[key(...[0,1,2].map(k=>+(k===i))),1n]]);
function add(...ps){let q=new Map();for(let p of ps)for(let [k,v] of p){let t=(q.get(k)||0n)+v;if(t)q.set(k,t);else q.delete(k)}return q}
function scale(p,n){return new Map([...p].map(([k,v])=>[k,v*BigInt(n)]))}
function mul(a,b){let q=new Map();for(let [ka,va] of a)for(let [kb,vb] of b){let x=parse(ka),y=parse(kb),k=key(...x.map((v,i)=>v+y[i]));q.set(k,(q.get(k)||0n)+va*vb)}return new Map([...q].filter(([,v])=>v))}
function diff(a,i){let q=new Map();for(let [ka,va] of a){let x=parse(ka),v=x[i];if(v){x[i]--;q.set(key(...x),va*BigInt(v))}}return q}
const x=[0,1,2].map(X), S=add(...x), Fn=add(...x.map(z=>scale(mul(z,add(C(1),scale(z,-1))),12)),scale(mul(S,S),4));
const gn=x.map(z=>add(C(3),scale(z,-3),S)), Q=gn.reduce(mul,C(1)), K=mul(add(C(6),scale(S,-1)),Q);
let P=scale(Fn,12*162*162);
for(let i=0;i<3;i++){let v=add(scale(mul(diff(K,i),Fn),2),mul(K,diff(Fn,i)));P=add(P,scale(mul(mul(x[i],add(C(1),scale(x[i],-1))),mul(v,v)),-1))}
const bin=(n,r)=>{if(r<0||r>n)return 0n;let a=1n;for(let i=1;i<=r;i++)a=a*BigInt(n-i+1)/BigInt(i);return a};const fac=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a};
const D=[0,1,2].map(i=>Math.max(...[...P.keys()].map(k=>parse(k)[i]))), Ns=D.map(d=>d+1);let size=Ns.reduce((a,b)=>a*b), mulden=D.map(fac).reduce((a,b)=>a*b),idx=(i,j,k)=>(i*Ns[1]+j)*Ns[2]+k;
let B=Array(size).fill(0n);for(let i=0;i<Ns[0];i++)for(let j=0;j<Ns[1];j++)for(let k=0;k<Ns[2];k++){let c=0n;for(let [ky,val] of P){let v=parse(ky),t=[i,j,k],den=v.reduce((a,u,l)=>a*bin(D[l],u),1n),n=v.reduce((a,u,l)=>a*bin(t[l],u),1n);c+=val*n*(mulden/den)}B[idx(i,j,k)]=c}
let min=B.reduce((a,b)=>a<b?a:b);const initialNegative=B.filter(x=>x<0).length;
function split(B,ax){let left=B.slice(),right=B.slice(),d=D[ax],others=[0,1,2].filter(i=>i!==ax);for(let i=0;i<Ns[others[0]];i++)for(let j=0;j<Ns[others[1]];j++){let t=[0,0,0];t[others[0]]=i;t[others[1]]=j;let inds=Array.from({length:d+1},(_,s)=>{t[ax]=s;return idx(...t)}),row=inds.map(l=>B[l]);left[inds[0]]=row[0]*2n**BigInt(d);right[inds[d]]=row[d]*2n**BigInt(d);for(let r=1;r<=d;r++){row=row.slice(0,-1).map((v,k)=>v+row[k+1]);left[inds[r]]=row[0]*2n**BigInt(d-r);right[inds[d-r]]=row.at(-1)*2n**BigInt(d-r)}}return [left,right]}
let count=0,leaves=0,maxdepth=0,fail=0;const H=64n,totdeg=Math.max(...[...P.keys()].map(k=>parse(k).reduce((a,b)=>a+b)));let neg=0n;for(let [k,v] of P)if(v<0n){let n=parse(k).reduce((a,b)=>a+b);A(n>=3);neg-=v*H**BigInt(totdeg-n)}let pos=(P.get('2,0,0'))*H**BigInt(totdeg-2);A(neg<pos);const originBoundRatio=Number(neg)/Number(pos);A(P.get('2,0,0')===P.get('0,2,0')&&P.get('2,0,0')===P.get('0,0,2'));let originCert=0;
function rec(b,d,orig=true){count++;if(orig && d===18){originCert++;return;}if(b.every(v=>v>=0)){leaves++;maxdepth=Math.max(maxdepth,d);return}if(d>18){fail++;return}let ax=d%3;let c=split(b,ax);rec(c[0],d+1,orig);rec(c[1],d+1,false)}
rec(B,0);A(fail===0 && originCert===1 && leaves===18);

/* Numeric independent common-dispersion and reciprocity checks. */
let residual=0, vMax=0, bareVMax=0, samples=0,qmin=1,rmin=1,staticCorners=[];
function calc(k,Ruse=true){
 let s=k.map(Math.sin),w=k.map(t=>1-Math.cos(t)),S=w.reduce((x,y)=>x+y),G=w.map(x=>1-x/2+S/6),Q=G.reduce((x,y)=>x*y),F=s.reduce((x,y)=>x+y*y,0)+S*S/3,R=Ruse?1-S/12:1;
 let p=k.map(t=>2*Math.sin(t/2)), U=G.map(t=>Q/t), V=U.map(t=>R*R*Q*t);
 if(F<1e-20)return {Q,R,F,v:0};
 let dF=k.map((x,i)=>2*s[i]*(Math.cos(x)+S/3)),dQ=k.map((x,i)=>Q*s[i]*(G.reduce((x,y)=>x+1/y,0)/6-1/(2*G[i]))),dR=s.map(z=>Ruse?-z/12:0);
 let vv=k.map((x,i)=>(dR[i]*Q+R*dQ[i])*Math.sqrt(F)+R*Q*dF[i]/(2*Math.sqrt(F)));
 // Dynamical matrix projected to transverse plane: product U_t C^T V_t C.
 let pn=Math.hypot(...p),n=p.map(z=>z/pn),j=n.map(Math.abs).indexOf(Math.min(...n.map(Math.abs))),e=[0,0,0];e[j]=1;
 function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]}
 let b=cross(n,e),bn=Math.hypot(...b);b=b.map(z=>z/bn);let c=cross(n,b),basis=[b,c];
 const proj=(D,i,j)=>basis[i].reduce((a,z,l)=>a+z*D[l]*basis[j][l],0);
 let a=proj(U,0,0),bb=proj(U,0,1),d=proj(U,1,1),aa=proj(V,0,0),bbb=proj(V,0,1),dd=proj(V,1,1);
 let dyn=[pn*pn*(a*dd-bb*bbb),pn*pn*(-a*bbb+bb*aa),pn*pn*(bb*dd-d*bbb),pn*pn*(-bb*bbb+d*aa)],target=(R*Q)**2*F;
 residual=Math.max(residual,...dyn.map((z,i)=>Math.abs(z-(i===0||i===3?target:0))));
 return {Q,R,F,v:Math.hypot(...vv),staticRatio:R*R*Q}
}
for(let i=0;i<=40;i++)for(let j=i;j<=40;j++)for(let k=j;k<=40;k++){let mom=[i,j,k].map(t=>Math.PI*t/40),a=calc(mom),b=calc(mom,false);qmin=Math.min(qmin,a.Q);rmin=Math.min(rmin,a.R);vMax=Math.max(vMax,a.v);bareVMax=Math.max(bareVMax,b.v);samples++}
A(residual<1e-11 && vMax<=1+1e-12 && bareVMax>1.1);A(Math.abs(qmin-16/27)<1e-12&&rmin===.5);
for(let r=1;r<=3;r++){let a=calc([0,1,2].map(i=>i<r?Math.PI:0));staticCorners.push({active:r,staticRatio:a.staticRatio,commonGap:a.R*a.Q*Math.sqrt(a.F)})}
// Every finite hopping path of <=5 links has integer flux divergence at endpoints.
// This covers all monomials from the symmetrized R G1 G2 G3 H_W expansion.
let paths=0;function walk(seq){
 let q=[0,0,0],div=new Map();
 function put(x,v){let k=x.join(',');div.set(k,(div.get(k)||0)+v)}
 for(let a of seq){put(q,1);let i=Math.abs(a)-1;q[i]+=Math.sign(a);put(q,-1)}
 let expected=new Map();expected.set('0,0,0',1);expected.set(q.join(','),(expected.get(q.join(','))||0)-1);
 for(let k of new Set([...div.keys(),...expected.keys()]))A((div.get(k)||0)===(expected.get(k)||0));paths++;
 if(seq.length<5)for(let a of [-3,-2,-1,1,2,3])walk(seq.concat(a))
}walk([]);
const result={bernstein:{degree:D,initialNegative,count,leaves,maxdepth,fail,originCert,originBoundRatio},samples,sameDispersionResidual:residual,qmin,rmin,vMax,bareVMax,staticCorners,gaugePathDivergenceChecks:paths};
console.log(JSON.stringify(result,null,2));
