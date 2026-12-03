let runWeightSum=0; const L=5, full=(1<<L)-1;
function rec(p=0,d=1){if(p===full){runWeightSum+=1/d;return;}
for(let j=0;j<L;j++)if(!(p>>j&1)){let q=p|1<<j,r=0;
for(let k=0;k<L;k++)r+=((q>>k&1)&&!(q>>((k+L-1)%L)&1))?1:0;
rec(q,d*(r||1));}}
rec(); if(runWeightSum!==70)throw Error("run sum");
let Z=5*2**5*8*runWeightSum/(8**5*2**4);
let X=5*runWeightSum*(5/64)/4**4;
if(Z!==175/1024||X!==875/8192)throw Error("coefficient");
console.log({Z,X,widthAtC1:4*Math.hypot(Z,X),crossover:(Z/X)**.2});
