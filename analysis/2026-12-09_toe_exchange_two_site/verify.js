"use strict";
function verify(){
const ck=(b,m)=>{if(!b)throw Error(m)},choose=(n,k)=>{if(n<k)return 0;let a=1;for(let i=1;i<=k;i++)a=a*(n-i+1)/i;return Math.round(a)};
const d=Array.from({length:9},(_,l)=>choose(l+9,9)-choose(l+7,9)),A=[],B=[],c=[];
for(let l=0;l<=8;l++){B[l]=l?d[l-1]*A[l-1]/d[l]:0;A[l]=136-l*(l+8)-B[l];ck(A[l]>=-1e-10&&B[l]>=0,"positive reduced norm");if(l)c.push(A[l-1]*B[l])}
ck(Math.abs(A[8])<1e-10&&Math.abs(B[1]-13.6)<1e-12,"closure");
const diag=Array.from({length:9},(_,l)=>2*l*(l+8));
function eigen(t){
 let H=diag.map((v,i)=>diag.map((_,j)=>i===j?v:Math.abs(i-j)===1?-t*Math.sqrt(c[Math.min(i,j)]):0));
 for(let n=0;n<10000;n++){let p=0,q=1,max=0;for(let i=0;i<9;i++)for(let j=i+1;j<9;j++)if(Math.abs(H[i][j])>max){max=Math.abs(H[i][j]);p=i;q=j}if(max<1e-12)break;
 let theta=.5*Math.atan2(2*H[p][q],H[q][q]-H[p][p]),s=Math.sin(theta),co=Math.cos(theta),app=H[p][p],aqq=H[q][q],apq=H[p][q];
 for(let k=0;k<9;k++)if(k!==p&&k!==q){let a=H[k][p],b=H[k][q];H[k][p]=H[p][k]=co*a-s*b;H[k][q]=H[q][k]=s*a+co*b}
 H[p][p]=co*co*app-2*s*co*apq+s*s*aqq;H[q][q]=s*s*app+2*s*co*apq+co*co*aqq;H[p][q]=H[q][p]=0;
 }return H.map((r,i)=>r[i]).sort((a,b)=>a-b)
}
const e2=-c[0]/18,e4=c[0]**2/18**3-c[0]*c[1]/(18**2*40);
const points=[0,.001,.005,.01,.02,.03,.04,.05,.06,.08,.1,.2,.5,1].map(t=>{const E=eigen(t);return {t,singlet_energy:E[0],singlet_gap:E[1]-E[0],perturbation4:e2*t*t+e4*t**4,full_ground_guaranteed:t<9/136,full_gap_lower:t<9/136?9-136*t:null}});
ck(Math.abs(points[1].singlet_energy-points[1].perturbation4)<1e-10,"small t series");
return {harmonic_dimensions:d,raising_norms:A,lowering_norms:B,bond_offdiag_squared:c,second_order:e2,fourth_order:e4,points,normalization:{J2:136,X2:272,t_over_parallel_J:2},cubic_RPA_t:9/(12*13.6),parallel_J:9/(24*13.6),first_order_band_t:9/(6*13.6)};
}
console.log(JSON.stringify(verify(),null,2));
