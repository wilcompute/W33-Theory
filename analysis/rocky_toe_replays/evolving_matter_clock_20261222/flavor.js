console.log(JSON.stringify((()=>{
const w=.8887883055798841**2/6, R=1/w, r=.5,t=.05,b=r*t+(r-t)/R;
const det=b-t*t, x=(b-t*r)/det,y=(r-t)/det;
const tr=2*x+2*b*y, delta=4*x*y*det;
const ev=[(tr-Math.sqrt(tr*tr-4*delta))/2,(tr+Math.sqrt(tr*tr-4*delta))/2];
let max=0;for(let j=0;j<100;j++){const t=(2*j/100-1)*Math.sqrt(2.5)*.999;for(let i=0;i<=100;i++){const r=i/100,det=2.5-t*t,x=(2.5-t*r)/det,y=(r-t)/det;if(x>0&&y>0)max=Math.max(max,3*w*y/x);}}
if(det<=0||ev[0]<=0||Math.abs(3*w*y/x-3)>1e-12||max>=3*w/Math.sqrt(2.5))throw Error('control');
return {noGoSup:3*w/Math.sqrt(2.5),sampleMax:max,positive:{b,det,xSquared:x,ySquared:y,ratio:3*w*y/x,hessian:ev,bLogSensitivity:-b/(b-r*t)}};
})(),null,2));
