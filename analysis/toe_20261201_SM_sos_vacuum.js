const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),key=x=>x.join(","),ok=(x,m)=>{if(!x)throw Error(m)},W=C.weights,S=C.simple_roots,sub=(a,b)=>a.map((v,i)=>v-b[i]),add=(a,b)=>a.map((v,i)=>v+b[i]),z=()=>I(27).map(()=>0),zero=()=>I(27).map(z);
function inv(a){let n=a.length,b=a.map((r,i)=>[...r,...I(n).map(j=>+(i===j))]);for(let i=0;i<n;i++){let k=b.findIndex((r,j)=>j>=i&&Math.abs(r[i])>1e-10);ok(k>=0,"inv");[b[i],b[k]]=[b[k],b[i]];let d=b[i][i];b[i]=b[i].map(x=>x/d);for(let j=0;j<n;j++)if(j!==i){let d=b[j][i];b[j]=b[j].map((v,k)=>v-d*b[i][k])}}return b.map(r=>r.slice(n))}
let B=inv(I(8).map(i=>S.map(r=>r[i]))),cart=S.map(a=>S.map(b=>dot(a,b)/4)),idx=new Map(W.map((w,i)=>[key(w),i])),R=new Map;for(let a of W)for(let b of W){let r=sub(a,b);if(dot(r,r)===8)R.set(key(r),r)}
function eps(a,b){let x=B.map(r=>Math.round(dot(r,a))),y=B.map(r=>Math.round(dot(r,b))),v=0;for(let i=0;i<8;i++){v+=x[i]*y[i];for(let j=0;j<i;j++)v+=x[i]*y[j]*cart[i][j]}return v%2===0?1:-1}
let G=[];for(let r of R.values())if(r.find(Boolean)>0){let A=zero();for(let j=0;j<27;j++){let i=idx.get(key(add(r,W[j])));if(i!==undefined)A[i][j]=eps(r,W[j])}G.push({re:A.map((row,i)=>row.map((v,j)=>(v+A[j][i])/Math.sqrt(2))),im:zero()},{re:zero(),im:A.map((row,i)=>row.map((v,j)=>(v-A[j][i])/Math.sqrt(2)))})}
for(let j=0;j<6;j++)G.push({re:zero().map((r,i)=>r.map((v,k)=>i===k?(j<5?W[i][j]/2:sum(W[i].slice(5))/(2*Math.sqrt(3))):0)),im:zero()});
const Hs=I(27).map(i=>{let A=zero();for(let {t,sign} of C.triples)if(t.includes(i)){let [a,b]=t.filter(j=>j!==i);A[a][b]=A[b][a]=sign}return A});
let x=10,y=11,h=W.map(w=>dot(w,[2,2,2,-3,-3,0,0,0])/2),P=I(27).map(i=>dot(Hs[x][i],Hs[x][i])),Q=I(27).map(i=>dot(Hs[y][i],Hs[y][i])),M=P.map((v,i)=>v*Q[i]);ok(h[x]===0&&h[y]===0&&M.every((v,i)=>!v||h[i]**2-h[i]-6===0),"zero");
const matmul=(A,B)=>A.map(r=>I(27).map(j=>sum(r.map((v,i)=>v*B[i][j])))),trans=A=>I(27).map(i=>A.map(r=>r[i])),sumMat=(A,B)=>A.map((r,i)=>r.map((v,j)=>v+B[i][j]));
// analytic real Jacobian columns of residuals: norm, inner, cubic gradients, mixed cubic, adjoint action, norm, polynomial projector.
function column(kind,k,imag){let dx=z(),dy=z(),D=zero(),Di=zero();if(kind===0)dx[k]=1;else if(kind===1)dy[k]=1;else{D=G[k].re;Di=G[k].im}
let a=[!imag?2*dx[x]:0,!imag?2*dy[y]:0,!imag?dx[y]+dy[x]:0,imag?-dx[y]+dy[x]:0];for(let v of [Hs[x].map(r=>dot(r,dx)),Hs[y].map(r=>dot(r,dy)),Hs[y].map((r,i)=>dot(r,dx)+dot(Hs[x][i],dy))])a.push(...v.map(t=>imag?0:t),...v.map(t=>imag?t:0));
for(let [u,v] of [[x,dx],[y,dy]])a.push(...I(27).map(i=>D[i][u]+(!imag?h[i]*v[i]:0)),...I(27).map(i=>Di[i][u]+(imag?h[i]*v[i]:0)));
a.push(2*sum(h.map((v,i)=>v*D[i][i]))/6);
let dP=zero(),dQ=zero();if(kind<2){let U=kind===0?Hs[k]:Hs[k],V=kind===0?Hs[x]:Hs[y],A=matmul(V,U),B=matmul(U,V),F=A.map((r,i)=>r.map((v,j)=>imag?v-B[i][j]:v+B[i][j]));if(kind===0)dP=F;else dQ=F}
for(let i=0;i<27;i++)for(let j=0;j<27;j++){let dM=dP[i][j]*Q[j]+P[i]*dQ[i][j],r=(h[i]**2-h[i]-6)*dM,s=(h[i]+h[j]-1)*M[j];a.push(s*D[i][j]+(!imag?r:0),s*Di[i][j]+(imag?r:0))}
return a}
let cols=[];for(let f=0;f<2;f++)for(let im of [false,true])for(let k=0;k<27;k++)cols.push(column(f,k,im));for(let k=0;k<78;k++)cols.push(column(2,k,false));
let gram=cols.map(a=>cols.map(b=>dot(a,b))),A=gram.map(r=>r.slice()),n=A.length;for(let k=0;k<n;k++){let p=k;for(let j=k+1;j<n;j++)if(Math.abs(A[j][k])>Math.abs(A[p][k]))p=j;if(Math.abs(A[p][k])<1e-7)continue;[A[p],A[k]]=[A[k],A[p]];for(let j=k+1;j<n;j++){let c=A[j][k]/A[k][k];for(let i=k;i<n;i++)A[j][i]-=c*A[k][i]}}
function rank(a,tol){a=a.map(r=>r.slice());let r=0;for(let j=0;j<a.length;j++){let p=r;for(let i=r;i<a.length;i++)if(Math.abs(a[i][j])>Math.abs(a[p][j]))p=i;if(Math.abs(a[p][j])<tol)continue;[a[r],a[p]]=[a[p],a[r]];for(let i=r+1;i<a.length;i++){let c=a[i][j]/a[r][j];for(let k=j;k<a.length;k++)a[i][k]-=c*a[r][k]}r++;if(r===a.length)break}return r}
let ranks=[1e-6,1e-7,1e-8].map(t=>rank(gram,t));let gaugeResidual=0,gaugeVectors=[];for(let a of G){let Dr=a.im.map((r,i)=>r.map((v,j)=>-(h[j]-h[i])*v)),Di=a.re.map((r,i)=>r.map((v,j)=>(h[j]-h[i])*v));let vv=[...a.im.map(r=>-r[x]),...a.re.map(r=>r[x]),...a.im.map(r=>-r[y]),...a.re.map(r=>r[y]),...G.map(b=>sum(Dr.flatMap((r,i)=>r.map((v,j)=>v*b.re[i][j]+Di[i][j]*b.im[i][j])))/6)];gaugeVectors.push(vv);let res=Math.sqrt(sum(I(cols[0].length).map(j=>sum(vv.map((v,i)=>v*cols[i][j]))**2)));gaugeResidual=Math.max(gaugeResidual,res)}ok(gaugeResidual<1e-9,'gauge residual '+gaugeResidual);let gaugeRank=rank(gaugeVectors.map(a=>gaugeVectors.map(b=>dot(a,b))),1e-7);ok(gaugeRank===66,'gauge orbit');return {gaugeResidual,gaugeRank,variables:cols.length,residuals:cols[0].length,jacobian_rank:ranks,zero_modes:cols.length-ranks[0],expected_gauge_orbit:66,common_projector_rank:sum(M),adjoint_norm:sum(h.map(v=>v*v))/6,hypercharge_eigenvalues:h}
}
console.log(JSON.stringify(run(C),null,2));
