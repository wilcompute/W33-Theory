
const assert=require("node:assert/strict"), pi=Math.PI;
function path3(beta,kappa,eta,y=0){
 const lam=[1,3], u=[[1/Math.sqrt(2),0,-1/Math.sqrt(2)],[1/Math.sqrt(6),-2/Math.sqrt(6),1/Math.sqrt(6)]];
 const M=lam.map(l=>4*beta+kappa*l);
 const Q=lam.map((l,i)=>eta*l+4*pi*pi*beta*kappa*l/M[i]);
 const V=4*u.reduce((s,v,i)=>s+v[y]**2/M[i],0);
 const G=u.reduce((s,v,i)=>s+v[y]**2/lam[i],0);
 const A=u.map((v,i)=>8*pi*beta*v[y]/M[i]);
 let z0=0,c=0,maxA2=0;
 for(let a=-140;a<=140;a++)for(let b=-140;b<=140;b++){
  let z=[a,b,-a-b],x=u.map(v=>v.reduce((s,t,i)=>s+t*z[i],0));
  let w=Math.exp(-.5*x.reduce((s,t,i)=>s+Q[i]*t*t,0)), phase=x.reduce((s,t,i)=>s+t*A[i],0);
  z0+=w;c+=w*Math.cos(phase);
 }
 let aq=A.reduce((s,t,i)=>s+t*t/Q[i],0);
 let factor=Math.exp(-V/2)*(c/z0), bound=Math.exp(-4*G/(2*kappa));
 assert(V+aq<=4*G/kappa+1e-10);
 if(eta===0) assert(Math.abs(V+aq-4*G/kappa)<1e-10);
 assert(c/z0>=Math.exp(-aq/2)-1e-10 && factor>=bound-1e-10);
 return {beta,kappa,eta,sheet:y,nonzeroRelativeDefectProbability:1-1/z0,relativeWilsonFactor:factor,analyticPerimeterLower:bound,exactQuadraticResidual:eta===0?V+aq-4*G/kappa:null};
}
function twoSheet(beta,kappa,eta){
 let M=4*beta+2*kappa,Q=4*pi*pi*beta*2*kappa/M+2*eta,t=8*pi*beta/M;
 let parts=[];
 for(let r of [0,1]){
  let Z=0,F=0;
  for(let i=-200;i<=200;i++){let a=i+r/2,w=Math.exp(-Q*a*a);Z+=w;F+=w*Math.cos(t*a);}
  let W=(-1)**r*Math.exp(-1/(4*beta)-1/M)*F/Z;
  parts.push({r,Z,W});
 }
 let full=parts.reduce((s,x)=>s+x.Z*x.W,0)/parts.reduce((s,x)=>s+x.Z,0);
 return {beta,kappa,eta,parts,full};
}
let rows=[];for(let b of [.005,.025,.1,.4,1])for(let k of [.2,1,5])for(let e of [0,.3,1]) for(let y of [0,1])rows.push(path3(b,k,e,y));
let negative=twoSheet(.1,1,1);assert(negative.parts[1].W<0&&negative.parts[0].W>0&&negative.full<negative.parts[0].W);
let sectorRows=[];for(let b of [.005,.01,.025,.1,1])sectorRows.push(twoSheet(b,1,0));
const Mlow=23625,E=28350,N=27360,C4=2*Mlow,C6=2*E,C8=558145350;
const firstNeutral=2*(Mlow*(Mlow-1)/2-E);assert.equal(firstNeutral,558060300);
const cutRows=[];
for(let eta of [12,15,18,20,25]){
 const x=Math.exp(-eta),z=2*N*x;
 const A=C4*x*x+C6*x*x*x+C8*x*x*x*x+Math.exp(z)*z**5/120+Math.exp(N*Math.log(2)-(N+1)*eta)/(1-x);
 assert(A<1);
 let correction=Math.log1p(A*A/(1-A));
 cutRows.push({eta,A,neutralLogPartitionPerPlaquetteUpper:correction,neutralAnyViolationL16Upper:-Math.expm1(-6*16**4*correction)});
}
console.log(JSON.stringify({path3Tests:rows.length,largestNonzeroRelativeDefectProbability:Math.max(...rows.map(x=>x.nonzeroRelativeDefectProbability)),neutralEnergyCoefficients:{8:firstNeutral,10:2*E},cutRows,negativeResidueExample:negative,sectorRows,rows},null,2));
