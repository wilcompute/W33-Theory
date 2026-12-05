function cosmos(){
 const ok=(v,s)=>{if(!v)throw Error(s)},a0=1,seed0=82417;let seed=seed0;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296},gauss=()=>Math.sqrt(-2*Math.log(rnd()))*Math.cos(2*Math.PI*rnd());
 let cones=[];for(let p of [0,.5,2/3,1,2,3]){let s=0,n=200000;for(let i=0;i<n;i++){let x=(i+.5)/n;let r=p===1?-Math.log(x):-Math.expm1((1-p)*Math.log(x))/(1-p);s+=x**(3*p)*r**3/n}let numeric=4*Math.PI/3*s,formula=2*Math.PI/((1+3*p)*(2+2*p)*(3+p));ok(Math.abs(numeric-formula)<1e-7,"cone");cones.push({p,VOverT4:formula,numeric,rmsLambdaTimesT2:1/Math.sqrt(formula),rmsLambdaOverH2:p?1/(p*p*Math.sqrt(formula)):null})}
 // Flat dust+vacuum model H^2=rho_total (8piG/3=1).
 // Sample a running Gaussian action in a comoving cell; enforce allowed vacuum densities.
 const sims=[];for(let amp of [0,2,10,30]){let h=.05,steps=40,trials=256,clipped=0,upper=0,lower=0,acc=0,avgF=0,avgRaw=0,maxResidual=0,transfer=0,ends=[],minMatter=Infinity;
 for(let j=0;j<trials;j++){let y=1,N=100,S=0,previous=0;for(let k=0;k<steps;k++){let x=k*h,dN=100*Math.exp(3*x)*h/Math.sqrt(y);S+=Math.sqrt(dN)*gauss();N+=dN;let raw=amp*S/N,lo=-.9*y/Math.expm1(3*h),hi=y,v=Math.max(lo,Math.min(hi,raw));clipped+=+(v!==raw);upper+=+(raw>hi);lower+=+(raw<lo);
 let matter=y-v;minMatter=Math.min(minMatter,matter);let yn=v+matter*Math.exp(-3*h);ok(yn>0&&matter>=0,"positive");
 // matter jump compensates vacuum jump at fixed total; evolution exact between jumps.
 maxResidual=Math.max(maxResidual,Math.abs((y-previous)-(y-v)-(v-previous))/Math.max(y,Math.abs(previous),1));transfer+=Math.abs(v-previous);
 acc+=+(v/y>1/3);avgF+=v/y;avgRaw+=raw/y;previous=v;y=yn;
 }ends.push(y)}
 ends.sort((a,b)=>a-b);let denom=trials*steps;sims.push({amp,h,steps,trials,clipped,upper,lower,accelerationFraction:acc/denom,meanVacuumFraction:avgF/denom,meanRawFraction:avgRaw/denom,meanAbsoluteTransfers:transfer/trials,minimumMatter:minMatter,maxLedgerResidual:maxResidual,endDensityMedian:ends[Math.floor(trials/2)],endDensityP10:ends[Math.floor(trials*.1)],endDensityP90:ends[Math.floor(trials*.9)]})}
 // A2 lattice symmetry restricts a positive kinetic form to one ray, but not its scale.
 const R=[[-1,1],[0,1]],T=[[1,0],[1,-1]],mult=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0))),trans=A=>A[0].map((_,i)=>A.map(r=>r[i]));
 let forms=[];for(let a=1;a<=20;a++)for(let b=-20;b<=20;b++)for(let c=1;c<=20;c++){if(a*c<=b*b)continue;let K=[[a,b],[b,c]];if([R,T].every(M=>JSON.stringify(mult(mult(trans(M),K),M))===JSON.stringify(K)))forms.push([a,b,c])}
 ok(forms.every(([a,b,c])=>a===c&&2*b===-a)&&forms.length===10,"A2");
 return {pastCone:cones,conservedCosmology:sims,weylA2:{generators:[R,T],positiveIntegralForms:forms,detOneForm:[[2/Math.sqrt(3),-1/Math.sqrt(3)],[-1/Math.sqrt(3),2/Math.sqrt(3)]],normalizedPrimitiveElectricResponse:2/Math.sqrt(3)}};
}
console.log(JSON.stringify(cosmos(),null,2));
