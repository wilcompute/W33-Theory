console.log(JSON.stringify((()=>{
const M=2.435e18,g=114.25,Tg=1e6,gy=.35,alphaD=.01,ad=1/137.036,eps=4e-6,r=3,k=7.105489717146442e-8,YB=8.6e-11,md=3,mchi=10,d=.30,ms=8;
const h=Math.sqrt(Math.PI**2*g/90),S=t=>k*k*M/(100*h)*(1/t-1/Tg),disc=Math.sqrt((1-1/r)**2+4*eps*eps/r),lp=(1+1/r+disc)/2,lm=(1+1/r-disc)/2;
const B=t=>-eps*(Math.exp(-lm*S(t))-Math.exp(-lp*S(t)))/disc;
const f=YB*k/(1.5*(3*gy**2/(16*Math.PI**2))*(B(130)**2-B(160)**2));
const alphaY=gy**2/(4*Math.PI), portal=t=>eps**2*alphaY*alphaD*M/(h*t);
const gD=Math.sqrt(4*Math.PI*alphaD),v=md/(2*gD),lam=ms**2/(2*v*v),T0=v*Math.sqrt(lam/(lam/3+gD*gD)),y=d/(Math.SQRT2*v);
const gv=ad*eps**2*md/3,ge=4*eps**2*ad*alphaD*d**5/(15*Math.PI*md**4),H0=Math.sqrt(Math.PI**2*10.75/90),Td=Math.sqrt(ge*M/H0);
const maxScatterEnergy=.5*mchi*(800/299792.458)**2, Tfo=mchi/27;
if(!(f<.01&&Td>.01&&portal(Tg)<1&&portal(130)>1&&T0>Tfo&&d>maxScatterEnergy))throw Error('benchmark');
return {f,portalBirth:portal(Tg),portal130:portal(130),v,lam,T0,y,gv,ge,Td,lifetime:6.58212e-25/ge,maxScatterEnergy,Tfo,splittingOverFreezeout:d/Tfo};
})(),null,2));
