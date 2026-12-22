console.log(JSON.stringify((()=>{
const M=2.435e18,alpha=.01,gv=Math.sqrt(4*Math.PI*alpha),md=3,ms=8,v=md/gv,lambda=ms**2/(2*v*v),c=lambda/3+gv**2/4,E=gv**3/(6*Math.PI);
const T0=v*Math.sqrt(lambda/c),Tc=T0/Math.sqrt(1-2*E*E/(lambda*c)), pc=2*E*Tc/lambda,L=c*Tc**2*pc**2-E*Tc*pc**3;
const rho=Math.PI**2*70*Tc**4/30, sig=Math.sqrt(lambda/2)*pc**3/6, thin=Math.sqrt(16*Math.PI*sig**3/(3*Tc*L**2*140));
const ma=T=>gv*(3*E*T+Math.sqrt(9*E*E*T*T+4*lambda*c*(T0*T0-T*T)))/(2*lambda);
const H=T=>Math.sqrt(Math.PI**2*60/90)*T*T/M, gam=(T,e)=>e*e*ma(T)/(3*137.036);
let a=1,b=T0;for(let i=0;i<60;i++){let t=(a+b)/2;if(gam(t,1e-7)>H(t))a=t;else b=t;}
const mc=Math.sqrt(lambda/2)*pc,loop=lambda*Tc/(4*Math.PI*mc),epsModel=T=>1e-7+(1e-3-1e-7)*(1-(ma(T)/md)**2)**10;const T0at=m=>m/Math.sqrt(2*(m*m/(6*v*v)+gv**2/4));return {T0lower:T0at(6), T0upper:T0at(Math.SQRT2*v),T0HardCeiling:Math.sqrt(3)*v, mc,loop,mixing8:epsModel(8),mixing1:epsModel(1),gv,v,lambda,c,E,T0,Tc,pcOverT:pc/Tc,LoverRho:L/rho,zeroVacOverRho:lambda*v**4/(4*rho),thinWallEstimate:thin,metastableWidth:(Tc-T0)/Tc,decayCross:a,maCross:ma(a),gammaOverH1:gam(1,1e-7)/H(1)};
})(),null,2));
