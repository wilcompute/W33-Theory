// Exact SU(N)-invariant prefix pair creator, no external schedule.
const assert=(x,m)=>{if(!x)throw Error(m)};
const mat=n=>Array.from({length:n},()=>new Float64Array(n));
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const fact=n=>{let r=1;for(let k=1;k<=n;k++)r*=k;return r};
const binom=(n,m)=>fact(n)/(fact(m)*fact(n-m));
function perms(n){if(!n)return [[]];let a=[];for(const q of perms(n-1))for(let i=0;i<n;i++){let p=q.slice();p.splice(i,0,n-1);a.push(p)}return a}
const key=p=>p.join(',');
function sign(p){let n=0;for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++)n+=+(p[i]>p[j]);return n%2?-1:1}
function cycles(p,q){let seen=Array(p.length).fill(false),inv=[];for(let i=0;i<p.length;i++)inv[p[i]]=i;let c=0;for(let i=0;i<p.length;i++)if(!seen[i]){c++;let j=i;do{seen[j]=true;j=inv[q[j]]}while(!seen[j])}return c}
function deleteLast(p){let n=p.length-1,q=p.slice(0,n);if(p[n]!==n)q[p.indexOf(n)]=p[n];return q}
function mul(A,B){let n=A.length,C=mat(n);for(let i=0;i<n;i++)for(let k=0;k<n;k++)if(A[i][k])for(let j=0;j<n;j++)C[i][j]+=A[i][k]*B[k][j];return C}
function cholesky(A){let n=A.length,L=mat(n);for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let a=A[i][j];for(let k=0;k<j;k++)a-=L[i][k]*L[j][k];L[i][j]=i===j?Math.sqrt(a):a/L[j][j];assert(Number.isFinite(L[i][j]),'Gram positive')}return L}
const mv=(A,v)=>A.map(r=>r.reduce((s,x,j)=>s+x*v[j],0));
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function model(N){
 let ps=[],idx=[],off=[0];for(let m=0;m<=N;m++){ps.push(perms(m));idx.push(new Map(ps[m].map((p,i)=>[key(p),i+off[m]])));off.push(off[m]+ps[m].length)}
 let d=off[N+1],G=mat(d),C=mat(d),V=mat(d),cols=[];
 for(let m=0;m<=N;m++){
  let c=new Float64Array(d),scale=N**(m/2)/(fact(m)*Math.sqrt(binom(N,m)));
  for(let i=0;i<ps[m].length;i++){
   let p=ps[m][i],j=off[m]+i;
   c[j]=scale*sign(p);
   for(let k=0;k<ps[m].length;k++)G[j][off[m]+k]=N**(cycles(p,ps[m][k])-m);
   C[j][j]+=2*Math.max(0,m-1);
   for(let a=0;a<m-1;a++){
    let l=p.map(x=>x===a?a+1:x===a+1?a:x);
    let r=p.slice();[r[a],r[a+1]]=[r[a+1],r[a]];
    C[idx[m].get(key(l))][j]++;C[idx[m].get(key(r))][j]++;
   }
   if(m<N)V[idx[m+1].get(key([...p,m]))][j]-=(m+1)/N;
   if(m>0)V[idx[m-1].get(key(deleteLast(p)))][j]-=m/N*(p[m-1]===m-1?1:1/N);
  }
  cols.push(c)
 }
 let L=cholesky(G),R=mat(d);for(let i=0;i<d;i++)for(let j=i;j<d;j++)R[i][j]=L[j][i];
 function orth(A){let Y=mul(R,A),B=mat(d);for(let i=0;i<d;i++)for(let k=0;k<d;k++){let x=Y[i][k];for(let j=0;j<k;j++)x-=B[i][j]*R[j][k];B[i][k]=x/R[k][k]}
  let defect=0;for(let i=0;i<d;i++)for(let j=0;j<i;j++){defect=Math.max(defect,Math.abs(B[i][j]-B[j][i]));B[i][j]=B[j][i]=(B[i][j]+B[j][i])/2}assert(defect<1e-9,'physical Hermiticity '+defect);return {B,defect}}
 let A=orth(C),B=orth(V),u=cols.map(c=>mv(R,c));
 let e=0;for(let m=0;m<=N;m++){
  e=Math.max(e,Math.abs(dot(u[m],u[m])-1),Math.hypot(...mv(A.B,u[m])));
  for(let j=0;j<=N;j++){let expected=Math.abs(j-m)===1?-Math.sqrt((Math.min(j,m)+1)*(N-Math.min(j,m)))/N**1.5:0;e=Math.max(e,Math.abs(dot(u[j],mv(B.B,u[m]))-expected))}
 }
 assert(e<1e-9,'column spectrum '+e);return {N,d,A:A.B,B:B.B,u,e,defect:Math.max(A.defect,B.defect)}
}
function eig(A){
 let n=A.length,X=A.map(r=>Float64Array.from(r)),U=id(n),sweeps=0;
 for(;sweeps<80;sweeps++){
  let max=0;
  for(let p=0;p<n-1;p++)for(let q=p+1;q<n;q++){
   let a=X[p][q];max=Math.max(max,Math.abs(a));if(Math.abs(a)<1e-12)continue;
   let tau=(X[q][q]-X[p][p])/(2*a),t=(tau>=0?1:-1)/(Math.abs(tau)+Math.hypot(1,tau)),c=1/Math.hypot(1,t),s=t*c;
   let x=X[p][p],y=X[q][q];X[p][p]=x-t*a;X[q][q]=y+t*a;X[p][q]=X[q][p]=0;
   for(let k=0;k<n;k++)if(k!==p&&k!==q){let xp=X[k][p],xq=X[k][q];X[k][p]=X[p][k]=c*xp-s*xq;X[k][q]=X[q][k]=s*xp+c*xq}
   for(let k=0;k<n;k++){let up=U[k][p],uq=U[k][q];U[k][p]=c*up-s*uq;U[k][q]=s*up+c*uq}
  }
  if(max<1e-11)break;
 }
 assert(sweeps<80,'Jacobi convergence');
 let E=Array.from({length:n},(_,i)=>X[i][i]),err=0;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){let x=0;for(let k=0;k<n;k++)x+=A[i][k]*U[k][j];err=Math.max(err,Math.abs(x-E[j]*U[i][j]))}
 assert(err<2e-8,'eigen residual '+err);return {E,U,err,sweeps}
}
function dynamics(M,J){
 let {N,d,A,B,u}=M,H=mat(d);for(let i=0;i<d;i++)for(let j=0;j<d;j++)H[i][j]=J*A[i][j]+B[i][j];
 let {E,U,err,sweeps}=eig(H),T=Math.PI*N**1.5/2;
 const proj=E.map((e,j)=>dot(u[0],U.map(r=>r[j]))),target=E.map((e,j)=>dot(u[N],U.map(r=>r[j])));
 let re=0,im=0;for(let i=0;i<d;i++){re+=proj[i]*target[i]*Math.cos(E[i]*T);im-=proj[i]*target[i]*Math.sin(E[i]*T)}
 let F=re*re+im*im;
 let weights=[];for(let m=0;m<=N;m++){
  let r=0,i=0;for(let k=0;k<d;k++){let a=proj[k]*dot(u[m],U.map(r=>r[k]));r+=a*Math.cos(E[k]*T);i-=a*Math.sin(E[k]*T)}weights.push(r*r+i*i)
 }
 let q=1-weights.reduce((s,x)=>s+x,0);assert(F<=1+1e-8&&q>=-1e-8,'norm');
 let gap=J*(2-2*Math.cos(Math.PI/N)),bound=4/gap*(1+2*T);
 assert(q<= (4/gap)**2+1e-8,'leak norm bound');
 assert(1-F<=bound**2+1e-8,'transfer bound');
 return {J,T,F,leakage:q,eigenResidual:err,sweeps,rigorousInfidelityBound:Math.min(1,bound**2)}
}
let models=[];for(let N=2;N<=5;N++){
 let M=model(N),s=eig(M.A),zeros=s.E.filter(x=>Math.abs(x)<1e-8).length,pg=Math.min(...s.E.filter(x=>x>1e-8));assert(zeros===N+1,'kernel');assert(pg>=(2-2*Math.cos(Math.PI/N))-1e-8,'Aldous');
 let cases=[2,10,50,200,1000].map(J=>dynamics(M,J));
 models.push({N,dimension:M.d,columnProjectionResidual:M.e,hermiticityDefect:M.defect,penaltyGap:pg,lowerBound:2-2*Math.cos(Math.PI/N),cases})
}
let guardChecks=0;
for(let N=2;N<=20;N++)for(let a=0;a<=N;a++)for(let m=0;m<=N;m++){
 let n=N+1,head=(a+m)%n,occupied=new Set(Array.from({length:m},(_,j)=>(a+j)%n));
 assert(!occupied.has(head),'head hole');
 if(m<N){let h=(head+1)%n;assert(!occupied.has(h),'forward destination blank');let plus=new Set(occupied);plus.add(head);assert(plus.size===m+1&&((h-(m+1)+n)%n)===a,'preserved anchor')}
 if(m>0){let h=(head+n-1)%n;assert(occupied.has(h),'reverse predecessor');assert(((h-(m-1)+n)%n)===a,'reverse anchor')}
 assert(m+(N-m)===N,'work');guardChecks++
}

// Sparse Chebyshev propagation in the full invariant permutation-vector basis (actual N=6).
// Spectral enclosure H in [-2,4(N-1)J+2], scale to [-1,1].
function sparse(N,J){
 let ps=[],idx=[],off=[0];for(let m=0;m<=N;m++){ps.push(perms(m));idx.push(new Map(ps[m].map((p,i)=>[key(p),i+off[m]])));off.push(off[m]+ps[m].length)}
 const d=off[N+1],rows=Array.from({length:d},()=>new Map);
 const add=(r,c,x)=>rows[r].set(c,(rows[r].get(c)||0)+x);
 const center=2*(N-1)*J,R=center+2;
 for(let m=0;m<=N;m++)for(let i=0;i<ps[m].length;i++){
  const p=ps[m][i],j=off[m]+i;
  add(j,j,(2*Math.max(0,m-1)*J-center)/R);
  for(let a=0;a<m-1;a++){
    const l=p.map(x=>x===a?a+1:x===a+1?a:x),r=p.slice();[r[a],r[a+1]]=[r[a+1],r[a]];
    add(idx[m].get(key(l)),j,J/R);add(idx[m].get(key(r)),j,J/R);
  }
  if(m<N)add(idx[m+1].get(key([...p,m])),j,-(m+1)/(N*R));
  if(m>0)add(idx[m-1].get(key(deleteLast(p))),j,-m/N/R*(p[m-1]===m-1?1:1/N));
 }
 const ptr=[0],col=[],val=[];for(const row of rows){for(const [j,x] of row){col.push(j);val.push(x)}ptr.push(col.length)}const p=Int32Array.from(ptr),c=Int32Array.from(col),v=Float64Array.from(val);
 function apply(a,b){for(let i=0;i<d;i++){let s=0;for(let k=p[i];k<p[i+1];k++)s+=v[k]*a[c[k]];b[i]=s}}
 const T=Math.PI*N**1.5/2,x=R*T,K=Math.ceil(x+25*Math.cbrt(x)+100),a=Math.acosh(K/x),tail=2*Math.exp(x*Math.sinh(a)-(K+1)*a)/(1-Math.exp(-a));
 assert(tail<1e-13,'tail');
 let js=new Float64Array(K+2);js[K]=1;for(let k=K;k>=1;k--){js[k-1]=2*k/x*js[k]-js[k+1];if(Math.abs(js[k-1])>1e150){for(let i=k-1;i<=K+1;i++)js[i]*=1e-150}}
 let normal=js[0];for(let k=2;k<=K;k+=2)normal+=2*js[k];assert(Number.isFinite(normal)&&normal!==0,'Bessel normal');
 for(let k=0;k<=K;k++)js[k]/=normal;
 let prev=new Float64Array(d),cur=new Float64Array(d),next=new Float64Array(d),re=new Float64Array(d),im=new Float64Array(d);prev[0]=1;apply(prev,cur);re[0]=js[0];for(let i=0;i<d;i++)im[i]=-2*js[1]*cur[i];
 for(let k=2;k<=K;k++){
  apply(cur,next);for(let i=0;i<d;i++){next[i]=2*next[i]-prev[i];let z=2*js[k]*next[i];if(k%4===0)re[i]+=z;else if(k%4===1)im[i]-=z;else if(k%4===2)re[i]-=z;else im[i]+=z}
  let q=prev;prev=cur;cur=next;next=q
 }
 let norm=0,weights=[];
 for(let m=0;m<=N;m++){
  let a=0,b=0,fac=Math.sqrt(binom(N,m))/N**(m/2);
  for(let i=0;i<ps[m].length;i++){let j=off[m]+i;a+=fac*sign(ps[m][i])*re[j];b+=fac*sign(ps[m][i])*im[j];
   for(let k=0;k<ps[m].length;k++){let l=off[m]+k;norm+=N**(cycles(ps[m][i],ps[m][k])-m)*(re[j]*re[l]+im[j]*im[l])}
  }weights.push(a*a+b*b)
 }
 assert(Math.abs(norm-1)<1e-7,'Chebyshev norm '+norm);
 return {N,J,d,order:K,tailBound:tail,norm,F:weights[N],leakage:1-weights.reduce((s,x)=>s+x,0),T};
}
let sparseChecks=[];
for(let N of [3,4,5]){let z=sparse(N,50),expected=models[N-2].cases.find(c=>c.J===50).F;assert(Math.abs(z.F-expected)<1e-8,'sparse/dense mismatch');sparseChecks.push({...z,denseDifference:Math.abs(z.F-expected)})}
let actual6=[10,50,200].map(J=>sparse(6,J));
let rows=[];for(const N of [2,3,4,5,6,10,20,50,100,1000]){
 let avg=1;for(let k=1;k<=N;k++)avg*= (2*k-1)/(2*k);
 let halfWindow=2/Math.PI*Math.acos(Math.pow(.99,1/(2*N)));
 let sum=0;for(let j=0;j<8192;j++)sum+=Math.sin(Math.PI*j/8192)**(2*N)/8192;
 if(Math.abs(sum-avg)>1e-12)throw Error("Pascal average");
 rows.push({N,average:avg,scaledAverage:avg*Math.sqrt(Math.PI*N),fractionalWindowAt99Percent:halfWindow})
}console.log(JSON.stringify({guardChecks,models,sparseChecks,actual6,retention:rows},null,2));
