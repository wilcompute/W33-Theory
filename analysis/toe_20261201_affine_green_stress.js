function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=x=>x.reduce((a,b)=>a+b,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(x,m)=>{if(!x)throw Error(m)},key=a=>a.join(","),add=(a,b)=>a.map((x,i)=>x+b[i]),f=[1];for(let i=1;i<40;i++)f.push(i*f[i-1]);
const T=[[1,.2,.1,0],[.2,-.5,.3,.1],[.1,.3,.8,-.2],[0,.1,-.2,-1.3]],g=[.4,-.7,.9,1.3],zero=[0,0,0,0],unit=I(4).map(i=>I(4).map(j=>+(i===j)));
function polyadd(M,a,v){let k=key(a);M.set(k,(M.get(k)||0)+v)}
function mult(A,B){let M=new Map;for(let [a,x] of A)for(let [b,y] of B)polyadd(M,add(a.split(",").map(Number),b.split(",").map(Number)),x*y);return M}
let P=new Map;polyadd(P,zero,.2);for(let i=0;i<4;i++){polyadd(P,unit[i],g[i]);for(let j=0;j<4;j++)polyadd(P,add(unit[i],unit[j]),T[i][j]/2)}
let source=mult(mult(P,P),P),terms=[...source].map(([k,v])=>[k.split(",").map(Number),v]);
function moment(a,k=0){return 16*a.reduce((s,x)=>s*f[x],1)*f[k]/f[4+sum(a)+k]}
function integ(a){return a.some(x=>x%2)?0:moment(a)}
function chol(A,b){let n=b.length,L=I(n).map(()=>I(n).map(()=>0));for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let x=A[i][j];for(let k=0;k<j;k++)x-=L[i][k]*L[j][k];if(i===j){ok(x>0,"SPD "+i+" "+x);L[i][j]=Math.sqrt(x)}else L[i][j]=x/L[j][j]}let y=b.slice();for(let i=0;i<n;i++){for(let j=0;j<i;j++)y[i]-=L[i][j]*y[j];y[i]/=L[i][i]}let x=y.slice();for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)x[i]-=L[j][i]*x[j];x[i]/=L[i][i]}return x}
function monoms(p,n=4){if(n===1)return I(p+1).map(x=>[x]);return I(p+1).flatMap(x=>monoms(p-x,n-1).map(a=>[x,...a]))}
function solveM(A){let n=A.length,B=A.map((r,i)=>[...r,...I(n).map(j=>+(i===j))]),det=1;for(let i=0;i<n;i++){let d=B[i][i];det*=d;B[i]=B[i].map(x=>x/d);for(let j=0;j<n;j++)if(j!==i){let d=B[j][i];B[j]=B[j].map((x,k)=>x-d*B[i][k])}}return {det,inv:B.map(r=>r.slice(n))}}
let results=[];for(let p of [2,3,4]){
let A=I(16).flatMap(e=>monoms(p).filter(a=>a.every((x,j)=>x>=((e>>j)&1))).map(a=>({a,e}))),N=A.length;
let F=A.map(({a,e})=>sum(terms.filter(([b])=>b.every((x,j)=>x%2===((e>>j)&1))).map(([b,v])=>v*moment(add(a,b),1))));
let K=I(4).map(j=>I(4).map(k=>A.map(({a,e})=>A.map(({a:b,e:f})=>{if((e^f^(1<<j)^(1<<k))!==0)return 0;let c=add(a,b),v=moment(c);if(a[j]){let d=c.slice();d[j]--;v-=a[j]*moment(d,1)}if(b[k]){let d=c.slice();d[k]--;v-=b[k]*moment(d,1)}if(a[j]&&b[k]){let d=c.slice();d[j]--;d[k]--;v+=a[j]*b[k]*moment(d,2)}return v}))));
function E(M){let {det,inv}=solveM(M),G=inv.map(a=>inv.map(b=>dot(a,b))),H=I(N).map(i=>I(N).map(j=>sum(I(4).flatMap(k=>I(4).map(l=>G[k][l]*K[k][l][i][j]))))),d=H.map((r,i)=>Math.sqrt(r[i])),u=chol(H.map((r,i)=>r.map((v,j)=>v/(d[i]*d[j]))),F.map((v,i)=>v/d[i])).map((v,i)=>v/d[i]);return {E:-det*dot(F,u)/2,u}}
let Id=I(4).map(i=>I(4).map(j=>+(i===j))),base=E(Id),grad=I(4).map(j=>I(4).map(k=>base.E*+(j===k)-dot(base.u,K[j][k].map(r=>dot(r,base.u))))),checks=[];
for(let S of [Id,[[1,0,0,0],[0,-1,0,0],[0,0,0,0],[0,0,0,0]],[[0,1,0,0],[1,0,0,0],[0,0,0,0],[0,0,0,0]],[[0,0,0,.5],[0,.3,0,0],[0,0,-.2,0],[.5,0,0,.1]]]){let pred=sum(S.flat().map((v,i)=>v*grad.flat()[i])),hs=[.01,.001,.0001].map(h=>({h,fd:(E(Id.map((r,i)=>r.map((v,j)=>v+h*S[i][j]))).E-E(Id.map((r,i)=>r.map((v,j)=>v-h*S[i][j]))).E)/(2*h)}));ok(Math.abs(hs.at(-1).fd-pred)<1e-9,"stress");checks.push({S,pred,hs})}
ok(Math.abs(sum(grad.map((r,i)=>r[i]))-6*base.E)<1e-12,"dilation");results.push({p,N,E:base.E,grad,checks})}
return {results,scope:"Affine metric response of mesh-independent continuum Ritz Green correction on 4D cross-polytope with material source f=phi0^3 fixed in pullback coordinates. Analytic stress derivative verified by finite differences, exact dilation identity. Not dynamical gravity or arbitrary metric Ward."}}
console.log(JSON.stringify(run(),null,2));