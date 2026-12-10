"use strict";
function verify(){
const ck=(a,m)=>{if(!a)throw Error(m)},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const triangle=[[1,0,0,0],[0,1,0,0],[1,1,0,0]],sym=(a,b)=>(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]+9)%3;ck(triangle.every(a=>triangle.every(b=>sym(a,b)===0)),"W33 line");
const modes=[[1,1,1],[1,1,-2],[1,-1,0]],K=3,lambda=1;
let checks=0;for(let d of [-4,-2,0,2,4])for(let eps of [0,1,8,16]){let c3=-d-eps+3*K;
let A=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>i===j?-3*d-2*c3-(i<2?3*lambda:0):c3+(i<2&&j<2?3*lambda:0)));
let eig=[-3*d,3*eps-9*K,3*eps-9*K-6*lambda];
for(let k=0;k<3;k++)for(let i=0;i<3;i++){ck(dot(A[i],modes[k])===eig[k]*modes[k][i],"block");checks++}
}
function bis(f,a,b){ck(f(a)<=0&&f(b)>=0,"bracket");for(let j=0;j<90;j++){let m=(a+b)/2;if(f(m)>0)b=m;else a=m}return (a+b)/2}
const D=0,g=1,h=1,pole=D-Math.sqrt(2)*g;
const fp=E=>{let t=D-E;return 2*g*g*t/(t*t-2*g*g)},fm=E=>2*g*g/(D-E),E0=bis(E=>E+2*h+fp(E),-100,pole-1e-9);
let t=D-E0,prob=1/(1+2*(g*t/(t*t-2*g*g))**2+(2*g*g/(t*t-2*g*g))**2);
const rows=[];
for(let m of [12,24,48,96,192,384,768,1536]){
function shift(E){const delta=fp(E)-fm(E),k=bis(k=>2*h*Math.sin(k)*Math.tan(m*k/2)-delta,0,Math.PI/m*(1-1e-12));return -2*h*Math.cos(k)}
let E1=bis(E=>E-shift(E)+fp(E),E0,E0+Math.min((fp(E0)-fm(E0))/m,2*h*(1-Math.cos(Math.PI/m)))+1e-12);
let gap=E1-E0;ck(gap>0&&gap<=(fp(E0)-fm(E0))/m+1e-10,"dilution");
rows.push({m,gap,scaled:m*m*gap,upper:(fp(E0)-fm(E0))/m});
}
return {native:{triangle,modes,checks,K,lambda,uniformLower:-8,encodedGroundUpper:-13,maxPhysicalDegree:6},scaling:{E0,backboneProbability:prob,asymptoticCoefficient:Math.PI**2*h*prob,rows}};
}
console.log(JSON.stringify(verify(),null,2));
