"use strict";
function verify(){
const I=n=>Array.from({length:n},(_,i)=>i),mul=(a,b)=>{let x=0;for(let i=0;i<2;i++)if(b>>i&1)x^=a<<i;return x&4?x^7:x},n=5,one=I(n).map(i=>1<<(2*i)),key=a=>a.join(",");
return [[2,1,1,2],[2,1,1,3]].map(c=>{
const right=(a,j)=>a.map(x=>{let b=x>>(2*j)&3;return x^(j>0?mul(b,c[j-1])<<(2*(j-1)):0)^(j<n-1?mul(b,c[j])<<(2*(j+1)):0)});
function group(mask){let A=[one],S=new Set([key(one)]);for(let x of A)for(let j=0;j<n;j++)if(mask>>j&1){let y=right(x,j),k=key(y);if(!S.has(k)){S.add(k);A.push(y)}}return {A,S}}
let P=I(31).map(group),intersection=P[15].A.filter(x=>P[30].S.has(key(x))),M=P[14].S,extra=intersection.filter(x=>!M.has(key(x))),fail=[];
for(let a=0;a<31;a++)for(let b=a;b<31;b++){let d=P[a].A.filter(x=>P[b].S.has(key(x))).length;if(d!==P[a&b].A.length)fail.push([a,b,d,P[a&b].A.length])}
let mulM=(a,b)=>a.map(x=>I(n).reduce((s,j)=>s^I(n).reduce((t,k)=>t|(mul(x>>(2*j)&3,b[j]>>(2*k)&3)<<(2*k)),0),0)),coset=[],seen=new Set();for(let x of intersection)if(!seen.has(key(x))){let C=P[14].A.map(y=>mulM(x,y));C.forEach(y=>seen.add(key(y)));coset.push(C)}
let action=intersection.map(x=>coset.map(C=>coset.findIndex(B=>B.some(y=>key(y)===key(mulM(x,C[0])))))),image=new Set(action.map(key)),kernel=intersection.filter((x,i)=>action[i].every((y,j)=>y===j));
return {c,localOrders:[P[15].A.length,P[30].A.length],middle:P[14].A.length,intersection:intersection.length,fail,cosetPermutationImage:image.size,cosetKernel:kernel.length,middleNormal:kernel.length===M.size,extraWitness:extra[0],kernelOrders:kernel.reduce((h,x)=>{let y=one,k=0;do{y=mulM(y,x);k++}while(key(y)!==key(one)&&k<100);h[k]=(h[k]||0)+1;return h},{})}
});
}
console.log(JSON.stringify(verify(),null,2));
