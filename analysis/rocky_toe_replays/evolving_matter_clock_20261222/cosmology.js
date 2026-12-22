console.log(JSON.stringify((()=>{
const M=2.435e18,m32=2.2e10,g=106.75, B_h=.01, v=174, dm=5e-11,target=8.6e-11,H=1e8,F=.001; 
const sph=28/79, tr=m=>(90/(Math.PI**2*g))**.25*Math.sqrt(M*m**3/(4*Math.PI*M**2))*(1-B_h)**.25; 
const K=sph*9*dm/(64*Math.PI*v*v), m0=2*m32, m1=10*m32, trMin=target/K;
const best=K*tr(m0), mMin=m0*(trMin/tr(m0))**(2/3);
const x=.75, BN=.60, saturation=.8, MN=x*m1/2, eps=saturation*3*MN*dm/(16*Math.PI*v*v);
const yieldPositive=sph*3*tr(m1)/(2*m1)*BN/(1-B_h)*eps;
const Nwidth=dm*MN**2/(8*Math.PI*v*v), disp=Math.sqrt(6*F)*H/m1;
if(!(best<target&&yieldPositive>target&&tr(m1)<MN&&Nwidth>m1**3/(4*Math.PI*M**2)))throw Error('benchmark');
return {TRbaseline:tr(m0),best,shortfall:target/best,trMin,mMin,mMinOverM32:mMin/m32,TRheavy:tr(m1),MN,Nwidth,eps,disp,yieldPositive};
})(),null,2));
