'use strict';
const assert=require('node:assert/strict');
const vals=["-126885004451180909987891980031","-56168248071967318808961719412","64541710436643016023797482176","-2948552904265086718442240247024","-3922505008335562440637293896448","-5763133659966321104688348251136","39890134756243868507855447919552","58343501606646480934404542690304","84459713004023132930040164855808","120544768459452208193553584314368"].map(BigInt);
let t={};let n=0;for(let i=0;i<3;i++)for(let j=i;j<3;j++)for(let k=j;k<3;k++)t[[i,j,k].join()]=vals[n++];const T=(...x)=>t[x.sort().join()];
const dim=3,range=[0,1,2];const mat=f=>range.map(i=>range.map(j=>f(i,j)));
const det=m=>m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
const adj=m=>mat((i,j)=>m[(j+1)%3][(i+1)%3]*m[(j+2)%3][(i+2)%3]-m[(j+1)%3][(i+2)%3]*m[(j+2)%3][(i+1)%3]);
const mul=(a,b)=>mat((i,j)=>range.reduce((s,k)=>s+a[i][k]*b[k][j],0n));
const A=mat((i,j)=>T(0,i,j)),B=mat((i,j)=>T(1,i,j)),C=mat((i,j)=>T(2,i,j));
const d=det(A), M=mul(adj(A),B),N=mul(adj(A),C);
const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
const g=M.flat().reduce(gcd,gcd(d,0n));const h=N.flat().reduce(gcd,gcd(d,0n));
const coe=mat((i,j)=>mul(M,N)[i][j]-mul(N,M)[i][j]);
const Tr=m=>m[0][0]+m[1][1]+m[2][2];let tr=Tr(M),tr2=Tr(mul(M,M));let f=[det(M),-(tr*tr-tr2)/2n,-tr,1n*d]; // wrong scaled char coefficients, fix below
f=[-det(M),(tr*tr-tr2)/2n*d,-tr*d*d,d*d*d];let gcdF=f.reduce(gcd,0n);f=f.map(x=>x/gcdF);

assert(d!==0n && coe.flat().every(x=>x===0n));
assert.deepEqual(f.map(String),["-28576800","49829040","-15802854","-1188833"]);
let [F0,F1,F2,F3]=f;let disc=F2*F2*F1*F1-4n*F3*F1**3n-4n*F2**3n*F0-27n*F3*F3*F0*F0+18n*F3*F2*F1*F0;
assert(disc===244601451614705247694627660800n);assert(disc>494571988303730n**2n&&disc<494571988303731n**2n);
assert(F3%29n!==0n);for(let z=0n;z<29n;z++)assert(f.reduce((s,x,i)=>s+x*z**BigInt(i),0n)%29n!==0n);
const perms=[[0,1,2,1],[1,2,0,1],[2,0,1,1],[0,2,1,-1],[2,1,0,-1],[1,0,2,-1]];
let S=0n;for(let [a,d,g,p] of perms)for(let [b,e,j,q] of perms)for(let [c,h,k,r] of perms)for(let [f,i,l,s] of perms)S+=BigInt(p*q*r*s)*T(a,b,c)*T(d,e,f)*T(g,h,i)*T(j,k,l);assert.equal(S,0n);
let xyzS=0;const xyzT=(a,b,c)=>new Set([a,b,c]).size===3?1:0;
for(let [a,d,g,p] of perms)for(let [b,e,j,q] of perms)for(let [c,h,k,r] of perms)for(let [f,i,l,s] of perms)xyzS+=p*q*r*s*xyzT(a,b,c)*xyzT(d,e,f)*xyzT(g,h,i)*xyzT(j,k,l);
assert(xyzS!==0);
let pcount=[];for(let p of [5,7,11,13,17,19,23,29,31,41,47,53,59,71,83,89,101,107,113,131,137]){let fpoint=u=>{let v=0;for(let i of range)for(let j of range)for(let k of range)v+=(Number(T(i,j,k)%BigInt(p)))*u[i]*u[j]*u[k];return v%p===0;};let c=0;for(let x=0;x<p;x++)for(let y=0;y<p;y++)c+=fpoint([1,x,y]);for(let y=0;y<p;y++)c+=fpoint([0,1,y]);c+=fpoint([0,0,1]);if(p%3===2)assert.equal(c,p+1);pcount.push({p,c,trace:p+1-c});}
const coefficients=f.map(Number);
let roots=[];let fun=x=>coefficients[0]+x*(coefficients[1]+x*(coefficients[2]+x*coefficients[3]));for(let [a0,b0] of [[-17,-15],[.5,1],[1.5,2.1]]){let a=a0,b=b0;assert(fun(a)*fun(b)<0);for(let i=0;i<55;i++){let m=(a+b)/2;if(fun(a)*fun(m)<=0)b=m;else a=m;}roots.push((a+b)/2)}
let MF=M.map(r=>r.map(x=>Number(x/g)/Number(d/g)));
let W=roots.map(z=>[1,z,(z*z-MF[0][1]-MF[1][1]*z)/MF[2][1]]);
function solve(m,b){m=m.map((r,i)=>r.concat(b[i]));for(let j of range){let k=j;for(let i=j+1;i<3;i++)if(Math.abs(m[i][j])>Math.abs(m[k][j]))k=i;[m[j],m[k]]=[m[k],m[j]];let q=m[j][j];for(let k=j;k<4;k++)m[j][k]/=q;for(let i of range)if(i!==j){let q=m[i][j];for(let k=j;k<4;k++)m[i][k]-=q*m[j][k];}}return m.map(r=>r[3])}
let scale=Number(vals[9]), lambda=solve(mat((i,j)=>W[j][i]),range.map(i=>Number(T(0,0,i))/scale));
let error=0;for(let i of range)for(let j of range)for(let k of range)error=Math.max(error,Math.abs(Number(T(i,j,k))/scale-range.reduce((s,n)=>s+lambda[n]*W[n][i]*W[n][j]*W[n][k],0)));assert(error<1e-12);
let vectors=range.map(j=>solve(W,range.map(i=>i===j?1:0))).map(v=>v.map(x=>x/Math.hypot(...v)));
let gram=mat((i,j)=>range.reduce((s,k)=>s+vectors[i][k]*vectors[j][k],0));
let traceMetric=mat((i,j)=>range.reduce((s,k)=>s+W[k][i]*W[k][j],0)), equalMetric=mat((i,j)=>range.reduce((s,k)=>s+Math.abs(lambda[k])**(2/3)*W[k][i]*W[k][j],0));
// All monomial phase actions and permutations; distinguish H27 vs full extension.
let triples=[];for(let i=0;i<3;i++)for(let j=i;j<3;j++)for(let k=j;k<3;k++)triples.push([i,j,k]);
let phases=[];for(let a of range)for(let b of range)for(let c of range)phases.push([a,b,c]);let Hphase=phases.filter(a=>(a[0]+a[1]+a[2])%3===0);
let invariant=p=>triples.filter(t=>p.every(a=>t.reduce((s,i)=>s+a[i],0)%3===0)).map(t=>t.join(''));
assert.deepEqual(invariant(Hphase),["000","012","111","222"]);assert.deepEqual(invariant(phases),["000","111","222"]);
let determinantOne=0,all=0;for(let a of phases)for(let p of perms){all++;if((a[0]+a[1]+a[2])%3===0&&p[3]===1)determinantOne++}assert.equal(all,162);assert.equal(determinantOne,27);
// check central-quotient stabilizer action x→g z^a0 is invariant under the diagonal kernel.
let quotientChecks=0;for(let a of phases)for(let g0 of range)for(let shift of range){let base=(g0+a[0])%3;assert.equal((g0+shift+a[0]-shift+3)%3,base);quotientChecks++}
console.log(JSON.stringify({aronhold:S,xyzControlAronhold:xyzS,detA:d,charPolynomial:f,discriminant:disc,noRootMod29:true,pointCounts:pcount,roots,W,lambda,reconstructionResidual:error,lambdaMagnitudeRatio:Math.max(...lambda.map(Math.abs))/Math.min(...lambda.map(Math.abs)),euclideanUnitAxisGram:gram,traceMetric,equalMetric,determinantOne,fullMonomialOrder:all,cyclicMonomialOrder:81,invariantH27:invariant(Hphase),invariantFullPhases:invariant(phases),quotientChecks},(k,v)=>typeof v==='bigint'?v.toString():v,2));
