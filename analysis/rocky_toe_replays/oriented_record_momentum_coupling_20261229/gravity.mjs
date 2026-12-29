// Fourier Hessian of the actual Euclidean 4D Freudenthal Regge curvature action.
// Edges are squared lengths, action is -sum_tri A*(2*pi-sum dihedral angles).
const assert=(x,m)=>{if(!x)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i), sm=(n,m)=>range(n).map(()=>range(m).map(()=>0));
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),sub=(a,b)=>a.map((v,i)=>v-b[i]);
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0)));
function inv(A){let n=A.length,M=A.map((r,i)=>[...r,...range(n).map(j=>+(i===j))]);for(let j=0;j<n;j++){let k=j;for(let i=j+1;i<n;i++)if(Math.abs(M[i][j])>Math.abs(M[k][j]))k=i;[M[j],M[k]]=[M[k],M[j]];let d=M[j][j];assert(Math.abs(d)>1e-14,'inverse');M[j]=M[j].map(v=>v/d);for(let i=0;i<n;i++)if(i!==j){let c=M[i][j];M[i]=M[i].map((v,l)=>v-c*M[j][l])}}return M.map(r=>r.slice(n))}
const perms=a=>a.length===0?[[]]:a.flatMap((v,i)=>perms(a.filter((_,j)=>i!==j)).map(r=>[v,...r]));
const pairs=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)pairs.push([i,j]);
const eId=(i,j)=>pairs.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j));
const tetra=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)tetra.push(range(5).filter(k=>k!==i&&k!==j));
function cov(D){let C=sm(5,5);for(let i=1;i<5;i++)for(let j=1;j<5;j++){C[i][j]=D[i-1][j-1];C[0][j]-=C[i][j];C[i][0]-=C[i][j];C[0][0]+=C[i][j]}return C}

function simplex(perm,Q){
 let X=[range(4).map(()=>0)];for(let a of perm){let x=X.at(-1).slice();x[a]++;X.push(x)}
 let edges=pairs.map(([i,j])=>{let d=sub(X[j],X[i]);return {x:X[i],d,mask:d.reduce((s,v,k)=>s+(v<<k),0)-1,s:dot(d,Q.map(r=>dot(r,d)))}})
 let S=sm(5,5);pairs.forEach(([i,j],k)=>S[i][j]=S[j][i]=edges[k].s);
 let G=range(4).map(i=>range(4).map(j=>(S[0][i+1]+S[0][j+1]-S[i+1][j+1])/2)),D=inv(G),C=cov(D);
 let dCs=[];
 for(let e=0;e<10;e++){let [a,b]=pairs[e],T=sm(5,5);T[a][b]=T[b][a]=1;let H=range(4).map(i=>range(4).map(j=>(T[0][i+1]+T[0][j+1]-T[i+1][j+1])/2));dCs.push(cov(mul(mul(D,H),D).map(r=>r.map(v=>-v))))}
 let H=sm(10,10);
 for(let t=0;t<10;t++){
 let [i,j]=pairs[t],vs=tetra[t],es=[eId(vs[0],vs[1]),eId(vs[0],vs[2]),eId(vs[1],vs[2])],s=es.map(e=>edges[e].s),[a,b,c]=s,q2=2*a*b+2*a*c+2*b*c-a*a-b*b-c*c;
 assert(Math.abs(q2)>1e-12&&Math.abs(C[i][i]*C[j][j])>1e-12,'nonnull hinges/faces');
 for(let e=0;e<10;e++){let L=dCs[e],num=L[i][j]-C[i][j]*(L[i][i]/C[i][i]+L[j][j]/C[j][j])/2;
 for(let l=0;l<3;l++)H[es[l]][e]+=(a+b+c-2*s[l])*num/(2*q2);}
 }return {edges,H};
}
let simplices;
const dirs=range(15).map(i=>range(4).map(j=>((i+1)>>j)&1));
function symbol(k){
 let re=sm(15,15),im=sm(15,15);
 for(let {edges,H} of simplices)for(let a=0;a<10;a++)for(let b=0;b<10;b++){let A=edges[a],B=edges[b],th=dot(k,sub(B.x,A.x));re[A.mask][B.mask]+=H[a][b]*Math.cos(th);im[A.mask][B.mask]+=H[a][b]*Math.sin(th)}
 return {re,im};
}
function apply(H,z){return {re:H.re.map((r,i)=>dot(r,z.re)-dot(H.im[i],z.im)),im:H.re.map((r,i)=>dot(r,z.im)+dot(H.im[i],z.re))}}
function inner(a,b){return [dot(a.re,b.re)+dot(a.im,b.im),dot(a.re,b.im)-dot(a.im,b.re)]}
const norm=z=>Math.sqrt(inner(z,z)[0]), vec=(d)=>({re:d.map(v=>v[0]),im:d.map(v=>v[1])});
function gauge(k,j){return vec(dirs.map(d=>[2*d[j]*(Math.cos(dot(k,d))-1),2*d[j]*Math.sin(dot(k,d))]))}
function lift(k,h){return vec(dirs.map(d=>{let x=dot(d,h.map(r=>dot(r,d))),th=dot(k,d)/2;let f=th===0?1:Math.sin(th)/th;return [x*f*Math.cos(th),x*f*Math.sin(th)]}))}
function gaugeOrtho(k){
 let basis=[];for(let j=0;j<4;j++){let z=gauge(k,j);for(let v of basis){let [a,b]=inner(v,z);z.re=z.re.map((x,i)=>x-a*v.re[i]+b*v.im[i]);z.im=z.im.map((x,i)=>x-a*v.im[i]-b*v.re[i])}let l=norm(z);if(l>1e-12)basis.push({re:z.re.map(x=>x/l),im:z.im.map(x=>x/l)})}return basis
}
function proj(z,basis){for(let v of basis){let [a,b]=inner(v,z);z={re:z.re.map((x,i)=>x-a*v.re[i]+b*v.im[i]),im:z.im.map((x,i)=>x-a*v.im[i]-b*v.re[i])}}return z}
function realMat(H){return range(30).map(i=>range(30).map(j=>i<15?(j<15?H.re[i][j]:-H.im[i][j-15]):(j<15?H.im[i-15][j]:H.re[i-15][j-15])))}
function eigen(A){A=A.map(r=>r.slice());let n=A.length;for(let s=0;s<20000;s++){let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>m){m=Math.abs(A[i][j]);p=i;q=j}if(m<1e-12)break;let th=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(th),v=Math.sin(th),x=A[p][p],y=A[q][q],z=A[p][q];A[p][p]=c*c*x-2*c*v*z+v*v*y;A[q][q]=v*v*x+2*c*v*z+c*c*y;A[p][q]=A[q][p]=0;for(let i=0;i<n;i++)if(i!==p&&i!==q){x=A[i][p];y=A[i][q];A[i][p]=A[p][i]=c*x-v*y;A[i][q]=A[q][i]=v*x+c*y}}return A.map((r,i)=>r[i]).sort((a,b)=>a-b)}
function basisWithBody(k){
 let B=gaugeOrtho(k),e=vec(range(15).map(i=>[+(i===14),0]));e=proj(e,B);let l=norm(e);B.push({re:e.re.map(x=>x/l),im:e.im.map(x=>x/l)});return B;
}
function solve(H,J,B){
 let R=realMat(H);
 for(let v of B){let w=[...v.re,...v.im],z=[...v.im.map(x=>-x),...v.re];for(let i=0;i<30;i++)for(let j=0;j<30;j++)R[i][j]+=w[i]*w[j]+z[i]*z[j]}
 let x=inv(R).map(r=>dot(r,[...J.re,...J.im]));return {re:x.slice(0,15),im:x.slice(15)};
}


const Q=[[2,0,0,0],[0,2,1,0],[0,1,2,0],[0,0,0,-5]];
simplices=perms(range(4)).map(p=>simplex(p,Q));
const aux=dirs.map((d,i)=>[d.reduce((a,b)=>a+b,0),i]).filter(([n])=>n>=3).map(x=>x[1]);
const hPairs=[[1,1],[2,2],[3,3],[1,2],[1,3],[2,3]];
function cmat(H,V,W){return V.map(v=>W.map(w=>inner(v,apply(H,w))))}
function comp(C){return C.map(r=>r.map(x=>x[0]));}
function blockReal(C){let n=C.length,m=C[0].length;return range(2*n).map(i=>range(2*m).map(j=>i<n?(j<m?C[i][j][0]:-C[i][j-m][1]):(j<m?C[i-n][j][1]:C[i-n][j-m][0])))}
function trans(A){return A[0].map((_,j)=>A.map(r=>r[j]))}
function schur(k){
 let H=symbol(k),B=hPairs.map(([i,j])=>{let h=sm(4,4);h[i][j]=h[j][i]=1;return lift(k,h)});
 let A=aux.map(i=>vec(range(15).map(j=>[+(j===i),0])));
 let HH=blockReal(cmat(H,B,B)),AA=blockReal(cmat(H,A,A)),HA=blockReal(cmat(H,B,A)),iAA=inv(AA);
 let c=mul(mul(HA,iAA),trans(HA)),R=HH.map((r,i)=>r.map((x,j)=>x-c[i][j]));
 let eigA=eigen(AA),eig=eigen(R);
 return {R,eig,eigA,maxAux:Math.max(...eigA.map(Math.abs)),minAux:Math.min(...eigA.map(Math.abs)),B,A,H,HA,iAA};
}

let roots=[];
for(let direction of [[1,.3,.5],[1,1,0],[1,.5,-.5],[1,1,1]])for(let x of [.2,.1,.05]){
 let [a,b,c]=direction,r0=Math.sqrt(5*(a*a/2+(2*b*b-2*b*c+2*c*c)/3));
 const f=(r,j)=>schur([a*x,b*x,c*x,r*x]).eig[2*j];
 let lo=.9*r0,hi=1.1*r0,s=[],auxMin=Infinity;
 for(let j=0;j<6;j++){
  let l=lo,h=hi;if(f(l,j)*f(h,j)>=0)continue;
  let sign=Math.sign(f(l,j));
  for(let t=0;t<40;t++){let m=(l+h)/2;if(Math.sign(f(m,j))===sign)l=m;else h=m}
  let r=(l+h)/2,d=1e-4,slope=(f(r+d,j)-f(r-d,j))/(4*r*d*x*x/5);
  let S=schur([a*x,b*x,c*x,r*x]);auxMin=Math.min(auxMin,S.minAux);
  s.push({j,r,ratio:r/r0,residual:f(r,j),slope,weight:-1/slope});
 }
 roots.push({direction,x,r0,roots:s,auxMin});
}

function det(A){A=A.map(r=>r.slice());let d=1;for(let i=0;i<A.length;i++){let k=i;for(let j=i+1;j<A.length;j++)if(Math.abs(A[j][i])>Math.abs(A[k][i]))k=j;if(k!==i){[A[i],A[k]]=[A[k],A[i]];d=-d}let a=A[i][i];d*=a;for(let j=i+1;j<A.length;j++){let c=A[j][i]/a;for(let l=i+1;l<A.length;l++)A[j][l]-=c*A[i][l]}}return d}
function fid(A,B){return 8*Math.sqrt(det(A)*det(B))/det(A.map((r,i)=>r.map((x,j)=>x+B[i][j])))}
function ptr(a,b){return 2*Math.sqrt(a*b)/(a+b)}
let matrices=range(12).map(i=>{let B=range(3).map(j=>range(3).map(k=>Math.sin(2+i*3+j*7+k*13)));let G=mul(B,trans(B));return G.map((r,j)=>r.map((x,k)=>x+(j===k?1:0)))});
let record={pairTests:0,maxFidelityDiff:0,maxRatioDiff:0};
for(let A of matrices)for(let B of matrices){let C=inv(A),D=inv(B),f=fid(A,B),g=fid(C,D),t=ptr(det(A),det(B)),u=ptr(det(C),det(D));record.pairTests++;record.maxFidelityDiff=Math.max(record.maxFidelityDiff,Math.abs(f-g));record.maxRatioDiff=Math.max(record.maxRatioDiff,Math.abs(Math.log(f/t)-Math.log(g/u)))}
assert(record.maxRatioDiff<1e-12,'inversion identity');
record.curvatureExamples=[];record.integratedAction=[];
for(let a of [.01,.1,.5,1]){let n=20,U=range(n).map(i=>a*(1-Math.cos(i*2*Math.PI/n))),F=0;
 for(let u of U)for(let v of U){let g=q=>range(3).map(i=>range(3).map(j=>i===j?Math.exp(2*q):0));F=Math.max(F,Math.abs(fid(g(u),g(v))-fid(g(-u),g(-v))))}
 record.curvatureExamples.push({a,RatOrigin:-4*a,RinverseAtOrigin:4*a,maxPairDifference:F});
 let nFine=4096,action=sign=>range(nFine).reduce((s,i)=>{let x=i*2*Math.PI/nFine,u=a*(1-Math.cos(x));return s+2*Math.exp(sign*u)*a*a*Math.sin(x)**2*2*Math.PI/nFine},0);
 record.integratedAction.push({a,positive:action(1),inverse:action(-1),difference:action(1)-action(-1)});

}
console.log(JSON.stringify({roots,record},null,2));

