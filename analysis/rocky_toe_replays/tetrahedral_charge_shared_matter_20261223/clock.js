"use strict";const assert=require("node:assert/strict");
const pi=Math.PI;
function calculate(m,J,pol,qmode=1,mu=1){
 let N=7*m*m*m, q=2*pi*qmode/m, aq=qmode===0||2*qmode===m?1:0.5;
 let norm=pol.reduce((s,x)=>s+x*x,0)*aq*N;
 let w=(u,v,z)=>Math.sqrt(mu*mu+2*J*(4-Math.cos(u)-Math.cos(v)-Math.cos(u+v)-Math.cos(z)));
 let dia=0,neg=0,inertia=0,terms=[],gap=Infinity,lambda1=Infinity;
 for(let a=0;a<7*m;a++)for(let b=0;b<m;b++)for(let c=0;c<m;c++){
  let u=2*pi*a/(7*m),v=2*u+2*pi*b/m,z=2*pi*c/m;
  let om=w(u,v,z);if(a||b||c)lambda1=Math.min(lambda1,(om*om-mu*mu)/J);
  let C=[Math.cos(u),Math.cos(v),Math.cos(u+v)],S=[Math.sin(u),Math.sin(v),Math.sin(u+v)];
  dia+=J*aq*pol.reduce((s,x,k)=>s+x*x*C[k],0)/om;
  let amp=2*J*pol.reduce((s,x,k)=>s+x*S[k],0),shifts=qmode===0||2*qmode===m?[q]:[q,-q];
  for(let shift of shifts){let op=w(u,v,z+shift),D=om+op,con=(amp*(shifts.length===1?1:0.5))**2/(2*om*op*D);if(con>1e-20){neg+=con;inertia+=con/D**2;terms.push([D,con]);gap=Math.min(gap,D);}}
 }
 let staticK=(dia-neg)/norm, chi=inertia/norm;
 function kernel(freq){let d=0;for(let [D,c] of terms)d+=c*freq*freq/(D*D-freq*freq);return staticK-d/norm}
 let pole=null;
 if(kernel(gap*(1-1e-9))<0){let lo=0,hi=gap*(1-1e-9);for(let k=0;k<45;k++){let t=(lo+hi)/2;if(kernel(t)>0)lo=t;else hi=t}pole=(lo+hi)/2;}
 let Omega=Math.sqrt(mu*mu+J*lambda1),bound=J/(mu*N)-J/Omega-J*J/(2*Omega**3),chiBound=J*J/(8*Omega**5);
 assert(staticK>0);assert(staticK+1e-8*Math.max(1,staticK)>=bound);assert(chi<=chiBound*(1+1e-8));
 let bare=chi?Math.sqrt(staticK/chi):null;
 return{m,N,J,pol,qmode,q,lambda1,staticK,chi,bound,chiBound,gap,pole,adiabatic:bare,poleOverSqrtJq:pole===null||q===0?null:pole/(Math.sqrt(J)*q),kernelAtHalfGap:kernel(gap/2)};
}
let continuum=[];for(let m of [3,4,5,6,8,10,12,16,20])for(let pol of [[1,0,1],[-1,2,1],[1,1,-1]])continuum.push(calculate(m,4,pol));
let resonance=[];for(let m of [3,4,6,8]){let base=calculate(m,4,[1,0,1]);for(let scale of [0.1,1,100]){let J=scale*base.N**2/base.lambda1**3;for(let qmode of [0,1])resonance.push(calculate(m,J,[1,0,1],qmode));}}
let checks=[];for(let m of [3,4,6,8])for(let J of [0.1,1,4,16,64])checks.push(calculate(m,J,[1,0,1]));
let anisotropyChecks=[];for(let m of [4,8,12]){let p=[[1,0,1],[-1,2,1],[1,1,-1]];let x=p.map(v=>calculate(m,4,v));for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let a=p[i],b=p[j],n=a.reduce((s,v)=>s+v*v,0),r=b.reduce((s,v)=>s+v*v,0),sum=calculate(m,4,a.map((v,k)=>v+b[k]));anisotropyChecks.push({m,i,j,offStatic:(sum.staticK*(n+r)-n*x[i].staticK-r*x[j].staticK)/(2*Math.sqrt(n*r)),offInertia:(sum.chi*(n+r)-n*x[i].chi-r*x[j].chi)/(2*Math.sqrt(n*r))});}}
let fixedJ=[];for(let J of [.0625,.25,1,4,16,64])fixedJ.push(calculate(16,J,[1,0,1]));
console.log(JSON.stringify({continuum,resonance,checks,anisotropyChecks,fixedJ},null,2));