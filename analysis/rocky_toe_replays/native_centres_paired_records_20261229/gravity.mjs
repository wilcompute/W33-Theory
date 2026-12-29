// Causal record tangent transport, signed holonomy curvature, cube Bianchi.
// Node.js or V8; Gram(F/2) only, no matrix differentiation of the unitary.
const d=3,I=()=>Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>+(i===j)));
const add=(a,b)=>a.map((r,i)=>r.map((v,j)=>v+b[i][j])), sub=(a,b)=>a.map((r,i)=>r.map((v,j)=>v-b[i][j])), sc=(a,s)=>a.map(r=>r.map(v=>v*s)), tr=a=>a[0].map((_,i)=>a.map(r=>r[i])), mul=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,v,k)=>s+v*b[k][j],0))), mv=(a,v)=>a.map(r=>r.reduce((s,x,i)=>s+x*v[i],0)), dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0), va=(a,b)=>a.map((v,i)=>v+b[i]), vs=(a,b)=>a.map((v,i)=>v-b[i]), vm=(a,s)=>a.map(v=>v*s), norm=a=>Math.sqrt(a.flat().reduce((s,v)=>s+v*v,0));
function inv(a){let z=a.map((r,i)=>[...r,...I()[i]]);for(let i=0;i<3;i++){let k=i;for(let j=i+1;j<3;j++)if(Math.abs(z[j][i])>Math.abs(z[k][i]))k=j;[z[i],z[k]]=[z[k],z[i]];let p=z[i][i];if(Math.abs(p)<1e-13)throw Error("singular");z[i]=z[i].map(v=>v/p);for(let j=0;j<3;j++)if(j!==i){let f=z[j][i];z[j]=z[j].map((v,k)=>v-f*z[i][k])}}return z.map(r=>r.slice(3))}
function chol(a){const l=I().map(r=>r.map(v=>0));for(let i=0;i<3;i++)for(let j=0;j<=i;j++){let s=a[i][j];for(let k=0;k<j;k++)s-=l[i][k]*l[j][k];l[i][j]=i===j?Math.sqrt(s):s/l[j][j]}if(!isFinite(norm(l)))throw Error("not SPD");return tr(l)}
function polar(a){let x=a;for(let k=0;k<8;k++){const y=sc(add(x,tr(inv(x))),.5);if(norm(sub(y,x))<2e-15){x=y;break}x=y}return x}
function assert(c,m){if(!c)throw Error(m)}
const e=I(),origin=[0,0,0], c=Math.sqrt(3/2);
const M=[[1.1,.23,-.12],[.07,.83,.16],[-.11,.18,1.21]];
function param(y,m){return mv(m,y)}
function gram(y,z,a,m){
  const x=param(y,m),v=param(z,m),rx=norm(x),rv=norm(v);
  const sx=rx?Math.sin(c*rx)/rx:c,sv=rv?Math.sin(c*rv)/rv:c;
  const q=Math.cos(c*rx)*Math.cos(c*rv)+sx*sv*dot(x,v);
  const dx=a/2*(x[0]**2-x[1]**2),dv=a/2*(v[0]**2-v[1]**2);
  return (4*q*q+1+4*q*Math.cos(3*(dv-dx)/Math.sqrt(2)))/18;
}
function geom(a,h,m=I()){
  let dt=h/4,cache=new Map(),links=new Map();
  const key=x=>x.map(v=>v.toFixed(11)).join(",");
  const move=(x,j,s)=>va(x,vm(e[j],s));
  // centered difference D_i=[P(x+dt e_i)-P(x-dt e_i)]/(2sqrt(2)dt).
  function cross(y,x){return e.map((_,i)=>e.map((_,j)=>(gram(move(y,i,dt),move(x,j,dt),a,m)-gram(move(y,i,dt),move(x,j,-dt),a,m)-gram(move(y,i,-dt),move(x,j,dt),a,m)+gram(move(y,i,-dt),move(x,j,-dt),a,m))/(4*dt*dt)))}
  function frame(x){let k=key(x);if(cache.has(k))return cache.get(k);let g=cross(x,x),R=chol(g),ri=inv(R);let r={R,ri,g};cache.set(k,r);return r}
  function link(x,y){let k=key(x)+">"+key(y);if(links.has(k))return links.get(k);const A=mul(mul(tr(frame(y).ri),cross(y,x)),frame(x).ri),U=polar(A);links.set(k,U);links.set(key(y)+">"+key(x),tr(U));return U}
  function chord(x,y){return mv(tr(frame(x).ri),e.map((_,i)=>(gram(move(x,i,dt),y,a,m)-gram(move(x,i,-dt),y,a,m)-gram(move(x,i,dt),x,a,m)+gram(move(x,i,-dt),x,a,m))/(2*dt)))}
  function loop(x,i,j,s,t){
    const y=move(x,i,s*h),z=move(y,j,t*h),w=move(x,j,t*h),xs=[x,y,z,w,x];let P=I(),closure=[0,0,0];
    for(let k=0;k<4;k++){closure=va(closure,mv(tr(P),chord(xs[k],xs[k+1])));P=mul(link(xs[k],xs[k+1]),P)}
    return {P,closure};
  }
  function scalar(x){const dual=tr(frame(x).ri);let R=0,sections=[],closures=[],traceLoss=0;
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
      let F=sc(I(),0),maxc=0;
      for(let s of [-1,1])for(let t of [-1,1]){let {P,closure}=loop(x,i,j,s,t);F=add(F,sc(sub(P,tr(P)),-s*t/(8*h*h)));maxc=Math.max(maxc,norm(closure));traceLoss+=3-P.reduce((z,r,k)=>z+r[k],0)}
      let term=dot(tr(dual)[i],mv(F,tr(dual)[j]));R+=2*term;sections.push(term);closures.push(maxc)
    }
    return {R,sections,torsionLoop:Math.max(...closures),traceLoss:traceLoss/4,g:frame(x).g};
  }
  function bianchi(x){let perms=[[0,1,2],[1,0,2],[1,2,0],[2,1,0],[2,0,1],[0,2,1]];let P=perms.map(p=>{let y=x,A=I();for(let j of p){let z=move(y,j,h);A=mul(link(y,z),A);y=z}return A});const faces=P.map((p,k)=>mul(tr(p),P[(k+1)%6]));let prod=faces.reduce((A,F)=>mul(A,F),I());let sum=faces.reduce((A,F)=>add(A,sc(sub(F,tr(F)),.5)),sc(I(),0));return {residual:norm(sub(prod,I())),naiveSum:norm(sum),nontrivial:Math.max(...faces.map(F=>norm(sub(F,I())))),orthogonality:Math.max(...P.map(p=>norm(sub(mul(tr(p),p),I()))))}
  }
  return {scalar,bianchi,link,frame}
}
const output={cases:[],cube:[],gauge:[]};
for(let a of [0,1,3])for(let chart of [I(),M]){
  let exact=9-2*a*a, rows=[];
  for(let h of [.2,.1,.05,.025,.0125,.00625]){
    let gg=geom(a,h,chart),s=gg.scalar(origin),b=gg.bianchi(origin);rows.push({h,...s,error:Math.abs(s.R-exact),cube:b})
  }
  assert(rows.at(-1).error<.02,"curvature mismatch "+JSON.stringify(rows.at(-1)));
  assert(rows.at(-1).error<rows[1].error/15,"curvature convergence");
  assert(rows.every(r=>r.cube.residual<1e-12),"Bianchi residual");
  output.cases.push({a,chart,exact,rows});
}
for(let h of [.2,.1,.05,.025,.0125,.00625])output.cube.push({h,...geom(3,h,M).bianchi([.13,-.06,.08])});
// Gauge covariance: rotate each of the four local frames independently.
function rot(a,b){return [[Math.cos(a),-Math.sin(a)*Math.cos(b),Math.sin(a)*Math.sin(b)],[Math.sin(a),Math.cos(a)*Math.cos(b),-Math.cos(a)*Math.sin(b)],[0,Math.sin(b),Math.cos(b)]]}
for(let a of [0,1,3]){
  let h=.1,gg=geom(a,h,M),x=origin,y=[h,0,0],z=[h,h,0],w=[0,h,0],xs=[x,y,z,w,x],O=[rot(.2,.1),rot(.4,-.7),rot(-.3,.5),rot(1.4,.9),rot(.2,.1)];
  let P=I(),Q=I();for(let k=0;k<4;k++){let U=gg.link(xs[k],xs[k+1]);P=mul(U,P);Q=mul(mul(mul(tr(O[k+1]),U),O[k]),Q)}
  let err=norm(sub(Q,mul(mul(tr(O[0]),P),O[0])));assert(err<1e-12,"gauge");
  output.gauge.push({a,err})
}
// Independent analytic graph curvature in SU(2) round base × R. The
// qutrit process manifold under this family has product metric.
function det(a){return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])}
function trace(a){return a.reduce((t,r,i)=>t+r[i],0)}
function outer(a,b){return a.map(v=>b.map(w=>v*w))}
function base(x){let r=norm(x),f=r?Math.sin(c*r)/(c*r):1;return r?add(sc(I(),f*f),sc(outer(x,x),(1-f*f)/(r*r))):I()}
function reference(x,a){
    const b=base(x),bi=inv(b),v=[a*x[0],-a*x[1],0],g=add(b,outer(v,v)),gi=inv(g),s=dot(v,mv(bi,v)),delta=1e-5;
    const db=e.map(z=>sc(sub(base(va(x,vm(z,delta))),base(vs(x,vm(z,delta)))),1/(2*delta)));
    let H=[[a,0,0],[0,-a,0],[0,0,0]];
    for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)for(let l=0;l<3;l++)H[i][j]-=.5*v[k]*bi[k][l]*(db[i][l][j]+db[j][l][i]-db[l][i][j]);
    let B=mul(gi,b),T=mul(gi,H),R=1.5*(trace(B)**2-trace(mul(B,B)))+(trace(T)**2-trace(mul(T,T)))/(1+s);
    return {R,volume:Math.sqrt(det(g))}
}
output.action=[];
for(let N of [4,8,12]){
  const h=.4/N, da=.001;
  let vals=[];
  for(let a of [1,2,3- da,3+da]){
    let gg=geom(a,h,I()),S=0,Sr=0,SG=0,maxR=0;
    for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++){
      let x=[i,j,k].map(v=>-.2+(v+.5)*h),s=gg.scalar(x),r=reference(x,a),weight=1+.3*x[0]-.2*x[1];
      S+=weight*s.R*Math.sqrt(det(s.g))*h**3;Sr+=weight*r.R*r.volume*h**3;maxR=Math.max(maxR,Math.abs(s.R-r.R))
    }
    vals.push({a,S,Sr,error:Math.abs(S-Sr),maxR})
  }
  let dS=(vals[3].S-vals[2].S)/(2*da),dr=(vals[3].Sr-vals[2].Sr)/(2*da);output.action.push({N,h,vals,dS,dr,variationError:Math.abs(dS-dr)});
}
assert(output.action.at(-1).variationError<output.action[0].variationError/4,"action variation convergence");
// Exact finite record cotangent lift on a periodic 14-real-amplitude free immersion.
const ks=[[0,0,0],[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1]];
const g0=sc(ks.reduce((s,k)=>add(s,outer(k,k)),sc(I(),0)),1/7),gi0=inv(g0);
function embed(x){
  const rad=ks.flatMap(k=>[Math.cos(dot(k,x)),Math.sin(dot(k,x))]),tan=ks.flatMap(k=>[-Math.sin(dot(k,x)),Math.cos(dot(k,x))]),q=vm(rad,1/Math.sqrt(7));
  let D=e.map((_,i)=>tan.map((u,t)=>u*ks[Math.floor(t/2)][i]/Math.sqrt(7)));
  let B=e.map((_,i)=>e.map((_,j)=>rad.map((u,t)=>u*(g0[i][j]-ks[Math.floor(t/2)][i]*ks[Math.floor(t/2)][j])/Math.sqrt(7))));
  return {q,D,B,rad}
}
function plus(...vs){return vs.reduce((a,b)=>va(a,b))}
function matP(x){let A=[[.017,.003,.004],[.003,-.008,-.001],[.004,-.001,.011]],B=[[.002,.007,.001],[.007,-.004,.002],[.001,.002,.003]],C=[[.003,-.002,.001],[-.002,.004,.002],[.001,.002,-.005]],u=[1,2,0],v=[0,1,1];return {P:add(A,add(sc(B,Math.cos(dot(u,x))),sc(C,Math.sin(dot(v,x))))),div:va(vm(mv(B,u),-Math.sin(dot(u,x))),vm(mv(C,v),Math.cos(dot(v,x))))}}
let errs=[],sumL=0,sumR=0,maxp=0,normalRankMin=Infinity;
const normalDirections=[[0,0],[1,1],[2,2],[0,1],[0,2],[1,2]];
function rank(A){A=A.map(r=>r.slice());let r=0;for(let j=0;j<A[0].length;j++){let k=r;while(k<A.length&&Math.abs(A[k][j])<1e-9)k++;if(k===A.length)continue;[A[r],A[k]]=[A[k],A[r]];for(let i=0;i<A.length;i++)if(i!==r){let c=A[i][j]/A[r][j];A[i]=A[i].map((v,l)=>v-c*A[r][l])}r++;if(r===A.length)break;}return r}
for(let i=0;i<12;i++)for(let j=0;j<12;j++)for(let k=0;k<12;k++){
  let x=[i,j,k].map(v=>2*Math.PI*v/12),{q,D,B,rad}=embed(x),{P,div}=matP(x);
  const n=plus(...normalDirections.map(([a,b])=>vm(B[a][b],-2*P[a][b]*(a===b?1:2))));
  const t=plus(...D.map((v,j)=>vm(v,-2*div[j]))),p=va(t,n);
  maxp=Math.max(maxp,norm(p));normalRankMin=Math.min(normalRankMin,rank(normalDirections.map(([i,j])=>B[i][j])));
  let err=Math.max(Math.abs(dot(p,q)),...D.map((v,j)=>Math.abs(dot(p,v)+2*mv(g0,div)[j])),...D.map(v=>Math.abs(dot(n,v))));
  errs.push(err);
  // Real normal perturbation field δq = (f_a r_a) with Σ f_a=0.
  let f=ks.map((z,a)=>.02*Math.sin(dot(z,x)+.3*a)),favg=f.reduce((s,v)=>s+v,0)/7;f=f.map(v=>v-favg);
  let dq=rad.map((v,t)=>v*f[Math.floor(t/2)]);
  // δg_ij = -2 δq·B_ij for pointwise normal δq.
  let dg=e.map((_,a)=>e.map((_,b)=>-2*dot(dq,B[a][b])));
  sumL+=dot(p,dq);sumR+=trace(mul(P,dg));
}
assert(normalRankMin===6&&Math.max(...errs)<1e-13&&Math.abs(sumL-sumR)<1e-12,"cotangent pullback");
let {q,D,B}=embed([.2,-.3,.4]),{P,div}=matP([.2,-.3,.4]);
let p=plus(...D.map((v,j)=>vm(v,-2*div[j])),...normalDirections.map(([a,b])=>vm(B[a][b],-2*P[a][b]*(a===b?1:2))));
function ket(q,p){let C=Math.sqrt((1+Math.sqrt(1-dot(p,p)))/2),b=vm(p,1/(2*C));return [vm(q,C),b]}
function overlap(a,b){return [dot(a[0],b[0])+dot(a[1],b[1]),dot(a[0],b[1])-dot(a[1],b[0])]}
let u=vm(D[0],1/norm(D[0])),w=vm(B[0][0],1/norm(B[0][0]));let eps=.00001,phases=[];
for(let v of [u,w]){
  // Smooth rotation in plane spanned by q,v, co-rotate p.
  let Q=va(vm(q,Math.cos(eps)),vm(v,Math.sin(eps))),pp=va(p,va(vm(v,dot(p,v)*(Math.cos(eps)-1)),vm(q,-dot(p,v)*Math.sin(eps))));
  let o=overlap(ket(q,p),ket(Q,pp));phases.push({estimate:-Math.atan2(o[1],o[0])/eps,target:dot(p,v),error:Math.abs(-Math.atan2(o[1],o[0])/eps-dot(p,v))})
}
assert(phases.every(r=>r.error<1e-8),"Berry tangent check");
output.cotangent={sites:1728,g0,normalRankMin,pointwiseResidual:Math.max(...errs),maxp,oneFormResidual:Math.abs(sumL-sumR),phases};
console.log(JSON.stringify(output,null,2));

