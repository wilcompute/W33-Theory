"use strict";
function run(){
const A=(x,s)=>{if(!x)throw Error(s)},sum=x=>x.reduce((s,v)=>s+v,0),a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),dim=(p,q)=>(p+1)*(q+1)*(p+q+2)/2,index=(p,q)=>dim(p,q)*(p*p+q*q+p*q+3*p+3*q)/24,anomaly=(p,q)=>dim(p,q)*(p-q)*(p+2*q+3)*(2*p+q+3)/60;
let reps=[];for(let p=0;p<=8;p++)for(let q=0;q<=8;q++){let d=dim(p,q),T=index(p,q),C=anomaly(p,q);if(T<=20)reps.push({p,q,d,T,A:C,triality:(p-q+9)%3})}let low=reps.filter(r=>r.T>0&&r.T<7.5);A(low.every(r=>Math.abs(r.A)/r.T<=2.8),"minimal ratio");let dec=[];for(let i=0;i<=2;i++)for(let j=i;j<=2;j++)for(let k=j;k<=2;k++)dec.push([1,1,-2][i]+[1,1,-2][j]+[1,1,-2][k]);A(dec.length===10&&sum(dec.map(x=>x*x))/6===15&&sum(dec.map(x=>x**3))/-6===27,"decuplet");
const E={fundamental:3,adjoint:12,symmetric:29*3,antisymmetric:25*3,prime:29*3-3,R650:54*3-12};A(E.prime===84&&E.antisymmetric===75&&E.R650===150,"indices");
let beta=(ca,fermions,complex,real=0)=>11*ca/3-2*fermions/3-complex/3-real/6,rows=[
{name:"E6, global flavor, 27+351prime",b:beta(12,9,3+84)},
{name:"E6, global flavor, 27+351prime+351",b:beta(12,9,3+84+75)},
{name:"E6, global flavor, 27+351prime+real650",b:beta(12,9,3+84,150)},
{name:"E6, gauged flavor, symmetric sextets",b:beta(12,9,6*(3+84))},
{name:"E6, gauged flavor, plus antisymmetric triplet",b:beta(12,9,6*(3+84)+3*75)},
{name:"SU3F, with conjugate decuplet, no scalars",b:beta(3,27*.5+7.5,0)},
{name:"SU3F, symmetric sextets",b:beta(3,27*.5+7.5,2.5*(27+351))},
{name:"SU3F, plus antisymmetric triplet",b:beta(3,27*.5+7.5,2.5*(27+351)+.5*351)}];
return {status:"PASS",reps,E,rows:rows.map(r=>({...r,illustrative_one_loop_pole_scale_ratio_alpha_004:r.b<0?Math.exp(2*Math.PI/(.04*-r.b)):null})),quotient:{matter:"(27,3)",allowed_symmetric_scalar:"(27,bar6), (351prime,bar6)",allowed_antisymmetric_scalar:"(351,3)",not_allowed:"(1,bar3)",allowed:"(1,bar10)"},decuplet_trace:dec}
}
console.log(JSON.stringify(run(),null,2));
