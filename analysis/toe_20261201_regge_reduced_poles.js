function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(v,m)=>{if(!v)throw Error(m)},bits=x=>I(4).map(i=>(x>>i)&1),comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y])),perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,j)=>j!==i)).map(y=>[x,...y])):[[]];
function inv(a){let n=a.length,b=a.map((r,i)=>[...r,...I(n).map(j=>+(i===j))]);for(let i=0;i<n;i++){let k=b.findIndex((r,j)=>j>=i&&Math.abs(r[i])>1e-12);ok(k>=0,"inverse");[b[i],b[k]]=[b[k],b[i]];let d=b[i][i];b[i]=b[i].map(x=>x/d);for(let j=0;j<n;j++)if(j!==i){let d=b[j][i];b[j]=b[j].map((x,k)=>x-d*b[i][k])}}return b.map(r=>r.slice(n))}
const mul=(a,b)=>a.map(r=>b[0].map((_,j)=>sum(r.map((x,i)=>x*b[i][j])))),bary=B=>[[sum(B.flat()),...B.map(r=>-sum(r))],...B.map(r=>[-sum(r),...r])];
function eig(a){a=a.map(r=>r.slice());let n=a.length;for(let k=0;k<80*n*n;k++){let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(a[i][j])>m){m=Math.abs(a[i][j]);p=i;q=j}if(m<1e-11)return a.map((r,i)=>r[i]).sort((a,b)=>a-b);let t=.5*Math.atan2(2*a[p][q],a[q][q]-a[p][p]),c=Math.cos(t),s=Math.sin(t),u=a[p][p],v=a[q][q],w=a[p][q];a[p][p]=c*c*u+s*s*v-2*c*s*w;a[q][q]=s*s*u+c*c*v+2*c*s*w;a[p][q]=a[q][p]=0;for(let j=0;j<n;j++)if(j!==p&&j!==q){u=a[j][p];v=a[j][q];a[j][p]=a[p][j]=c*u-s*v;a[j][q]=a[q][j]=s*u+c*v}}throw Error("eig")}
const E=comb(I(5),2),T=comb(I(5),3),local=[];
for(let p of perm(I(4))){let v=[0];for(let i of p)v.push(v.at(-1)|(1<<i));let len=(i,j)=>sum(bits(v[i]^v[j])),G=I(4).map(i=>I(4).map(j=>(len(0,i+1)+len(0,j+1)-len(i+1,j+1))/2)),B=inv(G),M=bary(B);
let dtheta=E.map(([u,w])=>{let de=(i,j)=>+(Math.min(i,j)===u&&Math.max(i,j)===w),dG=I(4).map(i=>I(4).map(j=>(de(0,i+1)+de(0,j+1)-de(i+1,j+1))/2)),dM=bary(mul(mul(B,dG),B).map(r=>r.map(x=>-x)));return T.map(t=>{let [i,j]=I(5).filter(i=>!t.includes(i)),D=Math.sqrt(M[i][i]*M[j][j]),cos=-M[i][j]/D,dc=-dM[i][j]/D-cos*.5*(dM[i][i]/M[i][i]+dM[j][j]/M[j][j]);return -dc/Math.sqrt(1-cos*cos)})});
let dA=E.map(([i,j])=>T.map(t=>{if(!t.includes(i)||!t.includes(j))return 0;let k=t.find(k=>k!==i&&k!==j),a=len(i,j),b=len(i,k),c=len(j,k),area=Math.sqrt(2*(a*b+a*c+b*c)-a*a-b*b-c*c)/4;return (b+c-a)/(16*area)}));let H=E.map((_,i)=>E.map((_,j)=>-dot(dA[i],dtheta[j])));local.push({H,edges:E.map(([i,j])=>({start:bits(v[i]),dir:(v[i]^v[j])-1}))})}

function reduced(p,w){
 let A=I(15).map(()=>I(15).map(()=>0)),D=I(15).map(()=>I(15).map(()=>0));
 for(let {H,edges} of local)for(let i=0;i<10;i++)for(let j=0;j<10;j++){let a=edges[i],b=edges[j],ea=bits(a.dir+1),eb=bits(b.dir+1),d=b.start.map((v,k)=>v-a.start[k]+(eb[k]-ea[k])/2),x=p*d[2],y=w*d[3];A[a.dir][b.dir]+=H[i][j]*Math.cos(x)*Math.cosh(y);D[a.dir][b.dir]-=H[i][j]*Math.sin(x)*Math.sinh(y)}
 let keep=I(15).filter(i=>![4,5,3,7,14].includes(i)),B=keep.map(i=>keep.map(j=>A[i][j])),C=keep.map(i=>keep.map(j=>D[i][j]));
 let n=keep.length,full=[...B.map((r,i)=>[...r,...C[i].map(x=>-x)]),...C.map((r,i)=>[...r,...B[i]])];
 let V=[keep.map(i=>i===0?1/Math.sqrt(2):i===1?-1/Math.sqrt(2):0),keep.map(i=>i===2?1/Math.sqrt(2):i===0||i===1?-1/Math.sqrt(2):0)];
 let F=inv(full),G=mul(mul(V,F.slice(0,n).map(r=>r.slice(0,n))),I(n).map(i=>V.map(v=>v[i]))),Gi=mul(mul(V,F.slice(n).map(r=>r.slice(0,n))),I(n).map(i=>V.map(v=>v[i])));
 return {G,Gi,K:inv(G),body:Math.max(...A[14].map(Math.abs),...D[14].map(Math.abs))}
}
let rows=[];for(let p of [.1,.25,.5,1,2]){let exact=2*Math.asinh(Math.sin(p/2)),probe=2*Math.acosh(2-Math.cos(p/2));let samples=[.7,.9,.99,1.01,1.1,1.3].map(t=>({omega:exact*t,...reduced(p,exact*t)}));let near=[-1e-4,1e-4].map(d=>({omega:exact+d,...reduced(p,exact+d)}));rows.push({p,exact_candidate:exact,previous_probe:probe,samples,near})}
let checks=[];for(let p of [.12,.37,.83,1.37,2.45])for(let w of [.07,.21,.59,1.12,1.73]){let a=reduced(p,w),v=(Math.cos(p)+Math.cosh(w)-2)/2,err=Math.max(...a.K.flatMap((r,i)=>r.map((x,j)=>Math.abs(x-(i===j?v:0)))));ok(err<1e-8,"inverse response identity "+err);checks.push({p,w,analytic:v,error:err})}return {rows,checks,max_identity_error:Math.max(...checks.map(x=>x.error)),identity:"K_TT=(cos(p)+cosh(omega)-2)/2 I2" }}
console.log(JSON.stringify(run(),null,2));