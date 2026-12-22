console.log(JSON.stringify((()=>{
let runs=0,residual=0,maxGroup=0,minLight=Infinity,maxLightConeDeviation=0;
for(const M of [.4,1,2.5])for(const f of [.1,.45,.8,.99])for(const ratio of [1e-3,.02,.3,1,4,20,1e3]){
 const b=M*f;
 for (const mu of [0,.3,.7,1]){
  let k=M*ratio,kx=k*mu,kp2=k*k-kx*kx,d=Math.hypot(M*M,2*b*kx);
  for(const sign of [-1,1]){
   const x=sign===1?(M*M+d)/2:-2*b*b*kx*kx/(M*M+d);
   const w2=k*k+x,g2=(kp2+kx*kx*(1+sign*b*b/d)**2)/w2;
   residual=Math.max(residual,Math.abs(x*(x-M*M)-b*b*kx*kx)/(1+b*b*kx*kx));
   if(w2<=0||g2>1+1e-11)throw Error('stability or group bound');
   maxGroup=Math.max(maxGroup,g2);
   if(sign===-1){minLight=Math.min(minLight,w2/k**2);if(ratio===1e3)maxLightConeDeviation=Math.max(maxLightConeDeviation,Math.abs(1-w2/k**2));}
   runs++;
  }
 }
}
return {runs,residual,maxGroupSquared:maxGroup,minLightPhaseSquared:minLight,maxLightConeDeviationAtLargeMomentum:maxLightConeDeviation};
})(),null,2));