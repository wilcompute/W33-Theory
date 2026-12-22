const A=require('node:assert/strict'), n=9, tau=2*Math.PI/n, ids=Array.from({length:n},(_,i)=>i), mod=(x,d)=>((x%d)+d)%d;
const good=[4,5],bad=[1,2,7,8],reject=[0,3,6],ls=ids.map(k=>2-2*Math.cos(tau*k)),lg=ls[4], dg=lg-ls[3],db=lg-ls[2];
const eK=k=>k%3===0?null:(k%3===1?mod((k-4)/3,3):mod(-(k-5)/3,3));
A.deepEqual(ids.map(eK),[null,2,1,null,0,0,null,1,2]);
const f=[0,1,-1],corr={1:[0,0,3],2:[0,6,0]};
let phases=0;
for(let k of ids.filter(k=>k%3))for(let j of [0,1,2]){
 let u=k%3===1?mod(-j,3):j;
 A.equal(mod(-k*u+corr[k%3][j],9),mod(f[j]+3*eK(k)*j,9));phases++;
}
// M=T X T† phase differences: (1,-2,1)=1+3*(0,-1,0).
A.deepEqual(f.map((x,j)=>mod(f[(j+1)%3]-x-1,9)),[0,6,0]);
// Fourier selection via mod-9 exponent: B maps Fourier state to edge Fourier mode.
let structural=0;
for(let m of [1,2,3,4])for(let k of good)for(let l of bad){
 if(m===1)A(![m,9-m].includes(mod(l-k,9))); structural++;
}
function diag(M){
 let a=M.map(r=>r.slice()),v=ids.map(i=>ids.map(j=>+(i===j)));
 for(let it=0;it<2000;it++){
  let p=0,q=1,max=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(a[i][j])>max){max=Math.abs(a[i][j]);p=i;q=j;}
  if(max<1e-14)break;
  let th=.5*Math.atan2(2*a[p][q],a[q][q]-a[p][p]),c=Math.cos(th),s=Math.sin(th);
  let app=a[p][p],aqq=a[q][q],apq=a[p][q];
  a[p][p]=c*c*app-2*s*c*apq+s*s*aqq;
  a[q][q]=s*s*app+2*s*c*apq+c*c*aqq;
  a[p][q]=a[q][p]=0;
  for(let j=0;j<n;j++)if(j!==p&&j!==q){let x=a[j][p],y=a[j][q];a[j][p]=a[p][j]=c*x-s*y;a[j][q]=a[q][j]=s*x+c*y;}
  for(let j=0;j<n;j++){let x=v[j][p],y=v[j][q];v[j][p]=c*x-s*y;v[j][q]=s*x+c*y;}
 }
 return ids.map(i=>({l:a[i][i],u:v.map(r=>r[i])})).sort((a,b)=>b.l-a.l);
}
function evalCase(m,eps,phi,beta){
 let L=ids.map(()=>ids.map(()=>0));
 for(let i of ids){let j=(i+1)%n,w=1+eps*Math.cos(tau*m*i+phi);L[i][i]+=w;L[j][j]+=w;L[i][j]-=w;L[j][i]-=w;}
 let modes=diag(L),h=1,Delta=1,F=[0,0,0],rej=0,Z=0,top=[0,0,0],tR=0,topMass=0,maxResidual=0;
 let E0=(Delta-Math.sqrt(Delta*Delta+4*h*h*modes[0].l))/2;
 for(let j of ids){
  let {l,u}=modes[j],root=Math.sqrt(Delta*Delta+4*h*h*Math.max(0,l)), p=(1+Delta/root)/2;
  for(let i of ids)maxResidual=Math.max(maxResidual,Math.abs(L[i].reduce((s,x,k)=>s+x*u[k],0)-l*u[i]));
  let ws=[Math.exp(-beta*((Delta-root)/2-E0)),Math.exp(-beta*((Delta+root)/2-E0))],pv=ws[0]*p+ws[1]*(1-p);
  Z+=ws[0]+ws[1];
  let norm=0;
  for(let k of ids){let re=u.reduce((x,z,i)=>x+z*Math.cos(tau*k*i),0)/3,im=u.reduce((x,z,i)=>x+z*Math.sin(tau*k*i),0)/3,w=re*re+im*im;
   norm+=w;let e=eK(k);
   if(e===null){rej+=pv*w;if(j<2)tR+=w;}
   else{F[e]+=pv*w;if(j<2)top[e]+=w;}
  }
  A(Math.abs(norm-1)<1e-12);
 }
 let acc=F.reduce((a,b)=>a+b,0),tAcc=top.reduce((a,b)=>a+b,0);
 let v=eps*lg,q=v<dg?(v/(dg-v))**2:Infinity, bnd=m===1&&v<dg&&v<db?(v*v/((dg-v)*(db-v)))**2:q;
 let condBound=q<1?bnd/(1-q):1;
 let empirical=(top[1]+top[2])/tAcc;
 A(maxResidual<1e-10);if(condBound<1)A(empirical<=condBound+1e-12);
 return {m,eps,phi,beta,thermalAccept:acc/Z,thermalError:(F[1]+F[2])/acc,thermalPhaseProb:F.map(x=>x/acc),coldPairConditionalError:empirical,coldPairBound:Math.min(1,condBound),residual:maxResidual};
}
const cases=[];for(let m of [1,2,3,4])for(let eps of [.005,.01,.02,.04,.08])for(let phi of [0,.37,1.11])cases.push(evalCase(m,eps,phi,80));
// Flux formula by direct ordering in the uniformly distributed gauge.
const flux=[];for(let p of [-.99,-.8,-.3,0,.3,.8,.99]){let Phi=p*Math.PI, l=ids.map(k=>({k,l:2-2*Math.cos((2*Math.PI*k+Phi)/9)})).sort((a,b)=>b.l-a.l);A.deepEqual(l.slice(0,2).map(x=>x.k).sort(),[4,5]);let g=l[1].l-l[2].l,ex=4*Math.sin(2*Math.PI/9)*Math.sin((Math.PI-Math.abs(Phi))/9);A(Math.abs(g-ex)<1e-12);flux.push({p,gap:g});}
const etaMax=dg/(lg+3),ampMax=(Math.sqrt(lg/3)-1)/(Math.sqrt(lg/3)+1);
// Independent sentinels p,q and raw source r: accepted only common phase, exact formula.
const sf=(p,q,r)=>{let a=p.map((x,k)=>x*q[k]*r[k]);return {accept:a.reduce((s,x)=>s+x,0),conditionalError:(a[1]+a[2])/(a[0]+a[1]+a[2])};};
let a1=cases.find(x=>x.m===1&&x.eps===.02&&x.phi===.37), raw=[.97,.015,.015];
console.log(JSON.stringify({gap:dg,gapBad:db,relativeWeightIsolation:etaMax,relativeAmplitudeIsolation:ampMax,phaseChecks:phases,structural,flux,cases,exampleFactory:sf(raw,a1.thermalPhaseProb,a1.thermalPhaseProb)},null,2));
