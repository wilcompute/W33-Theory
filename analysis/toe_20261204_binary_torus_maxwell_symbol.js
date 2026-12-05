// Node standalone
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),V=R(7).map(i=>R(3).map(j=>((i+1)>>j)&1)),pairs=R(7).flatMap(a=>R(7).filter(b=>!((a+1)&(b+1))).map(b=>[a,b,((a+1)|(b+1))-1])),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],I=n=>R(n).map(i=>R(n).map(j=>+(i===j))),gram=A=>A[0].map((_,i)=>A[0].map((_,j)=>A.reduce((s,a)=>s+a[i]*a[j],0))),assert=(x,s)=>{if(!x)throw Error(s)},scale=(A,k)=>A.map(a=>a.map(x=>x*k));
 const S=gram(V),M=scale(gram(pairs.map(([a,b])=>cross(V[a],V[b]))),.25);
 function eig(A){A=A.map(x=>x.slice());let n=A.length;for(let it=0;it<100*n*n;it++){let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>m){p=i;q=j;m=Math.abs(A[i][j])}if(m<1e-13)break;
  let theta=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(theta),s=Math.sin(theta),aa=A[p][p],bb=A[q][q],ab=A[p][q];for(let k=0;k<n;k++)if(k!==p&&k!==q){let a=A[k][p],b=A[k][q];A[k][p]=A[p][k]=c*a-s*b;A[k][q]=A[q][k]=s*a+c*b}A[p][p]=c*c*aa+s*s*bb-2*s*c*ab;A[q][q]=s*s*aa+c*c*bb+2*s*c*ab;A[p][q]=A[q][p]=0;
 }return A.map((a,i)=>a[i]).sort((a,b)=>a-b)}
 function symbol(k){
  const Cr=[],Ci=[];
  for(let [a,b,c] of pairs){let re=R(7).map(()=>0),im=re.slice();re[a]=1;re[b]=Math.cos(dot(k,V[a]));im[b]=Math.sin(dot(k,V[a]));re[c]=-1;Cr.push(re);Ci.push(im)}
  let Ar=R(7).map(i=>R(7).map(j=>Cr.reduce((s,a,t)=>s+a[i]*a[j]+Ci[t][i]*Ci[t][j],0))),Ai=R(7).map(i=>R(7).map(j=>Cr.reduce((s,a,t)=>s+a[i]*Ci[t][j]-Ci[t][i]*a[j],0)));
  let ev=eig(R(14).map(i=>R(14).map(j=>i<7?(j<7?Ar[i][j]:-Ai[i][j-7]):(j<7?Ai[i-7][j]:Ar[i-7][j-7])))).filter((_,i)=>i%2===0);
  let gr=V.map(v=>Math.cos(dot(k,v))-1),gi=V.map(v=>Math.sin(dot(k,v)));
  assert(Cr.every((a,i)=>Math.abs(dot(a,gr)-dot(Ci[i],gi))<1e-10&&Math.abs(dot(a,gi)+dot(Ci[i],gr))<1e-10),"gauge");return ev.map(x=>Math.abs(x)<1e-12?0:x);
 }
 const zero=symbol([0,0,0]);let rows=[];
 // generalized Maxwell q acoustic matrix using S metric. S=2I+2J, M=(?) verify.
 for(let u of [[1,0,0],[1,1,0],[1,1,1],[1,-2,0]]){
  for(let eps of [.1,.03,.01,.003]){let k=u.map(x=>x*eps),ev=symbol(k);rows.push({direction:u,eps,eigen:ev,acoustic_scaled:ev.slice(1,3).map(x=>x/eps**2),optical:ev.slice(3)})}
 }
 // actual reciprocal vectors for mLambda. Lambda columns [-2,1,0],[-4,0,1],[15,0,0].
 const U=1.3,K=.7;let refinement=[];
 for(let m of [1,2,4,8,16,32]){
  let k=[2*Math.PI/(15*m),2*2*Math.PI/(15*m),4*2*Math.PI/(15*m)],ev=symbol(k),omega=ev.slice(1,3).map(x=>Math.sqrt(U*K*x));
  refinement.push({m,q:k,acoustic:omega,scaled:omega.map(x=>m*x),electric_residue:omega.map(x=>x/(2*U)),magnetic_residue:omega.map(x=>x/(2*K)),electric_inferred_U:omega.map(x=>x/(2*(x/(2*U)))),magnetic_inferred_K:omega.map(x=>x/(2*(x/(2*K))))})
 }
 return {directions:V,triangles:pairs,edge_metric:S,magnetic_metric:M,zero_momentum_spectrum:zero,small_momentum:rows,refinement,U,K,scope:"Noncompact quadratic gauge Hamiltonian on actual Freudenthal 3-torus incidence. Exact symbols, floating eigensolves; harmonic flux quantization added separately, not compact interacting photon."}
}
console.log(JSON.stringify(run(),null,2));
