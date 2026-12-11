function verify(){
const C=11/2+2*Math.sqrt(2),g=.7430443218209931;
let opts=Array.from({length:1023},(_,i)=>i+2).map(L=>({L,eps:(g/C-Math.PI/(L+1))/(3*(L-1))})),best=opts.reduce((a,b)=>a.eps>b.eps?a:b);
let L=128,eps=.0001,lower=g-C*(Math.PI/(L+1)+3*(L-1)*eps);
const degree=m=>[0,1,2,3].reduce((s,k)=>s+(m+3-2*k>0?[1,3,3,1][k]*(-1)**k:0),0);
if(lower<=.2||degree(-2)!==1||degree(0)!==-2||degree(-4)!==0)throw Error("bounds");
return {C,g,L,eps,lower,best,degree:{minus2:degree(-2),zero:degree(0),minus4:degree(-4)},rootSU2:{spin10:{doublets:4,singlets:8,indexForDegree1:-4},E6:{doublets:6,singlets:15,indexForDegree1:-6}}}
}
console.log(JSON.stringify(verify(),null,2));
