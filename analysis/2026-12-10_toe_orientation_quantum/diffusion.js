'use strict';
function diffusion(){
 const R=n=>Array.from({length:n},(_,i)=>i),ts=[.1,.5,1,2,5,10,20,50,100],out=[];
 for(let m of [3,4,6,8,12,16,24,32,64,96]){
  let spec=[];let cos=R(m).map(a=>Math.cos(2*Math.PI*a/m)),half=R(m).map(a=>Math.cos(2*Math.PI*(a+.5)/m));
  for(let C of m%2?[cos]:[cos,half])for(let a=0;a<(m%2?m:m/2);a++)for(let b of R(m))for(let c of R(m))spec.push(Math.max(0,12-4*(C[a]*C[b]+C[a]*C[c]+C[b]*C[c])));
  if(spec.length!==m**3)throw Error("dual cardinality");
  let returnProb=ts.map(t=>{let sum=0,err=0;for(let x of spec){let y=Math.exp(-t*x)-err,z=sum+y;err=(z-sum)-y;sum=z}return sum/spec.length});
  out.push({m,sites:m**3,returnProb,stationary:1/m**3,scaledReturn:ts.map((t,i)=>returnProb[i]*t**1.5)})
 }
 let checks=0,maxViolation=0;for(let a of out)for(let b of out)if(b.m>a.m&&b.m%a.m===0)for(let i of R(ts.length)){maxViolation=Math.max(maxViolation,b.returnProb[i]-a.returnProb[i]);if(a.returnProb[i]+1e-12<b.returnProb[i])throw Error("cover monotonic "+[a.m,b.m,ts[i],a.returnProb[i],b.returnProb[i]]);checks++}
 let constant=2/(16*Math.PI)**1.5;
 return {generator:"12I-A",times:ts,bulkAsymptoticConstant:constant,nestedCoverMonotonicChecks:checks,maxFloatingViolation:maxViolation,out}
}
console.log(JSON.stringify(diffusion(),null,2));
