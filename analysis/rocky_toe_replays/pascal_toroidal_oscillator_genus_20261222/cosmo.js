console.log(JSON.stringify((()=>{
const Mp=1.22089e19, a=.01,m=[9.85,10.15],mv=3,es=4e-6,Geff=es*Math.sqrt(4*Math.PI/137.036)*Math.sqrt(4*Math.PI*a)/mv**2;
const sig=m.map((q,i)=>4*Math.PI*a*a*(q*q-mv*mv)**1.5/(q*(q*q+m[1-i]**2-mv*mv)**2));
function run(g,fast,step){const eq=(x,i)=>{let z=x*m[i]/m[0];return .145*2/g*z**1.5*Math.exp(-z)*(1+15/(8*z));};
 const implicit=(Y,Yeq,A)=>{const z=Y+A*Yeq**2;return 2*z/(1+Math.sqrt(1+4*A*z));};
 let x=10,ys=fast?[eq(x,0)+eq(x,1)]:[eq(x,0),eq(x,1)];
 while(x<5000){let next=x*(1+step),z1=eq(next,0),z2=eq(next,1),pref=.264*Math.sqrt(g)*Mp*m[0]*(next-x)/next**2;
 if(fast){let r=(m[1]/m[0])**1.5*Math.exp(-next*(m[1]-m[0])/m[0]);ys[0]=implicit(ys[0],z1+z2,pref*(sig[0]+r*r*sig[1])/(1+r)**2);}
 else ys=ys.map((Y,i)=>implicit(Y,i===0?z1:z2,pref*sig[i]));
 x=next;}
 return {g,fast,Omega:m[0]*2.742e8*ys.reduce((x,y)=>x+y)};
}
let results=[];for(let g of [20,60])for(let fast of [true,false]){const v=run(g,fast,.00025),c=run(g,fast,.0005);if(Math.abs(c.Omega/v.Omega-1)>.002)throw Error('resolution');results.push(v);}
const T=m[0]/27, H=1.66*Math.sqrt(60)*T*T/Mp,rate=Geff**2*T**5;
const birth=1e6,k=.00000007105489717146442,g=114.25,f=.007403166906291721,rho=Math.PI**2*g/30,gD=Math.sqrt(4*Math.PI*a),BoverT2=Math.sqrt(2*rho*f),Ttau=9*300/gD**2;const hb=1.66*Math.sqrt(g)*birth**2/Mp,rD=2*k*k*birth/300,C=gD*gD/(4*Math.PI**2),rate5=C*2*rho*f/k*rD,flip=a*100/birth;const uStar=(2*Math.PI**2*k/gD**2)/3, relaxedE=flip/(flip+rate5/uStar); const dh=t=>k*k*Mp/(Math.sqrt(8*Math.PI)*100*Math.sqrt(Math.PI**2*g/90))*(1/t-1/birth);const bY=t=>-es*(1-Math.exp(-dh(t)));const frozenFX=8.6e-11*k/(1.5*(3*.35**2/(16*Math.PI**2))*(bY(130)**2-bY(160)**2));return {uStar,HtimeToNeutralUnbackreacted:uStar/(rate5/hb),relaxedE,frozenFX,BoverT2,gyroTau:gD*BoverT2*Ttau,OhmRateOverH:rD/hb,axialInjectionPerH:rate5/hb, axialQuasiSteady:rate5/flip,flipOverH:flip/hb,sig,results,T,Geff,conversionRateOverHBeforePrefactor:rate/H};
})(),null,2));
