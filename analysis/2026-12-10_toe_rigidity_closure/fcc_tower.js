'use strict';
function tower(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(v,m)=>{if(!v)throw Error(m)},out=[];
for(let m of [3,5,7,9,11,15,21,31]){let c=Math.cos(Math.PI/m),s=4*(c*c-2*c),min=99,mult=0;for(let a of R(m))for(let b of R(m))for(let d of R(m)){let x=Math.cos(2*Math.PI*a/m),y=Math.cos(2*Math.PI*b/m),z=Math.cos(2*Math.PI*d/m),l=4*(x*y+x*z+y*z);if(l<min-1e-10){min=l;mult=1}else if(Math.abs(l-min)<1e-10)mult++}ck(Math.abs(min-s)<1e-10&&mult===12,"min");let theta=1-12/s,delta=theta-4;out.push({m,vertices:m**3,leastEigenvalue:s,leastMultiplicity:mult,theta,clique:4,contextualGap:delta,scaledGap:m**4*delta,rankOfCanonicalGram:m**3-12})}
return {out,asymptotic:3*Math.PI**4/4}
}
console.log(JSON.stringify(tower(),null,2));
