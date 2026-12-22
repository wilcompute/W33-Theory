console.log(JSON.stringify((()=>{
const M=2.435e18,g=106.75,c=100,Tg=1e6,Thi=160,Tlo=130,gy=.35,Y=8.6e-11;
const h=Math.sqrt(Math.PI**2*g/90),rho=Math.PI**2*g*Tg**4/30,H=h*Tg*Tg/M;
const d=T=>2*M/(c*h)*(1/T-1/Tg),a=d(Thi),b=d(Tlo);
const Z=k=>(Math.exp(-a*k*k)-Math.exp(-b*k*k))/k;
let l=1e-10,u=1e-6;for(let i=0;i<100;i++){let s=(2*l+u)/3,t=(l+2*u)/3;if(Z(s)>Z(t))u=t;else l=s;}
const kappa=(l+u)/2,k=kappa*Tg,an=3*gy*gy/(16*Math.PI**2),conversion=Z(kappa)*kappa, f=Y/(1.5*an*Z(kappa));
const eFolds=Math.log(1e10)/2, mu1=k+c*Tg*H/k,muSeed=k+eFolds*c*Tg*H/k;
const gThreshold=muSeed/Math.sqrt(2*.01*rho), gRef=5e-11;
return {kappa,kOverH:k/H,preRemain:Math.exp(-a*kappa*kappa),conversion,f,mu1,muSeed,gThreshold,neededKineticFraction:muSeed**2/(2*rho*gRef*gRef),horizonT:M*kappa/h};
})(),null,2));
