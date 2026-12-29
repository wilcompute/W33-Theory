// Reproduces the exact finite and numerical continuous certificates.
function main(){
const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))),Z=n=>I(n).map(r=>r.map(()=>0));
const tr=a=>a[0].map((_,j)=>a.map(r=>r[j])), mul=(a,b)=>{let c=Z(a.length);for(let i=0;i<a.length;i++)for(let k=0;k<a.length;k++)if(a[i][k])for(let j=0;j<a.length;j++)c[i][j]+=a[i][k]*b[k][j];return c},add=(a,b,t=1)=>a.map((r,i)=>r.map((x,j)=>x+t*b[i][j])),sc=(a,t)=>a.map(r=>r.map(x=>x*t)),norm=a=>Math.max(...a.flat().map(Math.abs)),comm=(a,b)=>add(mul(a,b),mul(b,a),-1),mod=x=>(x%3+3)%3,mm=(a,b)=>mul(a,b).map(r=>r.map(mod)),eq=(a,b)=>norm(add(a,b,-1))<1e-10,assert=(x,m)=>{if(!x)throw Error(m)};
let seed=41277;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
function M(n,i){let m=Z(n);for(let a of [i,i+1]){m[a][i]=-1;m[a][i+1]=1}return m}
let n=5,d=4,ms=Array.from({length:d},(_,i)=>M(n,i)),ord=[0,2,1,3];function F(q,inv=false){let a=I(n);for(let i of inv?ord.slice().reverse():ord)a=mm(a,add(I(n),ms[i],(inv?-1:1)*q[i]));return a}
const digits=(k,m)=>Array.from({length:m},(_,i)=>Math.floor(k/3**i)%3),inc=(q,i)=>q.map((x,j)=>mod(x+(i===j))),mv=(a,x)=>a.map(r=>mod(r.reduce((s,v,k)=>s+v*x[k],0)));
let flat=0,cycles=0,statechecks=0,bare=0;
for(let k=0;k<81;k++){
let q=digits(k,d),A=F(q),Ai=F(q,true),L=ms.map((_,i)=>mm(F(inc(q,i)),Ai));assert(eq(mm(A,Ai),I(n)),'inverse');
for(let i=0;i<d;i++){let qi=inc(q,i),qii=inc(qi,i),B=F(qi),Bi=F(qi,true);assert(eq(mm(mm(mm(A,F(qii,true)),mm(F(qii),Bi)),L[i]),I(n)),'cycle');cycles++;
for(let j=i+1;j<d;j++){let qj=inc(q,j),qij=inc(qi,j);assert(eq(mm(mm(F(qij),Bi),L[i]),mm(mm(F(qij),F(qj,true)),L[j])),'flat');flat++}
for(let l=0;l<243;l++){let x=digits(l,n),yp=mv(L[i],mv(A,x));assert(mv(Bi,yp).join()==x.join(),'data');statechecks++}}}
for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)if(!eq(mm(add(I(n),ms[i]),add(I(n),ms[j])),mm(add(I(n),ms[j]),add(I(n),ms[i]))))bare++;
assert(bare===3,'bare');
function exp(a,t){let b=sc(a,t),r=I(a.length),term=I(a.length);for(let k=1;k<=18;k++){term=sc(mul(term,b),1/k);r=add(r,term)}return r}
let charts=[],flatCurvature=0,canonicalChecks=0;
for(let n of [5,9,17,31]){
let J=Z(2*n);for(let i=0;i<n;i++){J[i][i+n]=1;J[i+n][i]=-1}
let G=[],center=[],order=[];for(let i=0;i<n-1;i++){let m=M(n,i),a=Z(2*n);for(let j=0;j<n;j++)for(let k=0;k<n;k++){a[j][k]=m[j][k]/2;a[j+n][k+n]=-m[k][j]/2}G.push(a);center.push(i+.5)}
for(let i=0;i<n;i++){let k=Z(2*n);k[n+i][n+i]=1;for(let j of [i-1,i+1])if(j>=0&&j<n){k[i][i]+=.5;k[j][j]+=.5;k[i][j]-=.5;k[j][i]-=.5}G.push(mul(J,k));center.push(i)}
for(let r=0;r<2;r++)for(let i=r;i<n-1;i+=2)order.push(i);for(let r=0;r<3;r++)for(let i=r;i<n;i+=3)order.push(n-1+i);
let nearest=0,other=0;
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){assert(eq(comm(G[n-1+i],G[n-1+j]),j===i+1?G[i]:Z(2*n)),'energy bracket');if(j===i+1)nearest++;else other++}
let y=G.map(()=>.25*(rnd()-.5));
function get(y){let pre=I(2*n),pi=I(2*n),A=[],pos=[];for(let [k,i] of order.entries()){pos[i]=k;A[i]=mul(mul(pre,G[i]),pi);pre=mul(pre,exp(G[i],y[i]));pi=mul(exp(G[i],-y[i]),pi)}return {F:pre,Fi:pi,A,pos}}
let a=get(y),sym=norm(add(mul(mul(tr(a.F),J),a.F),J,-1)),iv=norm(add(mul(a.F,a.Fi),I(2*n),-1));assert(sym<1e-10&&iv<1e-10,'symplectic');
let range=0;for(let i=0;i<G.length;i++){let A=a.A[i];assert(norm(add(mul(tr(A),J),mul(J,A)))<1e-10,'Hamiltonian');canonicalChecks++;for(let j=0;j<2*n;j++)for(let k=0;k<2*n;k++)if(Math.abs(A[j][k])>1e-11)range=Math.max(range,Math.abs(j%n-center[i]),Math.abs(k%n-center[i]))}
let res=0,eps=1e-5;
for(let k=0;k<(n<=9?3:0);k++){let i=Math.floor(rnd()*G.length),j=(i+1+Math.floor(rnd()*(G.length-1)))%G.length;
const deriv=(i,j)=>{let p=y.slice(),m=y.slice();p[i]+=eps;m[i]-=eps;return sc(add(get(p).A[j],get(m).A[j],-1),1/(2*eps))}
let er=norm(add(add(deriv(i,j),deriv(j,i),-1),comm(a.A[i],a.A[j]),-1));res=Math.max(res,er);flatCurvature++;assert(er<1e-8,'flat numeric')}
let h=Z(2*n);for(let i=n-1;i<G.length;i++)h=add(h,G[i]); // Taylor coefficient via sparse path: first far derivative from phi_0 to phi_{n-1}
let power=I(2*n),first=-1,coeff;
for(let i=1;i<=2*n;i++){power=mul(power,h);if(Math.abs(power[n-1][0])>1e-9){first=i;coeff=power[n-1][0];break}}
assert(first===2*(n-1)&&coeff===1,'far derivative');
charts.push({n,nearestNormalBrackets:nearest,otherNormalBrackets:other,symplecticResidual:sym,inverseResidual:iv,generatorRadius:range,curvatureFiniteDifference:res,trueWaveFirstFarCoefficientOrder:first,trueWaveFirstFarDerivative:coeff})}
const dot=(v,w)=>-v[0]*w[0]+v[1]*w[1],va=(a,b,s=1)=>a.map((x,i)=>x+s*b[i]),vs=(a,s)=>a.map(x=>s*x),vm=a=>Math.max(...a.map(Math.abs));
let rows=[];
for(let n of [16,32,64,128,256,512]){
let a=2*Math.PI/n,g=Array.from({length:n},(_,i)=>i*a),D=s=>s.map((_,i)=>vs(va(s[(i+1)%n],s[(i+n-1)%n],-1),1/(2*a)));
let T=g.map(x=>[.12*Math.sin(x)+.04*Math.cos(2*x),.08*Math.sin(2*x)]),v=D(T).map(w=>[w[0],w[1]+1]),q=v.map(w=>dot(w,w)),normal=v.map((w,i)=>[w[1]/Math.sqrt(q[i]),w[0]/Math.sqrt(q[i])]);assert(Math.min(...q)>.5,'spacelike');
let N=g.map(x=>1+.2*Math.cos(2*x)),M=g.map(x=>.7*Math.sin(x)+.2*Math.cos(3*x)),s=g.map(x=>.3*Math.cos(x)+.1*Math.sin(3*x)),t=g.map(x=>.2*Math.sin(2*x)-.1*Math.cos(x));
let nv=d=>d.map((w,i)=>vs(v[i],-dot(normal[i],w)/q[i])),gen=(p,k)=>p.map((x,i)=>vs(k==='N'?normal[i]:v[i],x)),br=(p,k,r,h)=>{let da=D(gen(p,k)),db=D(gen(r,h));if(h==='N')da=nv(da);if(k==='N')db=nv(db);return da.map((w,i)=>va(vs(db[i],p[i]),vs(w,r[i]),-1))};
let V=g.map(x=>[.12*Math.cos(x)-.08*Math.sin(2*x),1+.16*Math.cos(2*x)]),Q=V.map(w=>dot(w,w)),NV=V.map((w,i)=>[w[1]/Math.sqrt(Q[i]),w[0]/Math.sqrt(Q[i])]),bs=[br(N,'N',M,'N'),br(s,'D',M,'N'),br(s,'D',t,'D')],e=[0,0,0],poll=[0,0,0],re=0;
for(let i=0;i<n;i++){let x=g[i],np=-.4*Math.sin(2*x),mp=.7*Math.cos(x)-.6*Math.sin(3*x),sp=-.3*Math.sin(x)+.3*Math.cos(3*x),tp=.4*Math.cos(2*x)+.1*Math.sin(x),tar=[vs(V[i],(N[i]*mp-M[i]*np)/Q[i]),vs(NV[i],s[i]*mp),vs(V[i],s[i]*tp-t[i]*sp)];
for(let j=0;j<3;j++){let b=bs[j][i];e[j]=Math.max(e[j],vm(va(b,tar[j],-1)));let nc=-dot(b,normal[i]),tc=dot(b,v[i])/q[i];poll[j]=Math.max(poll[j],Math.abs(j===1?tc:nc));re=Math.max(re,vm(va(va(vs(normal[i],nc),vs(v[i],tc)),b,-1)))}}
assert(re<1e-10&&poll[0]<1e-10,'frame decomposition');rows.push({n,spacing:a,normalNormal:e[0],mixed:e[1],spatialSpatial:e[2],normalNormalNormalPollution:poll[0],mixedTangentialPollution:poll[1],spatialSpatialNormalPollution:poll[2],exactFrameDecompositionResidual:re})}
for(let j=1;j<rows.length;j++)assert(rows[j].normalNormal<.4*rows[j-1].normalNormal&&rows[j].mixed<.4*rows[j-1].mixed&&rows[j].spatialSpatial<.4*rows[j-1].spatialSpatial,'second order')
return {finite:{rodConfigurations:81,flatPlaquettes:flat,clockCycles:cycles,matterBasisCovarianceChecks:statechecks,bareNoncommutingEdgePairs:bare,logicalDimension:243,physicalBasisDimension:19683},continuous:{canonicalConnectionMatrices:canonicalChecks,finiteDifferenceCurvatureChecks:flatCurvature,charts},embedding:rows}
}
console.log(JSON.stringify(main(),null,2));
