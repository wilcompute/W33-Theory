'use strict';
function casimir(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=(m,twist)=>{let s=0,e=0,cs=R(2).map(h=>R(3).map(j=>R(m).map(a=>Math.cos(2*Math.PI*(a+h/2+(twist&&j===0?.5:0))/m))));for(let h of m%2?[0]:[0,1])for(let a=0;a<(m%2?m:m/2);a++){let x=cs[h][0][a];for(let b of R(m)){let y=cs[h][1][b];for(let c of R(m)){let z=cs[h][2][c],v=.5*Math.sqrt(Math.max(0,3-x*y-x*z-y*z)),w=v-e,t=s+w;e=(t-s)-w;s=t}}}return s/m**3};
let ref=sum(160,false),out=[4,5,6,8,12,16,24,32,48,64,80].map(m=>{let a=sum(m,false),b=sum(m,true);return {m,periodic:a,twisted:b,periodicScaledDifference:(a-ref)*m**4,twistedScaledDifference:(b-ref)*m**4,twistSplitScaled:(b-a)*m**4}});
let shells=[20,40,80,120].map(L=>{let a=0,b=0;for(let x=-L;x<=L;x++)for(let y=-L;y<=L;y++)for(let z=-L;z<=L;z++)if((x+y+z)%2===0){let d=x*x+y*y+z*z;if(d){let w=1/(d*d);a+=w;b+=(x%2?-w:w)}}return {L,periodicCoefficient:-a/Math.PI**2,twistedCoefficient:-b/Math.PI**2}});
return {referenceM:160,ref,out,shells,continuumPeriodicExtrapolated:3*shells[3].periodicCoefficient-2*shells[2].periodicCoefficient}
}
console.log(JSON.stringify(casimir(),null,2));
