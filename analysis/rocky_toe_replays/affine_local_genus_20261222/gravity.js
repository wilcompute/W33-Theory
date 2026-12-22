console.log(JSON.stringify((()=>{
let runs=[],max=0;
for(const lamb of [1,2,3,4,6])for(const g of [.25,.5,1,2,4]){
 const k=2/lamb,p=1+g*k,W=3*p-1.5*k*k,V0=3*p*p-3*p+k*k;
 if(W<=0)continue;
 for(const z of [3,5,17]) {
  const t=z/7,H=p/t,sd=k/t,rw=W/t**2,V=V0/t**2;
  const eq=[3*H*H-.5*sd*sd-rw-V,p/t**2-.5*sd*sd-rw/3,-k/t**2+3*H*sd-lamb*V+2*g*rw,-2*rw/t+2*H*rw-2*g*sd*rw];
  max=Math.max(max,...eq.map(x=>Math.abs(x)/(1+3*H*H)));
 }
 const x=k/(Math.sqrt(6)*p),z=Math.sqrt(W/(3*p*p)),U=Math.sqrt(1.5)*lamb,B=Math.sqrt(6)*g;
 const a=-3-2*U*x+9*x*x+z*z,b=2*z*(x-U-B),c=z*(B+6*x),d=2*z*z;
 const trace=a+d,det=a*d-b*c,T=1/p-3,D=2*z*z*(2+3*lamb*p*g);
 if(Math.max(Math.abs(trace-T),Math.abs(det-D))>1e-12||trace>=0||det<=0)throw Error('stability identity');
 if(lamb===2&&g===1)runs.push({lamb,g,p,W,V0,trace,det,shearRoots:[-2,-3]}); else runs.push({lamb,g,p,trace,det});
}
if(max>1e-12)throw Error('background');
return {positiveWControls:runs.length,relativeResidual:max,example:runs.find(x=>x.lamb===2&&x.g===1)};
})(),null,2));