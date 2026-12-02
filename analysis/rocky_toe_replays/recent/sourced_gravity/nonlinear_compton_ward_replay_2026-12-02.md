# Nonlinear scalar Compton Ward benchmark

Conventions: all external momenta incoming, eta=(-1,1,1,1), scalar mass one; strip common coupling and i factors. Expand S=-1/2∫sqrt(-g)(g^μν ∂μφ ∂νφ+φ²). Let J=sqrt(-g), A=Jg^{-1}. Bilinear kinetic kernel V=A^{μν}p_μ r_ν−J; flat inverse propagator F(p)=−p²−1. Use exact first and mixed second variations of J, A in a and b, giving V1 and V2 without fitted coefficients. Scalar two-exchange Ward is V2−V1 G V1−V1 G V1. For a=ℒξ η, diffeomorphism invariance gives this matter sum equal to −V1[ℒξ b] on shell. The pure-gravity cubic identity δ_0 S_3+δ_1 S_2=0 gives contracted graviton t exchange +V1[ℒξ b]: when b is on shell, the contracted cubic vertex is −K_EH ℒξ b on the exchanged leg; the internal propagator cancels K and conserved on-shell scalar current kills pure gauge terms. This evaluates the contracted graviton exchange by the exact cubic Noether identity, not by independently expanding and tensor-contracting all Einstein-Hilbert cubic terms. Reference controls: https://arxiv.org/abs/gr-qc/0411023.

Exact rational witness: p=(5/3,0,0,4/3), q=(1,1,0,0), k=(-5/8,0,-5/8,0), r=-p-q-k, ξ=(0,0,0,1) so q·ξ=0. Hard plus b_xx=1,b_zz=-1: matter terms -28/27,+64/27,-89/18; matter sum -65/18; cubic response +65/18. Cross b_xz=b_zx=1: matter sum +25/24; cubic response -25/24. For 96 independent parameter/polarization/gauge tuples, shell errors <=3.56e-15, full Ward <=3.91e-14, frozen metric response defects .03330 to 47.6561, all nonzero. This is not a proof of gravity emergence on any lattice.

Why a local fitted h²φ² contact cannot replace exchange at fixed three-point and kinetic vertices: complex analytic kinematics k=(1,0,0,1), q=εn with n=(1,1,0,0), l=(1,0,0,-1), p=(0,i,0,0)+[ε(i−1)/(2+ε)]l, r=−p−k−q; all exactly on shell. Hard TT b_xx=1,b_yy=-1; ξ=(0,0,0,1), k·ξ=1, q·ξ=0, b·ξ=0, so ℒξ b=b and contracted t channel V1[b]=−1+iε. Contracting an extra local analytic four-point contact with a=ℒξ eta gives O(ε) and cannot supply the missing constant. This proves the scoped no-contact statement; does not rule out other soft channels or nonanalytic terms. Complex kinematics are used to test an analytically continued Ward identity, not proposed as physical lab kinematics.

```js
const eta=[-1,1,1,1], N=4;
const A=(x,y)=>x.map((v,i)=>v+y[i]), sc=(x,s)=>x.map(v=>v*s), lower=x=>x.map((v,i)=>v*eta[i]), dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0), ip=(x,y)=>dot(x,lower(y));
const M=f=>eta.map((_,i)=>eta.map((_,j)=>f(i,j)));
const sum=(...z)=>M((i,j)=>z.reduce((s,a)=>s+a[i][j],0));
const scale=(a,x)=>M((i,j)=>a[i][j]*x), tr=a=>a.reduce((s,row,i)=>s+eta[i]*row[i],0);
const prod=(a,b)=>M((i,j)=>eta.reduce((s,v,k)=>s+a[i][k]*v*b[k][j],0));
const mix=(p,r,a)=>dot(p,a.map(row=>dot(row,r)));
const met=M((i,j)=>i===j?eta[i]:0);
const pg=(q,xi)=>M((i,j)=>lower(q)[i]*lower(xi)[j]+lower(q)[j]*lower(xi)[i]);
const lie=(q,k,xi,b)=>M((i,j)=>dot(xi,lower(k))*b[i][j]+lower(q)[i]*dot(xi,b[j])+lower(q)[j]*dot(xi,b[i]));
const V=(p,r,a)=>tr(a)/2*(ip(p,r)-1)-mix(p,r,a);
const S=(p,r,a,b)=>{const ab=prod(a,b),ba=prod(b,a),J=tr(a)*tr(b)/4-tr(ab)/2;return J*(ip(p,r)-1)-tr(a)/2*mix(p,r,b)-tr(b)/2*mix(p,r,a)+mix(p,r,sum(ab,ba));};
function run(p,q,k,xi,b){let r=sc(A(A(p,q),k),-1);const a=pg(q,xi);let s=A(p,q),t=A(p,k);
const exch1=-V(p,sc(s,-1),a)*V(r,s,b)/(-ip(s,s)-1),exch2=-V(p,sc(t,-1),b)*V(r,t,a)/(-ip(t,t)-1),seagull=S(p,r,a,b),nonlinear=V(p,r,lie(q,k,xi,b));
return {p,q,k,r,xi,massCheck:[ip(p,p),ip(q,q),ip(k,k),ip(r,r)],exch1,exch2,seagull,linearOnly:exch1+exch2+seagull,nonlinear,total:exch1+exch2+seagull+nonlinear}}
const p=[1,0,0,0], q=[1,1,0,0], k=[-.5,0,-.5,0], xi=[0,1,0,0], b=M((i,j)=>i===1&&j===1?1:i===3&&j===3?-1:0);
console.log(run(p,q,k,xi,b));
console.log(run(p,q,k,[0,0,1,0],b));
console.log(run(p,[2,2,0,0],[-2/3,0,-2/3,0],[0,0,1,1],b));
const pp=[5/3,0,0,4/3], kk=[-5/8,0,-5/8,0], cross=M((i,j)=>(i===1&&j===3)||(i===3&&j===1)?1:0);
for(const pol of [b,cross])for(const x of [[0,0,0,1],[1,1,2,3],[0,1,0,0]])console.log(run(pp,q,kk,x,pol));
const outcomes=[];
for(const s of [0,1/4,2/3,-2/5])for(const sP of [1/4,1/2,2/3])for(const w of [1/2,3/2]){
const ny=(1-s*s)/(1+s*s), nz=2*s/(1+s*s), p=[(1+sP*sP)/(1-sP*sP),0,0,2*sP/(1-sP*sP)], q=[w,w,0,0];
const en=w*p[0]/(p[0]-p[3]*nz+w), k=[-en,0,-en*ny,-en*nz], U=[0,1,0,0], T=[0,0,-nz,ny];
const plus=M((i,j)=>U[i]*U[j]-T[i]*T[j]), cross=M((i,j)=>U[i]*T[j]+T[i]*U[j]);
for(const h of [plus,cross])for(const xi of [[0,0,0,1],[1,1,2,3]])outcomes.push(run(p,q,k,xi,h));}
console.log({count:outcomes.length,maxNonlinearWard:Math.max(...outcomes.map(x=>Math.abs(x.total))), maxFrozenDefect:Math.max(...outcomes.map(x=>Math.abs(x.linearOnly))), minFrozenDefect:Math.min(...outcomes.map(x=>Math.abs(x.linearOnly))), maxExternalShellDefect:Math.max(...outcomes.map(x=>Math.max(...x.massCheck.map((m,i)=>Math.abs(m+[1,0,0,1][i])))))})
```

