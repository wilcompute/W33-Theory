// node cycle.js
function cycleProofReplay(){
const assert=x=>{if(!x)throw Error("assert")},gcd=(a,b)=>b===0n?a:gcd(b,a%b);
function f(a,b=1n){let g=gcd(a<0n?-a:a,b);return [a/g,b/g]}
const add=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),neg=x=>[-x[0],x[1]],mul=(x,y)=>f(x[0]*y[0],x[1]*y[1]),div=(x,n)=>f(x[0],x[1]*BigInt(n)),str=x=>x[1]===1n?String(x[0]):x.join("/"),fact=n=>{let a=1n;for(let j=2;j<=n;j++)a*=BigInt(j);return a};
function series(M,potential,order){
let V=[[...Array(2*M+1)].map((_,j)=>f(BigInt(j===M)))],E=[f(0n)];
for(let n=1;n<=order;n++){
const TV=V[n-1].map((_,j)=>add(V[n-1][j-1]||f(0n),V[n-1][j+1]||f(0n)));E.push(neg(TV[M]));V.push(TV.map((v,j)=>{if(j===M)return f(0n);let a=v;for(let s=1;s<=n;s++)a=add(a,mul(E[s],V[n-s][j]));return div(a,potential(Math.abs(j-M)))}))
}return E}
let rows=[];
for(let l=3;l<=10;l++)for(let C of [1,2,3]){
 let order=2*l+2,base=series(l+2,j=>j,order),cyc=series(C*l,j=>{let a=Math.floor(j/l),b=j%l;return l*a*a+b*(2*a+1)},order);let diff=cyc.map((x,j)=>add(x,neg(base[j])));assert(diff.findIndex(x=>x[0]!==0n)===order);
 let predicted=C===1?f(2n,fact(l)**2n*BigInt(l+1)):f(4n,fact(l)**2n*BigInt(l+1)*BigInt(l+3));assert(str(diff[order])===str(predicted));rows.push({cycle:l,cap:C,order,coefficient:str(predicted)})
}
return {cases:rows.length,rows};
}
console.log(JSON.stringify(cycleProofReplay(),null,2));
