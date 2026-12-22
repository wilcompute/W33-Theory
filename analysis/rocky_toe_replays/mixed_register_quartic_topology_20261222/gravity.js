console.log(JSON.stringify((()=>{
let checked=0,max=0,special;
for(let q=2;q<=16;q++)for(let p=1;p<q;p++){
 const h=p/q,R=2/(1-h*h); // M=1
 const angle=2*Math.PI*h;
 for(const n of [16,64,256]){
  let x=1,y=0,c=Math.cos(angle/n),s=Math.sin(angle/n);
  for(let i=0;i<n;i++) [x,y]=[c*x+s*y,-s*x+c*y];
  max=Math.max(max,Math.abs(x-Math.cos(angle)),Math.abs(y+Math.sin(angle)));
  if(p===1&&q===2&&n===256)special={R,transport:[x,y],normalOnly:[1,0],trace:1+2*x};
  checked++;
 }
 // orthonormal radial/angle sectional curvatures of spatial warped sphere.
 let fp=2/R**2, kRad=-fp/(2*R), kTan=(1-h*h)/R**2;
 if(Math.abs(2*kRad+kTan)>1e-14||Math.abs(kRad+1/R**3)>1e-14)throw Error('sectional curvature');
}
if(max>1e-12||Math.abs(special.trace+1)>1e-12)throw Error('holonomy');
return {checked,max,special};
})(),null,2));
