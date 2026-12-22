console.log(JSON.stringify((()=>{
const M=2.435e18,g=106.75,T=1e6,gy=.35,kstar=7.105489717146442e-8*T,mu=4*kstar,ga=5e-11,C=3*gy**2/(16*Math.PI**2),r=Math.PI**2*g/30,h=Math.sqrt(Math.PI**2*g/90);
const D=t=>2*M/(100*h)*(1/t-1/T), a=D(160),b=D(130),H=h*T*T/M,Y=8.6e-11;
function stats(t,N){let f=0,y=0,d=0,m=0,p=0;for(let j=0;j<N;j++){const l=-10+(j+.5)*14/N,k=kstar*Math.exp(l),K=k*t,Q=k*mu*t*t-.25,den=Math.sinh(Math.PI*K)**2;
const n=K>110?0:(Q>=0?Math.cosh(Math.PI*Math.sqrt(Q))**2:Math.cos(Math.PI*Math.sqrt(-Q))**2)/den;
const nMinus=K>110?0:Math.cos(Math.PI*Math.sqrt(k*mu*t*t+.25))**2/den;
const kap=k/T,w=kap**4/(4*Math.PI**2*r)*14/N,f0=w*(n+nMinus);
const y0=1.5*C*w*(n-nMinus)/kap*(Math.exp(-a*kap*kap)-Math.exp(-b*kap*kap));f+=f0;y+=y0;m+=y0*l;d+=y0*l*l;p+=w*nMinus;}
return {f,y,lnKmean:m/y,lnKsd:Math.sqrt(d/y-(m/y)**2),wrongHelicityFraction:p/f};}
let lo=10,hi=400;for(let i=0;i<55;i++){const mid=(lo+hi)/2;if(stats(mid,3480).y>=Y)hi=mid;else lo=mid;}
const first=stats(hi,3480),s=stats(hi,6960);
if(Math.abs(s.y/Y-1)>1e-6||Math.abs(first.f/s.f-1)>1e-6)throw Error('replay');
const B=Math.sqrt(2*s.f*r*T**4), q=.35, window=1/kstar, E=B, rate=(q*E)*(q*B)/(4*Math.PI**2*Math.tanh(Math.PI)), drain=q*E*rate*window**2/(B*B), mScreen=Math.sqrt(q*E/Math.PI*Math.log(drain));return {B,E,rate,drain,mScreen, ...s,tau:hi,mu,kstar,Htau:H*hi,peakKineticFraction:mu**2/(2*ga**2*r*T**4),excursion:2*mu*hi/ga};
})(),null,2));
