"use strict";
// Standalone exact verifier; run with node.
function audit(){
 const assert=(b,msg)=>{if(!b)throw Error(msg)};
 const names=["Q","uc","dc","L","ec","nc","H"], y=[1,-4,2,-3,6,0,3], t=[1,-1,-1,0,0,0,0], d=[1,0,0,1,0,0,1], mult=[6,3,3,2,1,1];
 const mod=(a,n)=>(a%n+n)%n, half=y.map((v,i)=>(v+2*t[i])/3);
 const anomaly=q=>({SU3:2*q[0]+q[1]+q[2],SU2:3*q[0]+q[3],gravity:mult.reduce((a,m,i)=>a+m*q[i],0),cubic:mult.reduce((a,m,i)=>a+m*q[i]**3,0)});
 const yuk=q=>[q[0]+q[1]+q[6],q[0]+q[2]-q[6],q[3]+q[4]-q[6],q[3]+q[5]+q[6]];
 assert(y.every((v,i)=>mod(v+2*t[i]+3*d[i],6)===0),"center");
 assert(half.every(Number.isInteger),"half");
 assert(Object.values(anomaly(y)).every(x=>x===0),"Y anomaly");
 assert(anomaly(half).SU2===2&&anomaly(half).cubic===-12,"shift anomaly");
 assert(yuk(half).every(x=>x===0),"Y+B Yukawas");
 const repaired=[];
 for(let n=-101;n<=101;n+=2){
  let q=[n,-n-1,-n+1,-3*n,3*n+1,3*n-1,1];
  assert(Object.values(anomaly(q)).every(x=>x===0)&&yuk(q).every(x=>x===0),"family repair");
  assert(q.every((v,i)=>mod(v-half[i],2)===0),"congruences");
  if(Math.abs(n)<=3)repaired.push({n,charge2:q,BminusL_coefficient:(3*n-1)/2});
 }
 const cochars={cover:[6,[0,0,0],[0,0]],Z2:[3,[0,0,0],[1,-1]],Z3:[2,[-1,-1,2],[0,0]],Z6:[1,[1,1,-2],[1,-1]]}, cn={};
 for(const [name,[p,C,W]] of Object.entries(cochars)){
  let charges={};
  for(let i=0;i<names.length;i++){
   let a=t[i]?C.map(x=>x*t[i]):[0], b=d[i]?W:[0];
   let n=a.flatMap(c=>b.map(w=>p*y[i]+2*c+3*w));
   assert(n.every(x=>x%6===0),"cocharacter integral "+name+names[i]);charges[names[i]]=n.map(x=>x/6);
  }
  let minC=Infinity,minW=Infinity;
  for(let a=-12;a<=12;a++)for(let b=-12;b<=12;b++){let c=-a-b;if([a,b,c].every(v=>mod(v-C[0],3)===0))minC=Math.min(minC,a*a+b*b+c*c);}
  for(let a=-12;a<=12;a++)if(mod(a-W[0],2)===0)minW=Math.min(minW,2*a*a);
  assert(minC===C.reduce((a,x)=>a+x*x,0)&&minW===W.reduce((a,x)=>a+x*x,0),"minimal norm");
  cn[name]={p,color_times3:C,weak_times2:W,charge_eigenvalues:charges,kinetic_weights:[p*p,minW/2,2*minC/9]};
 }
 const MZ=91.1876,Mpl=1.221e19,target=80*Math.PI, inv=[127.951*(1-.23122),127.951*.23122,1/.1180], beta=[41/6,-19/6,-7];
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), running={};
 for(const [name,w] of Object.entries({...Object.fromEntries(Object.entries(cn).map(([k,v])=>[k,v.kinetic_weights])),pure_half:[4,0,0]})){
  let start=dot(w,inv),slope=-dot(w,beta)/(2*Math.PI),end=start+slope*Math.log(Mpl/MZ),log10=Math.log10(MZ)+(target-start)/slope/Math.LN10;
  running[name]={weights:w,at_MZ:start,at_Mpl:end,at_1p4e16:start+slope*Math.log(1.4e16/MZ),formal_match_log10_GeV:log10,inside:target>=Math.min(start,end)&&target<=Math.max(start,end)};
 }
 assert(running.pure_half.inside&&Object.keys(cn).every(k=>!running[k].inside),"running window");
 const pop=n=>{let c=0;while(n){c+=n&1;n>>=1}return c};
 const basis=Array.from({length:64},(_,i)=>i).filter(n=>pop(n)===3),N=basis.length,index=new Map(basis.map((v,i)=>[v,i]));
 const zeros=()=>Array.from({length:N},()=>Array(N).fill(0)),add=(A,B,s=1)=>A.map((r,i)=>r.map((v,j)=>v+s*B[i][j])),scale=(A,s)=>A.map(r=>r.map(v=>s*v)),mul=(A,B)=>A.map(r=>Array.from({length:N},(_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0))),tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),eq=(A,B)=>A.every((r,i)=>r.every((v,j)=>v===B[i][j])),comm=(A,B)=>add(mul(A,B),mul(B,A),-1);
 const E=(a,b)=>{let M=zeros();for(let j=0;j<N;j++){let x=basis[j];if(!(x>>b&1))continue;let s=(-1)**pop(x&((1<<b)-1));x^=1<<b;if(x>>a&1)continue;s*=(-1)**pop(x&((1<<a)-1));x|=1<<a;M[index.get(x)][j]=s;}return M};
 const U=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>E(i,j+3))),NL=add(add(E(0,0),E(1,1)),E(2,2));let covariance=0;
 for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let i=0;i<3;i++)for(let j=0;j<3;j++){
  assert(eq(comm(E(a,b),U[i][j]),b===i?U[a][j]:zeros()),"left covariance");
  assert(eq(comm(E(a+3,b+3),U[i][j]),a===j?scale(U[i][b],-1):zeros()),"right covariance");covariance+=2;
 }
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)assert(eq(comm(NL,U[i][j]),U[i][j]),"unit step");
 let determinant=zeros();
 for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)if(new Set([a,b,c]).size===3){let sign=(-1)**(Number(a>b)+Number(a>c)+Number(b>c));determinant=add(determinant,mul(mul(U[0][a],U[1][b]),U[2][c]),sign);}
 const left=index.get(7),right=index.get(56),amp=determinant[left][right],expected=zeros();expected[left][right]=amp;
 assert(Math.abs(amp)===6&&eq(determinant,expected),"determinant rank one");
 const J=scale(determinant,1/amp),P=zeros();P[left][left]=P[right][right]=1;
 assert(eq(comm(NL,J),scale(J,3))&&eq(mul(J,J),zeros()),"det step and nilpotence");
 for(let a=0;a<3;a++)for(let b=0;b<3;b++){
  for(let shift of [0,3]){let T=a===b?add(E(a+shift,a+shift),E(2+shift,2+shift),-1):E(a+shift,b+shift);assert(eq(comm(T,J),zeros()),"det SU3 scalar");}
  assert(eq(mul(mul(P,U[a][b]),P),zeros()),"single color hop absent in singlets");
 }
 const grades=[0,0,0,0];for(const x of basis)grades[pop(x&7)]++;
 assert(grades.join(",")==="1,9,9,1","grade census");
 let fundamentalFromRight=0;for(let a=0;a<3;a++)for(let b=0;b<3;b++)fundamentalFromRight+=U[a][b].reduce((s,r)=>s+r[right]**2,0);
 assert(fundamentalFromRight===9,"colored hop");
 const K=80;let dickeChecks=0;
 for(let k=0;k<=K;k++){let downUp=(K-k)*(k+1),upDown=k*(K-k+1);assert(upDown-downUp===2*k-K,"collective bracket");assert(downUp===40*41-(k-40)*(k-39),"spin40 ladder");dickeChecks+=2;}
 return {scope:"Exact integer charge/anomaly and Fock operator tests; conditional one-loop kinetic comparator, no physical coupling derived.",fields:names,y6:y,twice_Y_plus_B:half,anomaly_Y6:anomaly(y),anomaly_twice_Y_plus_B:anomaly(half),yukawa_Y_plus_B:yuk(half),repair_integer_cases:102,repair_examples:repaired,cocharacters:cn,running,spin40_inverse_link_target:target,rishon:{dimension:N,left_number_grade_dims:grades,covariance_checks:covariance,determinant_amplitude:amp,determinant_rank:1,fundamental_projected_to_singlets_zero:true,fundamental_from_right_total_norm_squared:fundamentalFromRight,collective_copies:K,collective_spin:40,singlet_collective_dim:81,collective_checks:dickeChecks},minimal_color_resolved_dimension:{one_endpoint_81:27+54*3,two_endpoints_81:27+54*9,two_endpoints_241:81+160*9}};
}
console.log(JSON.stringify(audit(),null,2));
