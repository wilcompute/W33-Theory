"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),A=(x,s)=>{if(!x)throw Error(s)},dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),mm=(x,y)=>mat(x.length,y[0].length,(i,j)=>dot(x[i],y.map(r=>r[j]))),mv=(x,y)=>x.map(r=>dot(r,y)),eta=(x,y)=>-x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
const rot=t=>[[1,0,0],[0,Math.cos(t),-Math.sin(t)],[0,Math.sin(t),Math.cos(t)]],boost=(x,y)=>{let r=Math.hypot(x,y),c=Math.cosh(r),s=Math.sinh(r),u=r?x/r:1,v=r?y/r:0;return [[c,s*u,s*v],[s*u,1+(c-1)*u*u,(c-1)*u*v],[s*v,(c-1)*u*v,1+(c-1)*v*v]]},I=rot(0),frame=[[Math.sqrt(3),Math.sqrt(2),0],[Math.sqrt(3),-Math.sqrt(2),0],[Math.sqrt(3),0,Math.sqrt(2)],[Math.sqrt(3),0,-Math.sqrt(2)]];
function logK(U,V,b,F=frame){return sum(F.map(n=>{let c=Math.sqrt((1+Math.max(1,-eta(mv(U,n),mv(V,n))))/2);return -2*b*(c-1)-Math.log(c)}))}
let checks=0,cov=0;for(let i=1;i<=30;i++){let U=mm(boost(.021*i,-.011*i),rot(.13*i)),V=mm(rot(-.08*i),boost(-.03*i,.015*i)),g=mm(rot(.12*i),boost(.02*i,.03*i)),gi=mm(boost(-.02*i,-.03*i),rot(-.12*i));let x=logK(U,V,2),y=logK(mm(mm(g,U),gi),mm(mm(g,V),gi),2,frame.map(n=>mv(g,n)));cov=Math.max(cov,Math.abs(x-y));A(Math.abs(x-y)<1e-10,"covariance");A(Math.abs(logK(U,U,2))<1e-11&&Math.abs(x-logK(V,U,2))<1e-12,"symmetry");checks++}
let samples=[I,...a(24,i=>mm(boost(.17*Math.sin(1.2*i),.29*Math.cos(.7*i)),rot(i*.23)))],gram=mat(samples.length,samples.length,(i,j)=>Math.exp(logK(samples[i],samples[j],2))),L=mat(gram.length,gram.length,()=>0),min=1;
for(let i=0;i<L.length;i++)for(let j=0;j<=i;j++){let x=gram[i][j]-sum(a(j,k=>L[i][k]*L[j][k]));if(i===j){A(x>0,"Gram");min=Math.min(min,x);L[i][j]=Math.sqrt(x)}else L[i][j]=x/L[j][j]}
let local=[];for(let h of [.01,.005,.0025]){let b=2,rows=[[1,0,0],[0,1,0],[0,0,1],[1,2,-1]].map(([x,y,z])=>{let U=mm(boost(h*x,h*y),rot(h*z)),coef=-logK(I,U,b)/h**2;return {direction:[x,y,z],coefficient:coef,target:(2*b+1)*(x*x+y*y+z*z)}});local.push({h,rows})}
let fourier=[];for(let b of [2,8,32,128]){let tau=1/(2*(2*b+1)),N=8192,vals=a(N,i=>{let t=2*Math.PI*i/N;return Math.exp(logK(I,rot(t),b))}),den=sum(vals),energy=a(4,j=>{let n=j+1,r=sum(vals.map((v,i)=>v*Math.cos(n*2*Math.PI*i/N)))/den;A(r>0,"Fourier");return -Math.log(r)/tau});fourier.push({beta:b,tau,energies:energy,target:[.5,2,4.5,8]})}
return {status:"PASS",covariance_checks:checks,max_covariance_residual:cov,gram_samples:samples.length,minimum_Cholesky_pivot:min,local,fourier}
}
console.log(JSON.stringify(run(),null,2));
