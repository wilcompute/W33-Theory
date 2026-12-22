const rows=[];for(const q of [3,5,7,11,19,31,101,1009]){
const N=(q+1)*(q*q+1),k=q*(q+1),r=q-1,s=-q-1;
let min=Infinity,at=0;
for(let i=0;i<=10000;i++){
 const x=2*i/10000,d=(1-x/(q+1))**2,a=x*(2-x)/(q*(q+1)**2),b=x*x/(q*q*(q+1)**2);
 if(Math.abs(d+k*a+(N-1-k)*b-1)>1e-12)throw Error('probability');
 const er=d-b+(a-b)*r,es=d-b+(a-b)*s,rad=Math.max(Math.abs(er),Math.abs(es));
 if(rad<min){min=rad;at=x;}
}
const gap=4*(q-1)/(q*(q+1));if(Math.abs(1-min-gap)>1e-12||at!==2)throw Error('optimal gap');
rows.push({q,N,unsignedGap:1-r/k,optimalMeasuredGap:gap,worstCaseQuantumReturn:((q-1)/(q+1))**2,at});
}
console.log(JSON.stringify(rows,null,2));
