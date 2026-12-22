/* Interacting clock regions on the exact periodic four-root E8 subspace.
   Node JS, no dependencies. Discrete identities exact; continuous spectra numeric. */
const M=(x,d)=>((x%d)+d)%d;
function gcd(a,b){return b?gcd(b,a%b):a}
let subsets=[];
for(let mask=1;mask<16;mask++){
 const R=[0,1,2,3].filter(r=>mask>>r&1);
 let seen=new Set(),local=0;
 for(let n=0;n<5;n++){
  let S=[...new Set(R.map(r=>M(n*r,4)))];if(S.some(x=>seen.has(x)))break;
  for(let x of S)seen.add(x);local++;
 }
 let joint=Math.min(...R.map(r=>4/gcd(r,4)));
 subsets.push({rates:R,local,joint});
}
const special=subsets.find(o=>String(o.rates)==='1,3');
if(special.local!==3||special.joint!==4)throw Error('local/joint');
if(subsets.filter(x=>x.local===4).length!==2)throw Error('four local only one odd');
let permutationChecks=0, equivariance=0;
for(const d of [2,3,4,5,8,16]){
 const targets=new Set();
 for(let a=0;a<d;a++)for(let b=0;b<d;b++)for(let r=0;r<d;r++){
  const f=(a,b,r)=>{let s=M(r+b-a,d);return [a,M(b-s,d),s]};
  let out=f(a,b,r);targets.add(String(out));
  let inr= M(a-out[1],d), inb=M(out[1]+out[2],d);
  if(inr!==r||inb!==b)throw Error('inverse');
  if(r===0&&(out[1]!==a||out[2]!==M(b-a,d)))throw Error('synch receipt');
  let u=f(M(a+1,d),M(b+1,d),r);
  if(String(u)!==String([M(out[0]+1,d),M(out[1]+1,d),out[2]]))throw Error('covariance');
  permutationChecks++;equivariance++;
 }
 if(targets.size!==d**3)throw Error('bijective');
}
function absC2(x){let re=0,im=0;for(let j=0;j<4;j++){re+=Math.cos(j*x)/4;im+=Math.sin(j*x)/4}return re*re+im*im}
let branchOrthog=absC2(2*Math.PI*.25);
if(branchOrthog>1e-28)throw Error('branch orthogonality');
let dephase=[];
for(let g of [.01,.05,.1,.2])for(let n of [1,4,8,16]){
 let overlap2=absC2(2*n*g),purity=(1+overlap2)/2, fidelity=absC2(n*g),lambda1=(1+Math.sqrt(overlap2))/2,lambda2=1-lambda1;
 let S=-(lambda1*Math.log2(lambda1)+(lambda2?lambda2*Math.log2(lambda2):0));
 dephase.push({g,n,purity,fidelity,entanglementBits:S,interactionRMS:g*Math.sqrt(5)/2});
}
function bound(p,J,K){
 let d=[0,1,2,3].map(j=>-2*J*(Math.cos(j*Math.PI/2)+Math.cos(p-j*Math.PI/2)));
 let lo=Math.min(...d)-K-1,hi=Math.min(...d)-1e-12;
 for(let i=0;i<100;i++){let e=(lo+hi)/2;
  let v=K/4*d.reduce((s,x)=>s+1/(x-e),0);
  if(v>1)hi=e;else lo=e;
 }
 const e=(lo+hi)/2;
 let a=d.map(x=>1/(x-e)),z=a.reduce((s,x)=>s+x*x,0),eq=a.reduce((s,x)=>s+x,0)**2/(4*z);
 return {e,eq,rootResidual:Math.abs(K/4*a.reduce((s,x)=>s+x,0)-1)};
}
let lock=[];
for(let K of [0.2,1,2,4,8,16,32,64,128]){
 const x=bound(0,1,K),y=bound(Math.PI/2,1,K),z=bound(Math.PI,1,K);
 if(Math.abs(y.e-(-K-Math.sqrt(K*K+16))/2)>1e-10||Math.abs(z.e+K)>1e-10)throw Error('analytic sectors');
 if(Math.abs(x.e**3+K*x.e**2-16*x.e-8*K)>1e-7)throw Error('cubic');
 lock.push({K,centerGround:x.e,relativeMatchGround:x.eq,bandWidth:z.e-x.e,bandWidthTimesK:(z.e-x.e)*K,halfMomentum:y.e,meanBandMatch:(x.eq+2*y.eq+z.eq)/4});
}
let maxAdjacent=0;
for(let K of [1,2,8,32]) {
 let x=bound(0,1,K),z=bound(Math.PI,1,K);
 for(let i=0;i<=1000;i++){let t=i*Math.PI/(1000*Math.abs(x.e-z.e));let p=(1-Math.cos((x.e-z.e)*t))/8;if(p>0.25+1e-12)throw Error('no-go');maxAdjacent=Math.max(maxAdjacent,p)}
}


/* Fourier index map of alignment M^{-T}: common tick conserved modulo energy branch. */
let energyQuanta={};
for(let p=0;p<4;p++)for(let q=0;q<4;q++)for(let h=0;h<4;h++){
 let P=M(p+h,4),Q=M(q-h,4),H=q;
 if(M(P+Q-p-q,4)!==0)throw Error('discrete energy covariance');
 let n=(P+Q-p-q)/4;
 if(!Number.isInteger(n))throw Error('integer branch');
 energyQuanta[n]=(energyQuanta[n]||0)+1;
}
let inputZeroEnergy=[];
for(let h=0;h<4;h++)inputZeroEnergy.push((M(h,4)+M(-h,4))/4);
if(String(inputZeroEnergy)!=='0,1,1,1')throw Error('energy branch witness');
console.log(JSON.stringify({rateSubsets:subsets,special,permutationChecks,equivariance,branchOrthog,dephase,lock,maxAdjacentTransfer:maxAdjacent,energyQuantaInUnits2Pi:energyQuanta,zeroEnergyInputsBranchTransfer:inputZeroEnergy,meanEnergyIncreaseInUnits2Pi:0.75},null,2));
