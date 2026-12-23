// Native cubic Hodge exchange and a single light Dirac taste, standalone Node.
const assert=(x,m)=>{if(!x)throw Error(m)};
const pi=Math.PI, I=[1,0], Z=[0,0];
const zadd=(a,b)=>[a[0]+b[0],a[1]+b[1]], zsub=(a,b)=>[a[0]-b[0],a[1]-b[1]], zmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]], conj=a=>[a[0],-a[1]], abs=a=>Math.hypot(...a);
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?I:Z));
const zero=n=>Array.from({length:n},()=>Array.from({length:n},()=>Z));
const add=(A,B)=>A.map((r,i)=>r.map((a,j)=>zadd(a,B[i][j])));
const sub=(A,B)=>A.map((r,i)=>r.map((a,j)=>zsub(a,B[i][j])));
const scale=(A,x)=>A.map(r=>r.map(a=>zmul(a,[x,0])));
const mul=(A,B)=>A.map((r,i)=>B[0].map((_,j)=>r.reduce((s,a,k)=>zadd(s,zmul(a,B[k][j])),Z)));
const dag=A=>A[0].map((_,j)=>A.map(r=>conj(r[j])));
const tr=A=>A.reduce((s,r,i)=>zadd(s,r[i]),Z);
const max=A=>Math.max(...A.flat().map(abs));
const kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(a=>s.map(b=>zmul(a,b)))));
const K=(a,b,c)=>kron(kron(a,b),c);
const X=[[Z,I],[I,Z]],Y=[[Z,[0,-1]],[[0,1],Z]],T=[[I,Z],[Z,[-1,0]]],pa=[X,Y,T],e=id(2),e8=id(8);
const alpha=pa.map(p=>K(X,p,e)),beta=pa.map(p=>K(T,e,p)),g=K(Y,e,e),bz=K(T,e,e);
let cliff=0;
for(let i=0;i<6;i++)for(let j=0;j<6;j++){let A=alpha.concat(beta);let C=add(mul(A[i],A[j]),mul(A[j],A[i]));cliff=Math.max(cliff,max(sub(C,scale(e8,i===j?2:0))));}
assert(cliff===0);
const n=1/Math.sqrt(3), bN=beta.reduce((v,b)=>add(v,scale(b,n)),zero(8)), Hm=scale(sub(bN,bz),.5);
assert(abs(tr(mul(Hm,Hm)))-4<1e-11); // four heavy states
function masses(k,M,dir=[n,n,n]){
 let w=k.map(q=>1-Math.cos(q)),s=k.map(Math.sin),r=w.reduce((s,x)=>s+x*x,0),a=w.reduce((s,x,i)=>s+x*dir[i],0),ss=s.reduce((s,x)=>s+x*x,0);
 let t=Math.sqrt(r+M*a+M*M/4), light=(r+M*a)/(t+M/2),heavy=t+M/2;
 return {O:ss+r,L:ss+light*light,H:ss+heavy*heavy,light,heavy,w,s,a,r};
}
const Ms=[.01,.1,1,2,10,1000],diffs=[];let samples=0, matrices=0, matrixResidual=0, cochainResidual=0;
function cochain(k){
 let A=zero(8);for(let j=0;j<3;j++){let z=[Math.cos(k[j])-1,Math.sin(k[j])];for(let b=0;b<8;b++)if(!(b>>j&1)){let t=b|(1<<j),p=0;for(let l=0;l<j;l++)p+=b>>l&1;let f=p%2?-1:1;A[t][b]=zmul(z,[f,0]);A[b][t]=conj(A[t][b]);}}
 return A;
}
for(let M of Ms){
 let worst=0,minratio=1,maxcorner=0,mincorner=1e100;
 let ax=masses([pi,0,0],M),bound=ax.O-ax.L;
 for(let i=-8;i<=8;i++)for(let j=-8;j<=8;j++)for(let h=-8;h<=8;h++){
  let k=[i,j,h].map(x=>x*pi/8),v=masses(k,M);samples++;
  assert(v.L<=v.O+1e-10&&v.L>=v.O/3-1e-10,"ratio");
  assert(v.H>=M*M-1e-10&&v.O-v.L<=bound+1e-9,"gap bound");
  assert((v.L<1e-12)===(i===0&&j===0&&h===0),"zeros");
  if(v.O>1e-12)minratio=Math.min(minratio,Math.sqrt(v.L/v.O));
  worst=Math.max(worst,v.O-v.L);
  if([i,j,h].every(x=>x===0||Math.abs(x)===8)&&(i||j||h))mincorner=Math.min(mincorner,Math.sqrt(v.L));
  if(Math.abs(i)===Math.abs(j)&&Math.abs(j)===Math.abs(h))assert(Math.abs(v.O-v.L)<1e-9,"diagonal equality");
 }
 diffs.push({M,maxSquaredError:worst,exactWorst:bound,minRatio:minratio,minCornerGap:mincorner,heavyGap:M});
 for(let t=0;t<20;t++){
  let k=[Math.sin(t+1),Math.cos(t+3),Math.sin(t+5)].map(x=>3*x),v=masses(k,M),D=zero(8);
  for(let i=0;i<3;i++)D=add(add(D,scale(alpha[i],v.s[i])),scale(beta[i],v.w[i]));
  let H=add(D,scale(Hm,M)),H2=mul(H,H);
  let R=max(mul(sub(H2,scale(e8,v.L)),sub(H2,scale(e8,v.H))))/(1+v.H*v.H);
  matrixResidual=Math.max(matrixResidual,R,abs(zsub(tr(H2),[4*(v.L+v.H),0]))/(1+v.H),max(add(mul(H,g),mul(g,H)))/(1+M),max(sub(H,dag(H))));matrices++;
  let C=cochain(k);cochainResidual=Math.max(cochainResidual,max(sub(mul(C,C),scale(e8,v.O))));
 }
}
assert(matrixResidual<1e-11&&cochainResidual<1e-11);
let minimaxChecks=0;
for(let t=0;t<1000;t++){
 let d=[Math.abs(Math.sin(1.5*t+.3)),Math.abs(Math.sin(.73*t+.15)),Math.abs(Math.cos(.817*t+.21))],norm=Math.hypot(...d);d=d.map(x=>x/norm);
 for(let M of [0.1,1,10,100]){let worst=0;for(let j=1;j<8;j++){let k=[0,1,2].map(i=>(j>>i&1)*pi),a=masses(k,M,d);worst=Math.max(worst,a.O-a.L);}let equal=masses([pi,0,0],M);assert(worst>=equal.O-equal.L-1e-10);minimaxChecks++;}
}
// Gauge covariance and curvature commutator norm: signed parallel shifts.
const L=3,N=L**3,xyz=Array.from({length:N},(_,j)=>[j%L,Math.floor(j/L)%L,Math.floor(j/L**2)]),ix=v=>v[0]+L*v[1]+L*L*v[2];
const sh=(x,i,s)=>{let v=xyz[x].slice();v[i]=(v[i]+s+L)%L;return ix(v)};
const ang=Array.from({length:N},(_,x)=>[0,1,2].map(i=>.17*Math.sin(7*x+3*i+.5)));
const f=Array.from({length:N},(_,x)=>.7*Math.sin(x*.381));
const link=(a,x,i,s)=>s===1?a[x][i]:-a[sh(x,i,-1)][i];
let delta=0,signed=0,res=0;
for(let x=0;x<N;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
 let a=link(ang,x,i,1)+link(ang,sh(x,i,1),j,1)-link(ang,x,j,1)-link(ang,sh(x,j,1),i,1);delta=Math.max(delta,2*Math.abs(Math.sin(a/2)));
}
const ang2=ang.map((r,x)=>r.map((a,i)=>a+f[x]-f[sh(x,i,1)]));
for(let x=0;x<N;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let si of [-1,1])for(let sj of [-1,1]){
 let a=link(ang,x,i,si)+link(ang,sh(x,i,si),j,sj),b=link(ang,x,j,sj)+link(ang,sh(x,j,sj),i,si);
 let a2=link(ang2,x,i,si)+link(ang2,sh(x,i,si),j,sj);
 let end=sh(sh(x,i,si),j,sj);res=Math.max(res,Math.abs(a2-a-f[x]+f[end]));signed=Math.max(signed,2*Math.abs(Math.sin((a-b)/2)));
}
assert(signed<=delta+1e-12&&res<1e-12);

// Exact-match modified gradient obstruction and ordinary-metric escape.
let metricChecks=0,metricError=0,identityError=0;
const rg=(3+Math.sqrt(17))/2;
let algebraicZero=0;
for(let i=0;i<3;i++){let z=[-1/rg,-1/rg,-1/rg];z[i]=rg;for(let j=0;j<3;j++){let gj=3*(z[j]-1/z[j])+z.reduce((a,x)=>a+x+1/x-2,0);algebraicZero=Math.max(algebraicZero,Math.abs(gj));}}
assert(algebraicZero<1e-12);
let chargeDisplacements=0;
for(let i=-6;i<=6;i++)for(let j=-6;j<=6;j++)for(let k=-6;k<=6;k++){if(!i&&!j&&!k)continue;let d=[i,j,k],sum=i+j+k;assert(d.some(x=>2*x-sum!==0));chargeDisplacements++;}
for(let t=0;t<1000;t++){
 let k=[Math.sin(1+t),Math.sin(3+.239*t),Math.cos(2+.317*t)].map(x=>pi*x),p=k.map(x=>2*Math.sin(x/2)),omega=p.reduce((s,x)=>s+x*x,0),G=p.map((x,i)=>Math.cos(k[i]/2)**2+omega/12),m=k.reduce((a,x)=>a+1-Math.cos(x),0)/Math.sqrt(3),E=k.reduce((a,x)=>a+Math.sin(x)**2,0)+m*m,PG=p.reduce((a,x,i)=>a+x*x*G[i],0);
 assert(G.every(g=>g>=1/3-1e-12&&g<=5/3+1e-12));metricError=Math.max(metricError,Math.abs(PG-E));
 let C=[[0,-p[2],p[1]],[p[2],0,-p[0]],[-p[1],p[0],0]],adj=[G[1]*G[2],G[0]*G[2],G[0]*G[1]];
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){
  let a=adj.reduce((s,x,l)=>s+x*C[l][i]*C[l][j],0),b=(i===j?PG*G[i]:0)-G[i]*p[i]*p[j]*G[j];identityError=Math.max(identityError,Math.abs(a-b));}
 metricChecks++;
}
assert(metricError<1e-11&&identityError<1e-11);
console.log(JSON.stringify({metricChecks,metricError,identityError,algebraicZero,chargeDisplacements,samples,matrices,cliff,matrixResidual,cochainResidual,minimaxChecks,diffs,gauge:{delta,signed,res,operatorSquareCurvatureBound:12*delta}},null,2));