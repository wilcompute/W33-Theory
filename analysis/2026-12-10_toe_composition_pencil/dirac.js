'use strict';
function dirac(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},sym=(k,improved)=>{let c=k.map(Math.cos),d=k.map((x,i)=>.5*Math.sin(x)*(c[(i+1)%3]+c[(i+2)%3])),L=12-4*(c[0]*c[1]+c[0]*c[2]+c[1]*c[2]);if(improved)d=d.map((x,i)=>8*x/9+Math.sin(2*k[i])/18);let W=(improved?4/3:1)*L/8;return {d,L,W,E:Math.hypot(...d,W)}},out=[];
for(let m of [3,4,5,6,8,12,16,24,32]){let naive=0,wilson=0,improved=0,gap=Infinity,igap=Infinity;
for(let h of m%2?[0]:[0,.5])for(let a=0;a<(m%2?m:m/2);a++)for(let b of R(m))for(let c of R(m)){let k=[a,b,c].map(x=>2*Math.PI*(x+h)/m),s=sym(k,false),t=sym(k,true);if(Math.hypot(...s.d)<1e-10)naive++;if(s.E<1e-10)wilson++;else gap=Math.min(gap,s.E);if(t.E<1e-10)improved++;else igap=Math.min(igap,t.E)}
ck(wilson===1&&improved===1,"single zero");out.push({m,naiveZeros:naive,wilsonZeros:wilson,improvedZeros:improved,wilsonFirstGap:gap,improvedFirstGap:igap})}
let rays=[[1,0,0],[1,1,0],[1,1,1]].map(k=>k.map(x=>x/Math.hypot(...k))),dispersion=[.4,.2,.1,.05,.025].map(p=>({p,directions:rays.map(k=>{let q=k.map(x=>p*x),a=sym(q,false).E,b=sym(q,true).E;return {ordinaryRelativeError:a/p-1,improvedRelativeError:b/p-1,improvedScaledError:(b/p-1)/p**4}})}));
let spin=[];for(let z of R(8)){let zero=0;for(let a of R(2))for(let b of R(2))for(let c of R(2)){if(a===1)continue; // reciprocal equivalence (pi,pi,pi), but twist shifts unchanged
let k=[a,b,c].map((v,i)=>Math.PI*(v+((z>>i&1)/2)));if(sym(k,true).E<1e-10)zero++}spin.push({twist:R(3).map(i=>z>>i&1),zeroModes:zero})}
return {out,dispersion,spinStructuresOn2Z3:spin,improvedGradientWeights:[8/9,1/9],wilsonR:4/3}
}
console.log(JSON.stringify(dirac(),null,2));
