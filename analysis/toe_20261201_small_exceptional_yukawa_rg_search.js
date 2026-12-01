const D=require('../data/toe_20261201_small_exceptional_mixed_rg.json');
function run(D){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),norm=a=>Math.sqrt(dot(a,a)),ok=(x,m)=>{if(!x)throw Error(m)},frac=s=>{let a=s.split("/").map(Number);return a[0]/(a[1]||1)};
let group=[0,1,0,1,0,1,2,3,4,2,3,4,2,3,4,5,6,5,6,5,6,7],rep=I(8).map(i=>group.indexOf(i)),B=I(22).map(()=>I(8).map(()=>I(8).map(()=>0)));for(let [i,j,k,v] of D.sparse_symmetric_beta){let a=group[j],b=group[k],q=frac(v);B[i][a][b]+=q;if(j!==k)B[i][b][a]+=q}for(let i=0;i<22;i++)ok(B[i].every((r,j)=>r.every((v,k)=>Math.abs(v-B[rep[group[i]]][j][k])<1e-10)),"permutation symmetry");
B=rep.map(i=>B[i]);let G=rep.map(i=>D.gauge[i]),L=rep.map(i=>D.gauge_linear[i]),Y=[20,20,20,20,20,10,10,0];
function beta(x,y,b0=0){return B.map((a,i)=>sum(a.flatMap((r,j)=>r.map((v,k)=>v*x[j]*x[k])))+(L[i]+Y[i]*y+2*b0)*x[i]+G[i]+(i===0?-10*y*y:i===1?4*y*y:0))}
function jac(x,y,b0){return B.map((a,i)=>a.map((r,j)=>dot(r,x)+sum(a.map((rr,k)=>rr[j]*x[k]))+(i===j?L[i]+Y[i]*y+2*b0:0)))}
function solve(A,b){let n=b.length,M=A.map((r,i)=>[...r,b[i]]);for(let i=0;i<n;i++){let k=i;for(let j=i+1;j<n;j++)if(Math.abs(M[j][i])>Math.abs(M[k][i]))k=j;if(Math.abs(M[k][i])<1e-16)return null;[M[i],M[k]]=[M[k],M[i]];let d=M[i][i];for(let j=i;j<=n;j++)M[i][j]/=d;for(let k=0;k<n;k++)if(k!==i){let d=M[k][i];for(let j=i;j<=n;j++)M[k][j]-=d*M[i][j]}}return M.map(r=>r[n])}
let seed=1818,rnd=()=>((seed=(1664525*seed+1013904223)>>>0)/2**32),rows=[];
for(let [label,y,b0] of [["gauge-only",0,0],["diagonal Yukawa fixed gauge",52/15,0],["8 spectator pairs AF",51/15,1],["original field content AF",19/15,33]]){
 let best={res:Infinity},roots=[];for(let t=0;t<160;t++){let x=I(8).map(()=>2*rnd()-1);if(t===0)x=I(8).map(()=>0);let damp=1;
 for(let k=0;k<180;k++){let r=beta(x,y,b0),v=norm(r);if(v<best.res)best={res:v,x:x.slice(),beta:r};if(v<1e-8){if(!roots.some(a=>norm(a.map((v,j)=>v-x[j]))<1e-5))roots.push(x.slice());break}let J=jac(x,y,b0),A=I(8).map(i=>I(8).map(j=>sum(J.map(r=>r[i]*r[j]))+(i===j?damp:0))),b=I(8).map(i=>-sum(J.map((a,j)=>a[i]*r[j]))),dx=solve(A,b);if(!dx)break;let xx=x.map((v,i)=>v+dx[i]),vv=norm(beta(xx,y,b0));if(vv<v){x=xx;damp=Math.max(1e-8,damp/3)}else damp=Math.min(1e16,damp*8);if(norm(dx)<1e-10||damp===1e16)break}
 }
rows.push({label,y,b0,best,roots})}
return {group,rep,G,L,Y,B,rows,scope:"Permutation-symmetric 8-dimensional slice of 22 quartics, with three diagonal one-Weyl-per-scalar Yukawas or no Yukawas; 160 deterministic LM starts per case. Negative search is not a proof. Spectator Dirac27 pairs no Yukawas; one-loop ratio test only."}
}
console.log(JSON.stringify(run(D),null,2));
