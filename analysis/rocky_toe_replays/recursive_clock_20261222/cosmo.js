function run(){
const T=133.09,kappa=2.72e-7,k=kappa*T,g=Math.sqrt(4*Math.PI*.01),q=2*g,lam=1.7872,c=lam/3+g*g,T0=135,gstar=114.25;
let rho=Math.PI**2/30*gstar*T**4;
let values=[1e-4,.00256,.01].map(f=>{
 let B=Math.sqrt(2*f*rho),landau=q*B,hom=q*q*B*B/k**2;
 let tc=T0/Math.sqrt(1+q*Math.sqrt(2*f*Math.PI**2/30*gstar)/c);
 return {f,B,landau,homogeneousBarrierScale:Math.sqrt(hom),localCriticalT:tc,landauLength:1/Math.sqrt(landau),fluxQuantaPerReducedArea:landau/(2*Math.PI*k*k),fractionBulkLandauLimit:c*(T0*T0-T*T)/(q*B)};
});
let vMin=T0/Math.sqrt(3),mMin=q*vMin,gMax=3/(2*vMin),alphaMax=gMax*gMax/(4*Math.PI),thermal100=133.09/Math.sqrt(3);
return {T,T0,k,q,c,rho,values,retune:{vMin,mMin,gMax,alphaMax,oldAlpha:.01,sWaveRatio:(alphaMax/.01)**2, minMassAt133:q*thermal100}};
}
console.log(JSON.stringify(run(),null,2));