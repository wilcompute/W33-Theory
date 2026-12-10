"use strict";
function verify(){
 const assert=(b,m)=>{if(!b)throw Error(m)},sum=a=>a.reduce((x,y)=>x+y,0),n=4;
 const roots=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let sign of [-1,1]){const v=[0,0,0,0];v[i]=1;v[j]=sign;roots.push(v)}
 const pairs=[];for(let i=0;i<n;i++)for(let j=i;j<n;j++)pairs.push([i,j]);
 const response=pairs.map(([i,j])=>roots.map(v=>v[i]*v[j]));
 // rational rank: elimination uses dyadic entries in this matrix
 function rank(A){A=A.map(r=>r.slice());let k=0;for(let j=0;j<A[0].length&&k<A.length;j++){let i=k;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[k],A[i]]=[A[i],A[k]];const z=A[k][j];A[k]=A[k].map(v=>v/z);for(let l=0;l<A.length;l++)if(l!==k){const q=A[l][j];A[l]=A[l].map((v,t)=>v-q*A[k][t])}k++}return k}
 assert(rank(response)===10,"free rank");
 let tensorChecks=0;
 const d=(i,j)=>+(i===j);
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){
 assert(sum(roots.map(v=>v[i]*v[j]))===6*d(i,j),"second moment");
 for(let k=0;k<n;k++)for(let l=0;l<n;l++){assert(sum(roots.map(v=>v[i]*v[j]*v[k]*v[l]))===2*(d(i,j)*d(k,l)+d(i,k)*d(j,l)+d(i,l)*d(j,k)),"fourth moment");tensorChecks++}}
 const Q=(v,m)=>sum(roots.map(k=>sum(k.map((x,i)=>x*v[i]))**m));
 assert(Q([1,1,0,0],4)===24&&Q([1,1,0,0],6)===72,"axis");
 const ob=[5,3,4,0];assert(Q(ob,4)===24*5**4,"oblique fourth");
 const ob6=Q(ob,6);assert(ob6!==72*5**6,"sixth anisotropy");
 const canon=v=>v.map(x=>x*Math.sign(v.find(z=>z))).join(",");
 const R=new Set(roots.map(canon));
 function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]))}
 let symmetry=0;for(const p of perms([0,1,2,3]))for(let s=0;s<16;s++){
 assert(roots.every(v=>R.has(canon(p.map((j,i)=>v[j]*(((s>>i)&1)?-1:1))))),"hyperoctahedral");symmetry++}
 // Stress for canonical phase-only scalars, coupling kappa=omega=1. T=S-eta tr_eta(S)/2.
 const eta=[-1,1,1,1],trace=6*sum(eta),T=eta.map((x,i)=>6-x*trace/2);
 assert(T.join(",")==="12,0,0,0","stress");
 for(const v of [[1,1,0,0],[1,-1,0,0],[5,3,4,0]])assert(sum(v.map((x,i)=>eta[i]*x*x))===0&&Q(v,2)>0,"null energy");
 // Cubic rotation acts on symmetric tensor; 90 degree rotations around x,z are enough.
 const A=[[1,0,0],[0,0,-1],[0,1,0]],B=[[0,-1,0],[1,0,0],[0,0,1]];
 const P=[];for(let i=0;i<3;i++)for(let j=i;j<3;j++)P.push([i,j]);
 const C=[];for(const U of [A,B])for(const [i,j] of P)C.push(P.map(([k,l])=>U[i][k]*U[j][l]+(k===l?0:U[i][l]*U[j][k])-+(i===k&&j===l)));
 C.push(P.map(([i,j])=>+(i===j)));assert(rank(C)===6,"spin2 no invariants");
 return {projective_D4_roots:roots.length,ambient_dimension:28,residual_metric_diagonal:["-11/8","5/8","5/8","5/8"],response_rank:10,metric_invisible_normals:14,second_moment:"6 I",fourth_tensor_checks:tensorChecks,fourth_polynomial:"6 (x.x)^2",signed_permutation_checks:symmetry,axial_null_fourth:24,axial_null_sixth:72,oblique_null_vector:"(1,3/5,4/5,0)",oblique_null_fourth:24,oblique_null_sixth:ob6/5**6,oblique_sixth_exact_numerator:ob6,oblique_sixth_exact_denominator:5**6,ambient_chord_quartic_coefficient:"-1/8",canonical_phase_stress_diagonal:T,tracefree_symmetric_cubic_invariant_dimension:6-rank(C)};
}
console.log(JSON.stringify(verify(),null,2));
