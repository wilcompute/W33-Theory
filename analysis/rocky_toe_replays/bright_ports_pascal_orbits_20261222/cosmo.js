console.log(JSON.stringify((()=>{
const M=2.435e18,T=1e6,g=106.75,cy=100,gy=.35,k=7.105489717146442e-8,Y=8.6e-11,C=3*gy**2/(16*Math.PI**2),h=Math.sqrt(Math.PI**2*g/90);
const ss=t=>k*k*M/(cy*h)*(1/t-1/T);
let out=[];for(let e of [.001,.01])for(let r of [1,3,10,100]){
 const disc=Math.sqrt((1-1/r)**2+4*e*e/r),lp=(1+1/r+disc)/2,lm=(1+1/r-disc)/2;
 const v=t=>-e*(Math.exp(-lm*ss(t))-Math.exp(-lp*ss(t)))/disc;
 const dv=v(130)**2-v(160)**2;
 out.push({e,r,vis160:v(160),vis130:v(130),dv,fX:Y*k/(1.5*C*dv)});
}
const temperatureRatio=.3, deltaNeff=8/7*temperatureRatio**4*(10.75/g)**(4/3);
if(out.some(x=>!(x.dv>0)))throw Error('change sign');
const alphay=gy**2/(4*Math.PI),alphax=.01,H130=h*130**2/M,epsMax=Math.sqrt(H130/(alphay*alphax*130));const fmin=out[1].fX*(.001/epsMax)**2, epsMin=Math.sqrt(out[1].fX/.01)*.001;return {alphay,epsMax,fmin,epsMin,portalAtEpsMin:(epsMin/epsMax)**2, ss:[ss(160),ss(130)],out,temperatureRatio,deltaNeff};
})(),null,2));
