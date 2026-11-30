"use strict";
function run(T,RG){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),A=(x,s)=>{if(!x)throw Error(s)},sum=x=>x.reduce((s,v)=>s+v,0),dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),mod=x=>(x%3+3)%3;
let pts=a(81,i=>a(4,j=>Math.floor(i/3**j)%3)).filter(v=>v.find(Boolean)===1),B=(x,y)=>mod(x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]),W=mat(40,40,(i,j)=>+(i!==j&&!B(pts[i],pts[j]))),G=mat(27,27,()=>0);for(let [i,j,k] of T.terms){G[i][j]=G[j][i]=G[i][k]=G[k][i]=G[j][k]=G[k][j]=1}
const comp=X=>X.map((r,i)=>r.map((v,j)=>+(i!==j)-v));
function srg(name,X){let n=X.length,k=sum(X[0]),l=dot(X[0],X[X[0].indexOf(1)]),mu=dot(X[0],X[X[0].findIndex((x,i)=>!x&&i)]);let checks=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++){A(dot(X[i],X[j])===(i===j?k:X[i][j]?l:mu),"srg");checks++}return {name,n,k,lambda:l,mu,checks,b:l/Math.sqrt(k),C:mu*mu*(n-k-1)/(k*k)}}
let models=[{name:"H27 equal-weight qutrit",b:0,C:.5},srg("W33 collinearity",W),srg("W33 opposition",comp(W)),srg("E6 cubic incidence",G),srg("Schlafli opposition",comp(G))];
function eig(X){X=X.map(r=>r.slice());for(let k=0;k<50;k++){let i=0,j=1;for(let r=0;r<3;r++)for(let s=r+1;s<3;s++)if(Math.abs(X[r][s])>Math.abs(X[i][j])){i=r;j=s}let z=X[i][j];if(Math.abs(z)<1e-20)break;let t=.5*Math.atan2(2*z,X[j][j]-X[i][i]),c=Math.cos(t),s=Math.sin(t),u=X[i][i],v=X[j][j];for(let r=0;r<3;r++)if(r!==i&&r!==j){let x=X[r][i],y=X[r][j];X[r][i]=X[i][r]=c*x-s*y;X[r][j]=X[j][r]=s*x+c*y}X[i][i]=c*c*u-2*c*s*z+s*s*v;X[j][j]=s*s*u+2*c*s*z+c*c*v;X[i][j]=X[j][i]=0}return X.map((r,i)=>r[i]).sort((a,b)=>a-b)}
function mass(M,e,shift=0){let v=[1,0,0],w=[shift,1,0],z=[1+shift*shift,M.b+2*shift,Math.sqrt(M.C)],Y=mat(3,3,(i,j)=>v[i]*v[j]+e*w[i]*w[j]+e*e*z[i]*z[j]),x=eig(Y);A(Math.abs(x[0]*x[1]*x[2]-M.C*e**3)<1e-10,"det");return {ratios:x.map(v=>v/x[2]),Ceff:x[0]*x[2]/x[1]**2}}
let rows=[];for(let r of RG.SM_one_loop.rows.filter(x=>[1000,2e16].includes(x.mu)))for(let i=0;i<3;i++){let y=r.y[i],r1=y[0]/y[2],r2=y[1]/y[2],Cobs=r1/r2**2;let fits=models.map(M=>{let lo=0,hi=.15;A(mass(M,hi).ratios[1]>r2,"bracket");for(let j=0;j<70;j++){let e=(lo+hi)/2;if(mass(M,e).ratios[1]<r2)lo=e;else hi=e}let eps=(lo+hi)/2,v=mass(M,eps);return {name:M.name,epsilon_calibrated:eps,predicted_first_ratio:v.ratios[0],predicted_over_observed:v.ratios[0]/r1,Ceff:v.Ceff}});rows.push({mu:r.mu,sector:["up","down","lepton"][i],r1,r2,Cobs,fits})}
let tests=0;for(let M of models)for(let e of [.0001,.003,.01,.03,.1])for(let s of [-2,-1,0,1,2]){mass(M,e,s);tests++}
return {status:"PASS",models,rows,determinant_checks:tests}
}
console.log(JSON.stringify(run(require("../data/toe_20261129_native_E6_cubic_tensor.json"),require("../data/toe_20261130_clockwork_and_SM_flavor_RG.json")),null,2));
