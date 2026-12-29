// Toe independent quantum-record Lorentz comparator; standalone node entry.
const assert=(v,m)=>{if(!v)throw Error(m)};
const tr=a=>a[0]+a[3],T=a=>[a[0],a[2],a[1],a[3]],det=a=>a[0]*a[3]-a[1]*a[2],I=[1,0,0,1];
const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const inv=a=>[a[3],-a[1],-a[2],a[0]].map(v=>v/det(a));
const scale=(a,s)=>a.map(x=>x*s),dist=(a,b)=>Math.max(...a.map((v,i)=>Math.abs(v-b[i])));
const boost=(eta,phi)=>{const h=Math.cosh(eta/2),s=Math.sinh(eta/2),c=Math.cos(phi),z=Math.sin(phi);return [h+s*c,s*z,s*z,h-s*c]};
const sqrtSPD=p=>{const s=Math.sqrt(det(p)),d=Math.sqrt(tr(p)+2*s);return [(p[0]+s)/d,p[1]/d,p[2]/d,(p[3]+s)/d]};
const acosh=x=>Math.acosh(Math.max(1,x));
const P=g=>mul(T(g),g);
const metric=(a,b)=>acosh(tr(mul(inv(a),b))/2);
let maxDet=0,maxDist=0,maxLike=0,maxMass=0,maxConc=0;
const adaptRows=[];
for(const m of [1,2,3,4,5,6,8,10,12,14]){
 for(const variant of [0,1,2]){
  const eta=Array.from({length:m},(_,j)=>variant===2?.11+.02*(j%4):variant===1?.27:.45);
  const norm=eta.reduce((s,a)=>s*Math.cosh(a),1);
  let mass=0,conc=0,meanR=0,count=0,minBorn=1,maxBorn=0;
  function dfs(g,p,depth,hist){
   if(depth===m){
    const r=acosh(tr(P(g))/2),born=Math.cosh(r)/(2**m*norm),C=1/Math.cosh(r);
    maxLike=Math.max(maxLike,Math.abs(born-p));
    mass+=p;conc+=p*C;meanR+=p*r;minBorn=Math.min(minBorn,born);maxBorn=Math.max(maxBorn,born);count++;return;
   }
   // Any axis chosen from previous record only. Planar test; proof applies all Pauli axes.
   const a=eta[depth],phi=variant===0?0:variant===1?.71*(depth+1):.31*(hist%19)+.47*depth;
   const pm=P(g),r0=tr(pm)/2,Bp=boost(a,phi),Bm=boost(-a,phi);
   const comp=scale(mul(Bp,Bp).map((v,i)=>v+mul(Bm,Bm)[i]),1/(2*Math.cosh(a)));
   assert(dist(comp,I)<2e-14,"completeness");
   for(const [s,B] of [[0,Bm],[1,Bp]]){
     const next=mul(B,g),pn=P(next),r1=tr(pn)/2,plocal=r1/(2*Math.cosh(a)*r0);
     maxDet=Math.max(maxDet,Math.abs(det(next)-1));
     maxDist=Math.max(maxDist,Math.abs(metric(pm,pn)-a));
     dfs(next,p*plocal,depth+1,2*hist+s);
   }
  }
  dfs(I,1,0,0);
  assert(Math.abs(mass-1)<5e-11,"Born mass");
  assert(Math.abs(conc-1/norm)<5e-11,"concurrence");
  maxMass=Math.max(maxMass,Math.abs(mass-1));maxConc=Math.max(maxConc,Math.abs(conc-1/norm));
  adaptRows.push({m,variant,paths:count,meanR,meanConcurrence:conc,prediction:1/norm,minBorn,maxBorn});
 }
}
assert(maxDist<2e-6 && maxLike<2e-10,"metric & likelihood accuracy");
// Geodesic polygon using body-frame boosts. Product g built by left multiplication,
// P=g^T g; choose B=sqrt(g^{-T} P_next g^{-1}) for each prescribed vertex.
function polygon(n,A,orientation=1){
 const alpha2=((n-2)*Math.PI-A)/(2*n);
 assert(alpha2>0,"area domain");
 const R=acosh(1/Math.tan(Math.PI/n)/Math.tan(alpha2));
 const cr=Math.cosh(R),sr=Math.sinh(R);
 const vertex=j=>{let phi=orientation*2*Math.PI*(j%n)/n;return [cr+sr*Math.cos(phi),sr*Math.sin(phi),sr*Math.sin(phi),cr-sr*Math.cos(phi)]};
 const S=boost(-R,0); // S P0 S=I
 const vertices=Array.from({length:n+1},(_,j)=>mul(mul(S,vertex(j)),S));
 const l=acosh(1+2*sr**2*Math.sin(Math.PI/n)**2);
 const L=n*l,Llim=Math.sqrt(A*A+4*Math.PI*A);
 let g=I,K=I,maxStepResidual=0,maxFilterResidual=0;
 const bs=[];
 for(let j=0;j<n;j++){
   const gi=inv(g),B=sqrtSPD(mul(mul(T(gi),vertices[j+1]),gi));
   let eta=acosh(tr(mul(B,B))/2);
   const k=scale(B,Math.exp(-eta/2));
   const gram=mul(T(k),k);
   const lmax=(tr(gram)+Math.sqrt(Math.max(0,tr(gram)**2-4*det(gram))))/2;
   maxFilterResidual=Math.max(maxFilterResidual,Math.abs(lmax-1));
   maxStepResidual=Math.max(maxStepResidual,Math.abs(eta-l),Math.abs(metric(vertices[j],vertices[j+1])-l));
   g=mul(B,g);K=mul(k,K);bs.push(B);
 }
 const orth=dist(P(g),I),active=Math.atan2(g[2]-g[1],g[0]+g[3]);
 // Orientation of Pauli X/Z chart can reverse the representative; check full lifted spinor, not just conjugation.
 const target=[Math.cos(A/2),orientation*Math.sin(A/2),-orientation*Math.sin(A/2),Math.cos(A/2)];
 const targetInv=T(target);
 const err1=dist(g,target),err2=dist(g,targetInv);
 let pgram=mul(T(K),K),prob=Math.exp(-L);
 const pErr=dist(pgram,scale(I,prob));
 assert(L>=Llim-2e-8 && orth<1e-8 && Math.min(err1,err2)<1e-8 && pErr<1e-8,"polygon holonomy");
 return {n,A,orientation,R,l,L,Llim,optimalPerimeterGap:L-Llim,prob,circleProbability:Math.exp(-Llim),relativeProbability:Math.exp(Llim-L),orth,spinorLiftResidual:Math.min(err1,err2),signedSpinorAngle:active,pErr,maxFilterResidual,maxStepResidual,g,K};
}
const rows=[];
for(const A of [.05,.25,Math.PI/4,Math.PI/2,Math.PI,2*Math.PI,4*Math.PI])for(const n of [3,4,6,8,16,32,64,128,256]){
 if((n-2)*Math.PI>A+1e-8)rows.push(polygon(n,A));
}
let maxRev=0;
for(const A of [.25,Math.PI/2,Math.PI,2*Math.PI])for(const n of [8,32,128]){
 const a=polygon(n,A),b=polygon(n,A,-1);
 maxRev=Math.max(maxRev,dist(b.g,T(a.g)),Math.abs(a.prob-b.prob));
}
assert(maxRev<1e-8,"reversal");
const fullTurn=polygon(128,2*Math.PI);
// Matched retracing filter arm: +L/2 then -L/2 would overflow for very large L,
// here finite. Each individually contractive; closed product attenuates I by exp(-L/2).
const len=fullTurn.L/2,up=scale(boost(len,0),Math.exp(-len/2)),down=scale(boost(-len,0),Math.exp(-len/2)),ref=mul(down,up);
const signal=fullTurn.K,atten=Math.exp(-fullTurn.L/2);
const neg=dist(signal,scale(I,-atten)),pos=dist(ref,scale(I,atten));
const interference=Math.pow(dist(signal,ref)/(2*atten),2);
assert(neg<1e-9 && pos<1e-9 && Math.abs(interference-1)<1e-8,"spin sign");

// Optimal exact inverse recovery after retaining all outcomes.
const recover=[];
const rapidity=p=>Math.asinh(Math.hypot((p[0]-p[3])/2,(p[1]+p[2])/2));
for(const eta of [.1,.27,.45,.8,1.5,2.5]){
 const c=Math.cosh(eta),s=Math.sinh(eta),uStar=c/(c+1);
 const F=r=>(Math.exp(-Math.abs(r+eta))+Math.exp(-Math.abs(r-eta)))/2;
 const R=u=>(F(acosh(c*c+s*s*u))+F(acosh(c*c-s*s*u)))/(2*c**3);
 const opt=R(uStar), collinear=R(1),perp=R(0);
 let best=-1,gridu=0;
 for(let j=0;j<=10000;j++){let u=j/10000,z=R(u);if(z>best){best=z;gridu=u}assert(z<=opt+1e-12,"three-stage optimum")}
 let actual=0,allMass=0,meanC=0,maxCorrector=0;
 // First measurement along Z, second at arccos(uStar) to Z; choose third based on retained outcomes.
 for(const q of [-1,1])for(const t of [-1,1]){
   let g=mul(boost(t*eta,Math.acos(uStar)),boost(q*eta,0));
   let A=mul(g,T(g)),phi=Math.atan2(A[1],(A[0]-A[3])/2);
   for(const r of [-1,1]){
     let G=mul(boost(r*eta,phi),g),Pm=P(G),rv=rapidity(Pm),path=scale(G,1/Math.sqrt(8*c**3));
     let invG=inv(G),corr=scale(invG,Math.exp(-rv/2)),com=mul(corr,path),target=scale(I,Math.exp(-rv/2)/Math.sqrt(8*c**3));
     let gram=mul(T(corr),corr),maxEig=tr(gram)/2+Math.hypot((gram[0]-gram[3])/2,(gram[1]+gram[2])/2);
     maxCorrector=Math.max(maxCorrector,dist(com,target),Math.abs(maxEig-1));
     let pb=tr(mul(T(path),path))/2;allMass+=pb;meanC+=pb/Math.cosh(rv);actual+=tr(mul(T(com),com))/2;
   }
 }
 assert(Math.abs(actual-opt)<1e-11 && Math.abs(allMass-1)<1e-12 && maxCorrector<1e-9,"recovery branches");
 recover.push({eta,uStar,angleDegrees:Math.acos(uStar)*180/Math.PI,optimalRecovery:opt,collinearRecovery:collinear,perpendicularRecovery:perp,improvement:opt-collinear,gridBest:best,gridu,actual,allMass,meanC,maxCorrector});
}

const res={recover,adaptive:{rows:adaptRows,pathCount:adaptRows.reduce((s,a)=>s+a.paths,0),maxDet,maxDist,maxLike,maxMass,maxConc},loops:{count:rows.length,rows,maxRev,spinSign:{area:2*Math.PI,n:128,prob:fullTurn.prob,referenceResidual:pos,signalResidual:neg,darkPortSuccessConditional:interference}}};
if(typeof console!=="undefined")console.log(JSON.stringify(res,null,2));
