console.log(JSON.stringify((()=>{
const M=2.435e18,MPl=Math.sqrt(8*Math.PI)*M,gy=.35,ax=.01,eps=.001,late=1e-7,g=106.75+7.5,c=100,T=1e6,k=7.105489717146442e-8,r=3, m=10, mv=3;
const h=Math.sqrt(Math.PI**2*g/90),p=t=>k*k*M/(c*h)*(1/t-1/T),D=Math.sqrt((1-1/r)**2+4*eps*eps/r),lp=(1+1/r+D)/2,lm=(1+1/r-D)/2;
const B=t=>-eps*(Math.exp(-lm*p(t))-Math.exp(-lp*p(t)))/D;
let f=8.6e-11*k/(1.5*(3*gy**2/(16*Math.PI**2))*(B(130)**2-B(160)**2));
const rateRatio=t=>eps**2*(gy**2/(4*Math.PI))*ax*M/(h*t);
const gamma=late**2*(1/137.036)*mv/3,Tdec=Math.sqrt(gamma*M/Math.sqrt(Math.PI**2*60/90));
const sig=Math.PI*ax**2/m**2*(1-(mv/m)**2)**1.5/(1-(mv/m)**2/2)**2;
const reli=[20,60].map(g=>{let xf=25;for(let i=0;i<12;i++)xf=Math.log(.038*4*MPl*m*(sig/2)/Math.sqrt(g*xf));const Y=xf/(.264*Math.sqrt(g)*MPl*m*(sig/2));return {g,xf,Omega:m*Y*2.742e8};});
if(!(Tdec>1e-2&&rateRatio(T)>1&&reli.every(a=>a.Omega<.001)))throw Error("control");
return {g,f,portalBirth:rateRatio(T),portalEW:rateRatio(130),gamma,Tdec,sig,reli};
})(),null,2));
