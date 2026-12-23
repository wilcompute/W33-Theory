'use strict';
const assert=require('node:assert/strict');
function f(r,sign=1){return r===0?0:sign*r*r*(Math.log(r)-1.5)}
function fp(r,sign=1){return sign*2*r*(Math.log(r)-1)}
function fpp(r,sign=1){return sign*2*Math.log(r)}
function e(r,s,k){return r.reduce((x,y)=>x+f(y,s),0)+k*(r[0]*r[1]+r[0]*r[2]+r[1]*r[2])}
function test(s,a,b) {
 let k=(fp(b,s)-fp(a,s))/(b-a), da=fpp(a,s)-k, db=fpp(b,s)-k;
 return {ratio:b/a,k,da,db,lowerRepeatedTangent:[da,(da+2*db)/3],upperRepeatedTangent:[db,(db+2*da)/3]};
}
let count=0;
for(let j=1;j<=10000;j++){const R=1+j/100;const q=test(1,1,R);assert(q.lowerRepeatedTangent[0]<0);assert(q.upperRepeatedTangent[1]<0);count++}
let lo=2,hi=32;
for(let i=0;i<60;i++){let x=(lo+hi)/2;if((x+2)*Math.log(x)>3*(x-1))hi=x;else lo=x}
let examples=[];
for(const R of [2,5,10,100,10000]){let a=1/(R+2),b=R*a,q=test(-1,a,b);q.energies={stationary:e([a,a,b],-1,q.k),equal:e([1/3,1/3,1/3],-1,q.k),corner:e([0,0,1],-1,q.k),edge:e([0,.5,.5],-1,q.k)};examples.push(q)}
console.log(JSON.stringify({positiveCases:count,fermionCriticalRatio:(lo+hi)/2,examples},null,2));

function mixed(r){return (r+1)**2*(Math.log(r+1)-1.5)-.125*f(r)}
function mmg(r){return 2*(r+1)*(Math.log(r+1)-1)-.125*fp(r)-r}
function mmd(r){return 2*Math.log(r+1)-.125*fpp(r)-1}
function mmv(r){return r.reduce((s,x)=>s+mixed(x),0)+r[0]*r[1]+r[0]*r[2]+r[1]*r[2]}
let x=[.001,.06];
for(let j=0;j<15;j++){let [a,b]=x,c=1-a-b,G1=mmg(a)-mmg(c),G2=mmg(b)-mmg(c),A=mmd(a)+mmd(c),D=mmd(b)+mmd(c),B=mmd(c),dt=A*D-B*B;x=[a+(-D*G1+B*G2)/dt,b+(B*G1-A*G2)/dt]}
let [a,b]=x,c=1-a-b,rad=[a,b,c],ds=rad.map(mmd),A=ds[0]+ds[2],D=ds[1]+ds[2],B=ds[2],det=A*D-B*B;assert(Math.max(...rad.map(r=>Math.abs(mmg(r)-mmg(c))))<1e-12);assert(A>1&&det>.053);
let grid={E:Infinity,r:null},gridcount=0;for(let i=0;i<=1000;i++){for(let j=0;j<=1000-i;j++){let r=[i/1000,j/1000,(1000-i-j)/1000],E=mmv(r);gridcount++;if(E<grid.E)grid={E,r};}}
console.log(JSON.stringify({threeLevel:rad,ratio:c/a,d:ds,constrainedHessian:[[A,B],[B,D]],det,E:mmv(rad),Eequal:mmv([1/3,1/3,1/3]),Ecorner:mmv([0,0,1]),gridcount,grid},null,2));
