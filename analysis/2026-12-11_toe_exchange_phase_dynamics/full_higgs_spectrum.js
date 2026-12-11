const fs=require('fs'),path=require('path');
const source="analysis/2026-12-10_toe_hidden_graph_recoupling/mass_dimension_results.json";
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},terms=JSON.parse(d).massMatch.cubicTerms,w=[[1,0],[0,1],[-1,-1]],weights=R(27).map(x=>{let a=Math.floor(x/9),i=Math.floor(x%9/3),j=x%3,v=Array(6).fill(0);for(let k of R(2)){v[2*a+k]+=w[i][k];v[2*((a+1)%3)+k]-=w[j][k]}return v}),groups=new Map();
for(let i of R(27))for(let j of R(27)){let key=weights[i].map((x,k)=>x-weights[j][k]).join();if(!groups.has(key))groups.set(key,[]);groups.get(key).push([i,j])}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
function eliminate(A,n){let P=new Map();for(let row of A){let v=row.map(BigInt);for(let k of R(n))if(v[k]){if(P.has(k)){let p=P.get(k),a=v[k],b=p[k];v=v.map((x,i)=>b*x-a*p[i]);let g=v.reduce(gcd,0n);if(g)v=v.map(x=>x/g)}else{P.set(k,v);break}}}return P}
function kernel1(P,n){let free=R(n).filter(i=>!P.has(i));ck(free.length===1,"kernel1");let x=Array(n).fill(0n);x[free[0]]=1n;for(let k of R(n).reverse())if(P.has(k)){let v=P.get(k),s=v.reduce((s,y,i)=>s+(i>k?y*x[i]:0n),0n);let a=v[k];x=x.map(z=>z*a);x[k]=-s;let g=x.reduce(gcd,0n);if(g)x=x.map(z=>z/g)}return x.map(Number)}
let roots=[],cartan=R(6).map(k=>R(27).map(i=>weights[i][k])),zeroKey="0,0,0,0,0,0",rankChecks=0;
for(let [key,pairs] of groups){let eq=new Map();for(let [l,[i,j]] of pairs.entries())for(let t of terms)if(t.idx.includes(i)){let a=t.idx.map(x=>x===i?j:x).sort((a,b)=>a-b).join();if(!eq.has(a))eq.set(a,Array(pairs.length).fill(0));eq.get(a)[l]+=t.s}let A=[...eq.values()],P=eliminate(A,pairs.length),nullity=pairs.length-P.size;rankChecks++;
if(key===zeroKey){ck(nullity===6&&eliminate(cartan,27).size===6&&cartan.every(x=>A.every(r=>r.reduce((s,v,i)=>s+v*x[i],0)===0)),"Cartan");continue}
if(!nullity)continue;ck(nullity===1,"root");let x=kernel1(P,pairs.length);ck(A.every(r=>r.reduce((s,v,i)=>s+v*x[i],0)===0),"exact root");roots.push({key,entries:pairs.map(([i,j],k)=>[i*27+j,x[k]]).filter(x=>x[1])})}
ck(roots.length===72,"roots");let normHist={};for(let r of roots){let n=r.entries.reduce((s,x)=>s+x[1]**2,0);normHist[n]=(normHist[n]||0)+1;ck(36%n===0,"scale")}
const P=R(729).map(()=>new Int32Array(729));for(let r of roots){let norm=r.entries.reduce((s,x)=>s+x[1]**2,0);for(let [i,a] of r.entries)for(let [j,b] of r.entries)P[i][j]+=36/norm*a*b}
// Cartan Gram = 6 copies of? solve integer inverse via rational fraction, reconstruct exact.
let G=cartan.map(x=>cartan.map(y=>x.reduce((s,v,i)=>s+v*y[i],0))),A=G.map((r,i)=>r.concat(R(6).map(j=>i===j?36:0)).map(BigInt));
for(let i of R(6)){let j=A.findIndex((r,j)=>j>=i&&r[i]);ck(j>=0,"inverse");[A[i],A[j]]=[A[j],A[i]];for(let k of R(6))if(k!==i&&A[k][i]){let a=A[k][i],b=A[i][i];A[k]=A[k].map((x,l)=>b*x-a*A[i][l]);let g=A[k].reduce(gcd,0n);A[k]=A[k].map(x=>x/g)}}
let inv=A.map((r,i)=>r.slice(6).map(x=>{ck(x%r[i]===0n,"integer inverse");return Number(x/r[i])}));ck(G.every((r,i)=>R(6).every(j=>r.reduce((s,x,k)=>s+x*inv[k][j],0)===(i===j?36:0))),"inverse check");
for(let i of R(27))for(let j of R(27))P[28*i][28*j]=R(6).reduce((s,k)=>s+R(6).reduce((t,l)=>t+cartan[k][i]*inv[k][l]*cartan[l][j],0),0);
let sparse=P.map(r=>Array.from(r.entries()).filter(x=>x[1])),basis=roots.map(r=>{let a=Array(729).fill(0);for(let [i,x] of r.entries)a[i]=x;return a}).concat(cartan.map(r=>R(729).map(i=>i%28===0?r[i/28]:0))),project=x=>sparse.map(r=>r.reduce((s,[i,v])=>s+v*x[i],0));
ck(basis.every(v=>project(v).every((x,i)=>x===36*v[i])),"projection on basis");ck(P.every((r,i)=>r[i]>=0)&&P.reduce((s,r,i)=>s+r[i],0)===36*78,"trace");
let vac=[];for(let k of [1,2,3]){let v=R(27).map(i=>i%4===0&&i/4<k?1:0),outer=v.flatMap(a=>v.map(b=>a*b)),mu=project(outer),s=R(27).reduce((z,i)=>z+R(27).reduce((t,j)=>t+v[i]*mu[i*27+j]*v[j],0),0)/k;ck(Number.isInteger(s)&&R(27).every(i=>R(27).reduce((z,j)=>z+mu[i*27+j]*v[j],0)===s*v[i]),"F flat");
let E=R(55).map(()=>Array(55).fill(0)),a=R(27).map(i=>R(729).map(j=>Math.floor(j/27)===i?v[j%27]:0)),b=R(27).map(i=>R(729).map(j=>j%27===i?v[Math.floor(j/27)]:0)),tr=(x,y)=>x.reduce((z,t,i)=>z+t*y[(i%27)*27+Math.floor(i/27)],0),pa=a.map(project),pb=b.map(project);
for(let i of R(27))for(let j of R(27)){E[i][j]=-tr(a[i],pa[j]);E[i+27][j+27]=-tr(b[i],pb[j]);E[i][j+27]=E[j+27][i]=(i===j?s:0)-mu[j*27+i]-tr(a[i],pb[j])}for(let i of R(27))E[i][54]=E[54][i]=E[i+27][54]=E[54][i+27]=36*v[i];
let rank=eliminate(E,55).size,action=basis.map(t=>R(27).map(i=>R(27).reduce((z,j)=>z+t[i*27+j]*v[j],0)).concat(R(27).map(i=>-R(27).reduce((z,j)=>z+t[j*27+i]*v[j],0)))),broken=eliminate(action,54).size;
// exact vector mass operator scaled 1296, including adjoint mu. P normalized, mu scaled36.
const mm=(x,y)=>R(729).map(i=>R(27).reduce((s,j)=>s+x[Math.floor(i/27)*27+j]*y[j*27+i%27],0)),add=(x,y,c=1)=>x.map((z,i)=>z+c*y[i]),comm=(x,y)=>add(mm(x,y),mm(y,x),-1);
function K(x){return add(project(add(mm(outer,x),mm(x,outer))).map(t=>36*t),comm(mu,comm(mu,x)))}
let kb=basis.map(K),hist={};for(let i of R(basis.length)){let z=basis[i],j=z.findIndex(Boolean),ev=kb[i][j]/z[j];if(kb[i].every((x,l)=>x===ev*z[l]))hist[ev]=(hist[ev]||0)+1}
let massless=eliminate(kb,729).size;ck(massless===broken,"gauge rank");let scaleFlat=null;if(k===3){ck(mu.every(x=>x===0),"mu zero");let t=v.concat(v.map(x=>-x),[0]);ck(E.every(r=>r.reduce((s,x,i)=>s+x*t[i],0)===0),"scaling tangent");scaleFlat="H->tH,Hbar->t^-1 Hbar, S=Phi=0; each moment map zero, D-flat for any nonzero complex t";}
// Convert ambient Lie-algebra vector back to the exact root+Cartan coordinate basis.
function coords(x){let a=roots.map(r=>{let z=r.entries.reduce((s,[i,y])=>s+x[i]*y,0);ck(z%6===0,"root coord");return z/6});let h=cartan.map(r=>r.reduce((s,v,i)=>s+v*x[28*i],0));let b=inv.map(r=>r.reduce((s,v,i)=>s+v*h[i],0));ck(b.every(x=>x%36===0),"cartan coord");let c=a.concat(b.map(x=>x/36));ck(x.every((z,i)=>z===c.reduce((s,t,j)=>s+t*basis[j][i],0)),"coord reconstruction");return c}
let gu=kb.map(coords);
// Full canonical holomorphic mass Hessian (36 times), real ambient Frobenius metric on adjoint complexification.
// In orthonormal real ambient basis the matrix is real symmetric, so physical singular values are abs eigenvalues.
let V=R(55).map(i=>R(55).map(j=>i===j?1:0).concat(Array(729).fill(0))).concat(basis.map(x=>Array(55).fill(0).concat(x)));
function full(v0){let x=v0.slice(0,27),y=v0.slice(27,54),z=v0[54],X=v0.slice(55),T=R(729).map(i=>i%28===0?s-mu[i]:-mu[i]),aa=R(27).map(i=>R(27).reduce((a,j)=>a+T[j*27+i]*y[j]+36*X[j*27+i]*v[j],0)+36*z*v[i]),bb=R(27).map(i=>R(27).reduce((a,j)=>a+T[i*27+j]*x[j]+36*X[i*27+j]*v[j],0)+36*z*v[i]),ss=36*v.reduce((a,t,i)=>a+t*(x[i]+y[i]),0),adj=project(R(729).map(i=>X[(i%27)*27+Math.floor(i/27)]+y[Math.floor(i/27)]*v[i%27]+v[Math.floor(i/27)]*x[i%27]));return aa.concat(bb,[ss],coords(adj))}
let M=V.map(full);
function blockPolys(A){let n=A.length,seen=new Set(),out={};for(let i of R(n))if(!seen.has(i)){let Q=[i];seen.add(i);for(let j of Q)for(let k of R(n))if(!seen.has(k)&&(A[j][k]||A[k][j])){seen.add(k);Q.push(k)}let m=Q.length,B=Q.map(i=>Q.map(j=>BigInt(A[i][j]))),sparse=B.map(r=>r.flatMap((v,i)=>v?[[i,v]]:[])),P=R(m).map(i=>R(m).map(j=>i===j?1n:0n)),tr=[],c=[1n];for(let k=1;k<=m;k++){P=sparse.map(r=>R(m).map(j=>r.reduce((s,[i,v])=>s+v*P[i][j],0n)));tr.push(P.reduce((s,r,i)=>s+r[i],0n));let t=c.reduce((s,v,i)=>s+v*tr[k-1-i],0n);ck(t%BigInt(k)===0n,"Newton");c.push(-t/BigInt(k))}let key=c.join();out[key]=(out[key]||0)+1}return out}
let W=blockPolys(M),Gm=blockPolys(gu);vac.push({k,superpotentialHessianScaled36:W,gaugeMassSquaredScaled1296:Gm,physicalChiralNullity:55-rank-broken})}
return {vacua:vac};}

console.log(JSON.stringify(verify(fs.readFileSync(path.join(__dirname,'../..',source),'utf8')),null,2));
