"use strict";
function verify(){
const assert=(b,m)=>{if(!b)throw Error(m)},sum=a=>a.reduce((x,y)=>x+y,0);
const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const transpose=M=>M[0].map((_,j)=>M.map(row=>row[j]));
const mm=(A,B)=>A.map(row=>transpose(B).map(col=>sum(row.map((x,i)=>x*col[i]))));
const eq=(A,B)=>A.every((r,i)=>r.every((x,j)=>x===B[i][j]));
const zeros=(n,m)=>Array.from({length:n},()=>Array(m).fill(0));
const E=eye(4),D4=[],ten=E.slice();
for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){ten.push(E[i].map((x,t)=>x+E[j][t]));for(const s of [-1,1])D4.push(E[i].map((x,t)=>x+s*E[j][t]))}
let out={};
for(const [name,K,d,invNumer] of [["D4",D4,6,eye(4)],["ten",ten,21,eye(4).map(r=>r.map(x=>7*x-1))]]){
 const n=K.length,KT=transpose(K),Pnum=mm(mm(K,invNumer),KT),C=eye(n).map((r,i)=>r.map((x,j)=>d*x-Pnum[i][j]));
 assert(eq(mm(C,K),zeros(n,4)),"background annihilator");
 assert(eq(mm(C,C),C.map(r=>r.map(x=>d*x))),"idempotent");
 assert(eq(C,transpose(C)),"symmetric");
 const trace=sum(C.map((r,i)=>r[i]));assert(trace===d*(n-4),"rank");
 assert(eq(mm(mm(KT,C),K),zeros(4,4)),"stress");
 // Stress for arbitrary symmetric inverse metric perturbations independent of fixed background.
 let metricChecks=0;
 for(let i=0;i<4;i++)for(let j=i;j<4;j++){
 const h=zeros(4,4);h[i][j]=h[j][i]=1;
 const dX=mm(mm(K,h),KT);
 assert(sum(C.map((r,k)=>sum(r.map((x,l)=>x*dX[k][l]))))===0,"all background metric derivatives");metricChecks++;
 }
 out[name]={phase_count:n,projector_denominator:d,projector_numerator:C,rank:n-4,zero_eigenvalues:4,positive_eigenvalues:n-4,stress_zero:true,background_metric_checks:metricChecks,quadratic_metric_mass_rank:0,scalar_principal_rank_nonnull:n-4};
}
// exact residual bound controls PSD A diag: best residual >=1/2, approached SPD.
out.PSD_residual=[];for(const t of [1,0.1,0.01,0.001,0]){
const norm2=t*t+3,inner=3-t,res=Math.sqrt(1-inner*inner/(4*norm2));assert(res>=0.5-1e-12,"bound");
out.PSD_residual.push({time_diagonal:t,relative_residual:res});
}
return out;
}
console.log(JSON.stringify(verify(),null,2));
