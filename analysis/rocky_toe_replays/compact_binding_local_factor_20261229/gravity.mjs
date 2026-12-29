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
function simplex(perm){
 let X=[range(4).map(()=>0)];for(let a of perm){let x=X.at(-1).slice();x[a]++;X.push(x)}
 let edges=pairs.map(([i,j])=>{let d=sub(X[j],X[i]);return {x:X[i],d,mask:d.reduce((s,v,k)=>s+(v<<k),0)-1,s:dot(d,d)}});
 let S=sm(5,5);pairs.forEach(([i,j],k)=>S[i][j]=S[j][i]=edges[k].s);
 let G=range(4).map(i=>range(4).map(j=>(S[0][i+1]+S[0][j+1]-S[i+1][j+1])/2)),D=inv(G),C=cov(D);
 let dCs=[];
 for(let e=0;e<10;e++){let [a,b]=pairs[e],T=sm(5,5);T[a][b]=T[b][a]=1;let H=range(4).map(i=>range(4).map(j=>(T[0][i+1]+T[0][j+1]-T[i+1][j+1])/2));dCs.push(cov(mul(mul(D,H),D).map(r=>r.map(v=>-v))))}
 let H=sm(10,10),Hexact=sm(10,10);
 for(let t=0;t<10;t++){
  let [i,j]=pairs[t],vs=tetra[t],es=[eId(vs[0],vs[1]),eId(vs[0],vs[2]),eId(vs[1],vs[2])],s=es.map(e=>edges[e].s);
  let a=s[0],b=s[1],c=s[2],Q=Math.sqrt(2*a*b+2*a*c+2*b*c-a*a-b*b-c*c);
  let dA=s.map((v)=> (a+b+c-2*v)/(4*Q));
  let den=Math.sqrt(C[i][i]*C[j][j]),cos=-C[i][j]/den,sin=Math.sqrt(1-cos*cos);
  for(let e=0;e<10;e++){let L=dCs[e];let dc=-L[i][j]/den-cos*(L[i][i]/C[i][i]+L[j][j]/C[j][j])/2;let dtheta=-dc/sin;for(let l=0;l<3;l++){H[es[l]][e]+=dA[l]*dtheta;
    let q2=2*a*b+2*a*c+2*b*c-a*a-b*b-c*c;
    // C minor = q2/4 for unimodular simplex, exactly; cancel radicals.
    assert(4*(C[i][i]*C[j][j]-C[i][j]**2)===q2,'minor identity');
    let num=L[i][j]-C[i][j]*(L[i][i]/C[i][i]+L[j][j]/C[j][j])/2;
    Hexact[es[l]][e]+=48*(a+b+c-2*s[l])*num/(2*q2);
  }}
 }
 let asym=0;for(let i=0;i<10;i++)for(let j=0;j<10;j++)asym=Math.max(asym,Math.abs(H[i][j]-H[j][i]));assert(asym<1e-12,'local Hessian symmetry');
 for(let i=0;i<10;i++)for(let j=0;j<10;j++){assert(Number.isInteger(Hexact[i][j])&&Math.abs(H[i][j]-Hexact[i][j]/48)<1e-12,'exact rational Hessian');H[i][j]=Hexact[i][j]/48}return {edges,H,Hexact};
}
let simplices=perms(range(4)).map(simplex);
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
let results=[];
for(let k of [[.4,.3,.2,.1],[1,1.2,.2,-.4],[.2,0,0,0],[0,0,0,.2],[.07,.11,.13,.17]]){
 let H=symbol(k),B=gaugeOrtho(k),maxGauge=Math.max(...B.map(v=>norm(apply(H,v)))),eig=eigen(realMat(H));
 assert(maxGauge<1e-10,'vertex gauge symmetry');
 results.push({k,gaugeRank:B.length,maxGauge,zeroEigenvalues:eig.filter(x=>Math.abs(x)<1e-9).length/2,negative:eig.filter(x=>x< -1e-9).length/2,positive:eig.filter(x=>x>1e-9).length/2,minNonzero:eig.filter(x=>Math.abs(x)>1e-9).sort((a,b)=>Math.abs(a)-Math.abs(b))[0]});
}
let row15=0;for(let {edges,H} of simplices)for(let i=0;i<10;i++)if(edges[i].mask===14)row15=Math.max(row15,...H[i].map(Math.abs));assert(row15<1e-12,'body diagonal exact null');
let denom=0;
for(let d=1;d<=96;d++)if(simplices.every(s=>s.H.flat().every(x=>Math.abs(x*d-Math.round(x*d))<1e-10))){denom=d;break}
// Verify the Laurent-polynomial Ward identity and modular rank, no eigenvalue tolerance.
let poly=Array.from({length:15},()=>Array.from({length:15},()=>new Map()));
const key=v=>v.join(',');
function accumulate(M,k,v){M.set(k,(M.get(k)||0)+v)}
for(let {edges,Hexact} of simplices)for(let a=0;a<10;a++)for(let b=0;b<10;b++)accumulate(poly[edges[a].mask][edges[b].mask],key(sub(edges[b].x,edges[a].x)),Hexact[a][b]);
let wardTerms=0;
for(let a=0;a<15;a++)for(let j=0;j<4;j++){
 let M=new Map();
 for(let b=0;b<15;b++)for(let [k,c] of poly[a][b]){let e=k.split(',').map(Number),v=2*dirs[b][j]*c;accumulate(M,key(e.map((x,i)=>x+dirs[b][i])),v);accumulate(M,k,-v)}
 for(let v of M.values()){assert(v===0,'exact Laurent Ward');wardTerms++}
}
const prime=97,mod=x=>((x%prime)+prime)%prime;
function pow(x,n){if(n<0){x=pow(x,prime-2);n=-n}let y=1;while(n){if(n&1)y=mod(x*y);x=mod(x*x);n>>=1}return y}
function rank(M){M=M.map(r=>r.map(mod));let a=0;for(let j=0;j<M[0].length;j++){let i=a;while(i<M.length&&!M[i][j])i++;if(i===M.length)continue;[M[a],M[i]]=[M[i],M[a]];let d=pow(M[a][j],prime-2);M[a]=M[a].map(v=>mod(v*d));for(let i=a+1;i<M.length;i++){let c=M[i][j];M[i]=M[i].map((v,k)=>mod(v-c*M[a][k]))}a++}return a}
let root=pow(5,24);assert(pow(root,2)===96,'root4');
let rankCensus={},gaugeCensus={};
for(let n=0;n<256;n++){let r=range(4).map(i=>pow(root,(n>>(2*i))&3));
 let M=poly.map(row=>row.map(m=>{let s=0;for(let [k,c] of m){let e=k.split(',').map(Number);s=mod(s+c*e.reduce((p,v,i)=>mod(p*pow(r[i],v)),1))}return s}));
 let G=dirs.map(d=>range(4).map(j=>2*d[j]*mod(d.reduce((p,v,i)=>mod(p*pow(r[i],v)),1)-1)));
 let h=rank(M),g=rank(G);rankCensus[h]=(rankCensus[h]||0)+1;gaugeCensus[g]=(gaugeCensus[g]||0)+1;
}
let tt=[];
for(let x of [.5,.25,.125,.0625]){
 let k=[x,0,0,0],H=symbol(k),B=gaugeOrtho(k),h1=sm(4,4),h2=sm(4,4);h1[1][1]=1;h1[2][2]=-1;h2[1][2]=h2[2][1]=1;
 let a=proj(lift(k,h1),B),b=proj(lift(k,h2),B),ea=inner(a,apply(H,a))[0],eb=inner(b,apply(H,b))[0],mix=inner(a,apply(H,b));
 tt.push({x,plus:ea,cross:eb,plusOverK2:ea/(x*x),crossOverK2:eb/(x*x),mix});
}
// A conserved static Euclidean source for signed transverse vector shear h_{31}.
// k along x0, every edge in readout has d0=0 -> exact gauge orthogonality.
function basisWithBody(k){
 let B=gaugeOrtho(k),e=vec(range(15).map(i=>[+(i===14),0]));e=proj(e,B);let l=norm(e);B.push({re:e.re.map(x=>x/l),im:e.im.map(x=>x/l)});return B;
}
function solve(H,J,B){
 let R=realMat(H);
 for(let v of B){let w=[...v.re,...v.im],z=[...v.im.map(x=>-x),...v.re];for(let i=0;i<30;i++)for(let j=0;j<30;j++)R[i][j]+=w[i]*w[j]+z[i]*z[j]}
 let x=inv(R).map(r=>dot(r,[...J.re,...J.im]));return {re:x.slice(0,15),im:x.slice(15)};
}
let source=[];
for(let x of [.5,.25,.125,.0625]){
 let k=[x,0,0,0],H=symbol(k),B=basisWithBody(k);
 let q=range(15).map(()=>0);q[(1<<3)+(1<<1)-1]=.5;q[(1<<3)-1]=q[(1<<1)-1]=-.5;
 let J={re:q,im:q.map(()=>0)},gmax=Math.max(...B.map(v=>Math.hypot(...inner(v,J))));
 assert(gmax<1e-12,'exact transverse source');
 let sol=solve(H,J,B),res=apply(H,sol),residual=norm({re:res.re.map((v,i)=>v-J.re[i]),im:res.im.map((v,i)=>v-J.im[i])});
 let response=inner(J,sol)[0],dens=sol.re[(1<<3)-1],vecOpp=solve(H,{re:q.map(x=>-x),im:J.im},B);
 assert(residual<1e-8&&Math.abs(inner(J,vecOpp)[0]+response)<1e-8,'source linear reversal');
 source.push({x,response,scaledResponse:response*x*x,inducedTimeDiagonal:dens*x*x,residual});
}
// Exact rational source response by polynomial determinant identity.
function detBig(A){A=A.map(r=>r.slice());let n=A.length,prev=1n,sgn=1n;for(let k=0;k<n-1;k++){let p=k;while(p<n&&A[p][k]===0n)p++;if(p===n)return 0n;if(p!==k){[A[k],A[p]]=[A[p],A[k]];sgn=-sgn}let a=A[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){let v=A[i][j]*a-A[i][k]*A[k][j];assert(v%prev===0n,'Bareiss exact division');A[i][j]=v/prev}for(let i=k+1;i<n;i++)A[i][k]=0n;prev=a}return sgn*A[n-1][n-1]}
const keep=range(15).filter(i=>![0,2,4,8,14].includes(i)); // remove d0,d0+d1,d0+d2,d0+d3,body
let sourcePolynomialChecks=0;
for(let x=2n;x<=22n;x++){
 let K=keep.map(i=>keep.map(j=>{let z=0n;for(let [k,c] of poly[i][j]){let e=Number(k.split(',')[0]);z+=BigInt(c)*x**BigInt(e+1)}return z}));
 let j=keep.map(i=>i===((1<<3)+(1<<1)-1)?1n:i===((1<<3)-1)||i===((1<<1)-1)?-1n:0n);
 let D=detBig(K),Db=detBig([...K.map((r,i)=>[...r,j[i]]),[...j,0n]]);
 assert(D!==0n&&6n*(x-1n)**2n*Db===D,'exact source polynomial');sourcePolynomialChecks++;
}
// Exact metric-adapted normal-normal bracket for moving spacelike embeddings.
// Verification by differentiating actual local normals; no pointwise chain rule.
function mink(a,b){return -a[0]*b[0]+dot(a.slice(1),b.slice(1))}
function geom(X,L){
 const n=X.length,idx=(i,a,d)=>{let r=[i%L,Math.floor(i/L)%L,Math.floor(i/(L*L))];r[a]=(r[a]+d+L)%L;return r[0]+L*r[1]+L*L*r[2]};
 let a=2*Math.PI/L;
 const D=(F,i,j)=>F[idx(i,j,1)].map((v,k)=>(v-F[idx(i,j,-1)][k])/(2*a));
 let E=X.map((_,i)=>range(3).map(j=>D(X,i,j).map((v,k)=>v+(k===j+1?1:0))));
 let q=E.map(e=>e.map(x=>e.map(y=>mink(x,y)))),qi=q.map(inv);
 let N=E.map(e=>{let M=e.map(r=>r.slice(1)),t=e.map(r=>r[0]),v=inv(M).map(r=>dot(r,t)),s=1/Math.sqrt(1-dot(v,v));return [s,...v.map(x=>x*s)]});
 return {E,qi,N,D};
}
let emb=[];
for(let L of [4,6,8]){
 const n=L**3,a=2*Math.PI/L,coords=range(n).map(i=>[i%L,Math.floor(i/L)%L,Math.floor(i/(L*L))].map(x=>x*a));
 let X=coords.map(([x,y,z])=>[.13*Math.sin(x)+.05*Math.cos(y+z),.04*Math.sin(y),.03*Math.cos(z),.04*Math.sin(x+y)]);
 let f=coords.map(([x,y,z])=>1+.2*Math.cos(x+y)),g=coords.map(([x,y,z])=>.3*Math.sin(y)+.5*Math.cos(z));
 let {E,qi,N,D}=geom(X,L),V=N.map((v,i)=>v.map(x=>x*f[i])),W=N.map((v,i)=>v.map(x=>x*g[i]));
 let dt=1e-5;
 function differ(Y){let A=geom(X.map((r,i)=>r.map((x,j)=>x+dt*Y[i][j])),L).N,B=geom(X.map((r,i)=>r.map((x,j)=>x-dt*Y[i][j])),L).N;return A.map((r,i)=>r.map((x,j)=>(x-B[i][j])/(2*dt)))}
 let dV=differ(V),dW=differ(W),err=0,normal=0,shiftDrift=0;
 for(let i=0;i<n;i++){
  // Poisson bracket coefficient is negative vector-field commutator.
  let actual=dW[i].map((x,j)=>f[i]*x-g[i]*dV[i][j]);
  let t=range(3).map(j=>g[i]*mink(N[i],D(V,i,j))-f[i]*mink(N[i],D(W,i,j)));
  let S=qi[i].map(r=>dot(r,t)),pred=range(4).map(j=>E[i].reduce((s,e,k)=>s+e[j]*S[k],0));
  err=Math.max(err,...actual.map((x,j)=>Math.abs(x-pred[j])));
  normal=Math.max(normal,Math.abs(mink(N[i],actual)));
  let fsc=f.map(x=>[x]),gsc=g.map(x=>[x]),bare=range(3).map(j=>f[i]*D(gsc,i,j)[0]-g[i]*D(fsc,i,j)[0]);
  shiftDrift=Math.max(shiftDrift,...t.map((x,j)=>Math.abs(x-bare[j])));
 }
 assert(err<1e-8&&normal<1e-8,'exact embeddable bracket');
 let T1=E.map((e,i)=>e[0].map(x=>x*f[i])),T2=E.map((e,i)=>e[1].map(x=>x*g[i]));
 let tangentialNormal=0;
 for(let i=0;i<n;i++){let a=D(T2,i,0),b=D(T1,i,1),v=a.map((x,k)=>f[i]*x-g[i]*b[k]);tangentialNormal=Math.max(tangentialNormal,Math.abs(mink(N[i],v)))}
 emb.push({L,vertices:n,maxError:err,maxNormalResidual:normal,overlapCorrection:shiftDrift,tangentialBracketNormal:tangentialNormal});
}
console.log(JSON.stringify({simplexCount:simplices.length,results,tt,row15,denom,wardTerms,rankCensus,gaugeCensus,source,sourcePolynomialChecks,emb},null,2));

