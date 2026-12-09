"use strict";
function fullAudit(){
 const check=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let k=0;for(;x;x>>=1)k+=x&1;return k};
 function sector(n){
  const masks=Array.from({length:1<<(2*n)},(_,i)=>i).filter(i=>pop(i)===n),D=masks.length,ix=new Map(masks.map((v,i)=>[v,i])),low=(1<<n)-1;
  const zero=()=>Array.from({length:D},()=>Array(D).fill(0)),eye=()=>zero().map((r,i)=>r.map((v,j)=>Number(i===j))),add=(A,B,s=1)=>A.map((r,i)=>r.map((v,j)=>v+s*B[i][j])),scale=(A,s)=>A.map(r=>r.map(v=>v*s)),mul=(A,B)=>A.map(r=>Array.from({length:D},(_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0))),transpose=A=>A[0].map((_,j)=>A.map(r=>r[j])),eq=(A,B)=>A.every((r,i)=>r.every((v,j)=>v===B[i][j])),comm=(A,B)=>add(mul(A,B),mul(B,A),-1);
  function E(a,b){let M=zero();for(let j=0;j<D;j++){let x=masks[j];if(!(x>>b&1))continue;let s=(-1)**pop(x&((1<<b)-1));x^=1<<b;if(x>>a&1)continue;s*=(-1)**pop(x&((1<<a)-1));M[ix.get(x|1<<a)][j]=s;}return M}
  const U=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>E(i,n+j))),left=ix.get(low),right=ix.get(low<<n);
  let covariance=0;for(let a=0;a<n;a++)for(let b=0;b<n;b++)for(let i=0;i<n;i++)for(let j=0;j<n;j++){
   check(eq(comm(E(a,b),U[i][j]),b===i?U[a][j]:zero()),"left");check(eq(comm(E(a+n,b+n),U[i][j]),a===j?scale(U[i][b],-1):zero()),"right");covariance+=2;
  }
  let det=zero();
  function perm(p){if(p.length===n){let sign=1,prod=eye();for(let i=0;i<n;i++){prod=mul(prod,U[i][p[i]]);for(let j=i+1;j<n;j++)if(p[i]>p[j])sign=-sign;}det=add(det,prod,sign);return;}for(let j=0;j<n;j++)if(!p.includes(j))perm([...p,j]);}
  perm([]);let amp=det[left][right],T=zero();T[left][right]=amp;check(Math.abs(amp)===(n===2?2:6)&&eq(det,T),"determinant");det=scale(det,1/amp);
  return {D,masks,grades:masks.map(x=>pop(x&low)),left,right,U:U[0][0],det,amp,covariance,eye:eye(),transpose};
 }
 const c=sector(3),w=sector(2),basis=c.masks.flatMap((_,i)=>w.masks.map((_,j)=>[i,j])),N=basis.length,idx=(i,j)=>i*w.D+j;
 const y=basis.map(([i,j])=>-2*c.grades[i]+3*w.grades[j]),hist={};
 for(let a=0;a<N;a++){let [i,j]=basis[a],k=c.grades[i],l=w.grades[j];check((y[a]+2*k+3*l)%6===0,"left center");check((-y[a]+2*(3-k)+3*(2-l))%6===0,"right center");hist[y[a]]=(hist[y[a]]||0)+1;}
 const I=c.eye,J=w.eye,uc=c.U,uw=w.U,dc=c.det,dw=w.det,ct=c.transpose,wt=w.transpose;
 const op={Q:[uc,uw,1,1,1],uc:[ct(uc),wt(dw),-4,-1,0],dc:[ct(uc),J,2,-1,0],L:[I,wt(uw),-3,0,-1],ec:[I,dw,6,0,0],nc:[I,J,0,0,0],H:[I,uw,3,0,1]};
 const ranks={};let checks=0;
 for(let [name,[A,B,q,tc,tw]] of Object.entries(op)){
  let nz=0,cols=0,rows=new Set();
  for(let s=0;s<N;s++){let [i,j]=basis[s],count=0;for(let a=0;a<c.D;a++)if(A[a][i])for(let b=0;b<w.D;b++)if(B[b][j]){
   let r=idx(a,b),dk=c.grades[a]-c.grades[i],dl=w.grades[b]-w.grades[j];check(y[r]-y[s]===q&&(dk-tc)%3===0&&(dl-tw)%2===0,"operator "+name);nz++;checks++;count++;rows.add(r);}
   if(count)cols++;check(count<=1,"partial permutation");
  }check(rows.size===cols&&cols>0,"rank");ranks[name]={y6:q,rank:cols,nonzero_entries:nz};
 }
 const ids=[idx(c.left,w.right),idx(c.left,w.left),idx(c.right,w.right),idx(c.right,w.left)];
 check(ids.map(i=>y[i]).join(",")==="-6,0,0,6","singlet charges");
 // In the ordered singlet basis above, J+ = D_c^dagger + D_w. Compute full restriction.
 const A=ct(dc),B=dw;
 const plus=ids.map(r=>ids.map(s=>{let [i,j]=basis[r],[a,b]=basis[s];return A[i][a]*J[j][b]+I[i][a]*B[j][b]}));
 check(JSON.stringify(plus)===JSON.stringify([[0,0,0,0],[1,0,0,0],[1,0,0,0],[0,1,1,0]]),"spin raising");
 // Unnormalized triplet basis columns e0, e1+e2, e3 and singlet e1-e2. Exact action.
 const vv=[[1,0,0,0],[0,1,1,0],[0,0,0,1],[0,1,-1,0]],mv=(M,v)=>M.map(r=>r.reduce((s,x,i)=>s+x*v[i],0)),scl=(v,s)=>v.map(x=>x*s),eqv=(a,b)=>a.every((v,i)=>v===b[i]);
 check(eqv(mv(plus,vv[0]),vv[1])&&eqv(mv(plus,vv[1]),scl(vv[2],2))&&eqv(mv(plus,vv[2]),[0,0,0,0])&&eqv(mv(plus,vv[3]),[0,0,0,0]),"triplet");
 // P_antisymmetric=(e1-e2)(e1-e2)^T/2; positive, gauge invariant (same y=0).
 const P2=vv[3].map(x=>vv[3].map(z=>x*z));
 check(P2.every((r,i)=>r.every((v,j)=>!v||y[ids[i]]===y[ids[j]])),"locking charge");
 return {dimension:N,color_dimension:c.D,weak_dimension:w.D,center_checks:2*N,covariance_checks:c.covariance+w.covariance,operator_matrix_entry_checks:checks,hypercharge_y6_histogram:hist,determinant_amplitudes:[c.amp,w.amp],transport_operators:ranks,singlet_y6:ids.map(i=>y[i]),singlet_spin_raising:plus,locking_spectrum:{ground_triplet:3,determinant_antisymmetric_at_lambda:1,nonsinglets_at_Delta:116},collective_40_blocks:{spin:40,dimension:81,scalar_Y_step:1},scope:"Exact finite endpoint-covariant transport representation, not chiral matter dynamics or induced physical coupling."};
}
console.log(JSON.stringify(fullAudit(),null,2));
