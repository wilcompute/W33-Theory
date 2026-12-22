console.log(JSON.stringify((()=>{
// Inputs copied from pinned data/toe_pass13042.json; exact arithmetic checks for normalization cancellation.
function out(){
const s=[1,.8887883055798841,1.5394265217099148], relativeInverseSeesaw=s.slice(1).map(x=>-3*x*x/(s[0]*s[0]));
const amplitudesFor3=s.slice(1).map(x=>s[0]/x), relAmplitudeBand=[Math.sqrt(2.984/3),Math.sqrt(3.030/3)];
let heavyRescalings=0;
for(let k of [3n,-1n])for(let l=1n;l<=12n;l++)for(let r=1n;r<=12n;r++){
 // Schur product of Y_L=5, Y_R=7, M=k. Multiply heavy bases by l,r.
 const rawNumerator=35n,rawDenominator=k,newNumerator=(5n*r)*(7n*l),newDenominator=l*k*r;
 if(rawNumerator*newDenominator!==newNumerator*rawDenominator)throw Error("heavy normalization");
 heavyRescalings++;
}
return {relativeInverseSeesaw,amplitudesFor3,relAmplitudeBand,heavyRescalings};
}
return out();
})(),null,2));
