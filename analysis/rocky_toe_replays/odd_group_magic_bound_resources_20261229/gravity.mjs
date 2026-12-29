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

let data=[];
for(let [name,Q] of [['euclid',[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]],['skew',[[2,1,0,0],[1,2,1,0],[0,1,2,1],[0,0,1,2]]],['lorentz',[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,-5]]],['lorentzSkew',[[2,1,0,0],[1,2,1,0],[0,1,2,1],[0,0,1,-5]]]]){
 simplices=perms(range(4)).map(p=>simplex(p,Q));
 let samples=[];
 for(let k of [[.4,.3,.2,.1],[1,1.2,.2,-.4],[.2,0,0,0]]){
 let H=symbol(k),B=gaugeOrtho(k),maxGauge=Math.max(...B.map(v=>norm(apply(H,v)))),eig=eigen(realMat(H));assert(maxGauge<1e-9,'Ward');
 samples.push({k,maxGauge,rank:eig.filter(x=>Math.abs(x)>1e-9).length/2,negative:eig.filter(x=>x< -1e-9).length/2,body:Math.hypot(...H.re[14],...H.im[14])});
 }
 let tt=[];
 if(name==='lorentz')for(let x of [.5,.25,.125,.0625])for(let r of [0,1,Math.sqrt(5),3]){
 let k=[x,0,0,r*x],H=symbol(k),h1=sm(4,4),h2=sm(4,4);h1[1][1]=1;h1[2][2]=-1;h2[1][2]=h2[2][1]=1;
 let a=lift(k,h1),b=lift(k,h2);
 tt.push({x,r,plus:inner(a,apply(H,a))[0]/x**2,cross:inner(b,apply(H,b))[0]/x**2});
 }
 let signed=[];
 if(name==='lorentz')for(let x of [.5,.25,.125,.0625]){
 let k=[x,0,0,0],H=symbol(k),B=basisWithBody(k),q=range(15).map(()=>0);q[9]=.5;q[7]=q[1]=-.5;let J={re:q,im:q.map(()=>0)},z=solve(H,J,B);signed.push({x,response:inner(J,z)[0],scaled:x*x*inner(J,z)[0]});}
 data.push({name,Q,samples,tt,signed});
}

const p=101,mod=x=>((x%p)+p)%p,pow=(x,n)=>{let y=1;if(n<0){x=pow(x,p-2);n=-n}while(n){if(n&1)y=mod(x*y);x=mod(x*x);n>>=1}return y},iv=x=>{assert(mod(x)!==0,'mod denominator');return pow(x,p-2)};
function minv(A){let n=A.length,M=A.map((r,i)=>[...r,...range(n).map(j=>+(i===j))].map(mod));for(let j=0;j<n;j++){let k=j;while(k<n&&!M[k][j])k++;assert(k<n,'mod invert');[M[j],M[k]]=[M[k],M[j]];let d=iv(M[j][j]);M[j]=M[j].map(x=>mod(x*d));for(let i=0;i<n;i++)if(i!==j){let c=M[i][j];M[i]=M[i].map((x,l)=>mod(x-c*M[j][l]))}}return M.map(r=>r.slice(n))}
function msimplex(perm,Q){
 let X=[range(4).map(()=>0)];for(let a of perm){let x=X.at(-1).slice();x[a]++;X.push(x)}
 let edges=pairs.map(([i,j])=>{let d=sub(X[j],X[i]);return {x:X[i],d,mask:d.reduce((s,v,k)=>s+(v<<k),0)-1,s:mod(dot(d,Q.map(r=>dot(r,d))))}});
 let S=sm(5,5);pairs.forEach(([i,j],k)=>S[i][j]=S[j][i]=edges[k].s);
 let G=range(4).map(i=>range(4).map(j=>mod((S[0][i+1]+S[0][j+1]-S[i+1][j+1])*iv(2)))),D=minv(G),C=cov(D).map(r=>r.map(mod));
 let dCs=[];
 for(let e=0;e<10;e++){let [a,b]=pairs[e],T=sm(5,5);T[a][b]=T[b][a]=1;let H=range(4).map(i=>range(4).map(j=>mod((T[0][i+1]+T[0][j+1]-T[i+1][j+1])*iv(2))));dCs.push(cov(mul(mul(D,H),D).map(r=>r.map(v=>mod(-v)))).map(r=>r.map(mod)))}
 let H=sm(10,10);
 for(let t=0;t<10;t++){let [i,j]=pairs[t],vs=tetra[t],es=[eId(vs[0],vs[1]),eId(vs[0],vs[2]),eId(vs[1],vs[2])],s=es.map(e=>edges[e].s),[a,b,c]=s,q2=mod(2*a*b+2*a*c+2*b*c-a*a-b*b-c*c);
 for(let e=0;e<10;e++){let L=dCs[e],num=mod(L[i][j]-C[i][j]*mod(L[i][i]*iv(C[i][i])+L[j][j]*iv(C[j][j]))*iv(2));
 for(let l=0;l<3;l++)H[es[l]][e]=mod(H[es[l]][e]+(a+b+c-2*s[l])*num*iv(2*q2));}}
 return {edges,H}
}
function mrank(M){M=M.map(r=>r.map(mod));let a=0;for(let j=0;j<M[0].length;j++){let i=a;while(i<M.length&&!M[i][j])i++;if(i===M.length)continue;[M[a],M[i]]=[M[i],M[a]];let d=iv(M[a][j]);M[a]=M[a].map(v=>mod(v*d));for(let i=a+1;i<M.length;i++){let c=M[i][j];M[i]=M[i].map((v,k)=>mod(v-c*M[a][k]))}a++}return a}
let root=pow(2,25);assert(pow(root,2)===100,'root4');
for(let r of data){
 let sims=perms(range(4)).map(x=>msimplex(x,r.Q)),poly=Array.from({length:15},()=>Array.from({length:15},()=>new Map()));
 function acc(M,k,x){M.set(k,mod((M.get(k)||0)+x))}
 for(let {edges,H} of sims)for(let a=0;a<10;a++)for(let b=0;b<10;b++)acc(poly[edges[a].mask][edges[b].mask],sub(edges[b].x,edges[a].x).join(','),H[a][b]);
 let ward=0;for(let a=0;a<15;a++)for(let j=0;j<4;j++){let M=new Map();for(let b=0;b<15;b++)for(let [k,c] of poly[a][b]){let e=k.split(',').map(Number),v=2*dirs[b][j]*c;acc(M,e.map((x,i)=>x+dirs[b][i]).join(','),v);acc(M,k,-v)}for(let v of M.values()){assert(v===0,'mod Ward');ward++}}
 let ranks={};for(let n=0;n<256;n++){let z=range(4).map(i=>pow(root,(n>>(2*i))&3));let M=poly.map(row=>row.map(m=>{let s=0;for(let [k,c] of m){let e=k.split(',').map(Number);s=mod(s+c*e.reduce((s,v,i)=>mod(s*pow(z[i],v)),1))}return s}));let h=mrank(M);ranks[h]=(ranks[h]||0)+1}
 r.modular={p,ward,ranks};
}
console.log(JSON.stringify(data,null,2));

