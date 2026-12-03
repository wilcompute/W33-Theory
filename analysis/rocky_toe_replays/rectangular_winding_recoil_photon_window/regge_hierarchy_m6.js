// Node.js standalone: fixed-boundary curved Regge refinement, direct versus two nested hierarchies.
const pi=Math.PI,A=[0,0,0,0],B=[1,0,0,0],C=[0,1,0,0];
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),sub=(a,b)=>a.map((x,i)=>x-b[i]);
const mag=a=>Math.sqrt(dot(a,a)),key=a=>[...a].sort((x,y)=>x-y).join(",");
const clamp=x=>Math.max(-1,Math.min(1,x));
function inv(M){
 const n=M.length,K=M.map((a,i)=>[...a,...a.map((_,j)=>+(i===j))]);
 for(let i=0;i<n;i++){
  let p=i;for(let j=i+1;j<n;j++)if(Math.abs(K[j][i])>Math.abs(K[p][i]))p=j;
  [K[i],K[p]]=[K[p],K[i]];
  if(Math.abs(K[i][i])<1e-13)throw Error("degenerate");
  const a=K[i][i];K[i]=K[i].map(x=>x/a);
  for(let j=0;j<n;j++)if(i!==j){const b=K[j][i];K[j]=K[j].map((x,k)=>x-b*K[i][k]);}
 }
 return K.map(r=>r.slice(n));
}

const c=-.4,vs=[3,4,5,6],cells=[1,2].flatMap(k=>vs.map(v=>[0,k,...vs.filter(w=>w!==v)]));
function stat(x){
 const q=x-15,R=15/7+25/q,O=10/7+25/q;
 const da=2*pi-3*Math.acos(-O/R),db=2*pi-4*Math.acos(5/Math.sqrt(q*R));
 return {x,da,db,g:da*Math.sqrt(x-1)/2+3*db*(1-c)/(4*Math.sqrt(1-c*c))};
}
let lo=22.5,hi=30;
for(let n=0;n<60;n++){const z=(lo+hi)/2;if(stat(z).g>0)lo=z;else hi=z;}
const {x,da,db}=stat((lo+hi)/2);
const perm=a=>a.length?a.flatMap((v,k)=>perm(a.filter((_,j)=>j!==k)).map(p=>[v,...p])):[[]];
const permutations=perm([0,1,2,3]), seq=a=>a.every((v,j)=>j===0||a[j-1]<=v), eq=(a,b)=>a.every((v,i)=>v===b[i]);
const prod=a=>a.length?a[0].flatMap(v=>prod(a.slice(1)).map(t=>[v,...t])):[[]];
function det(A){A=A.map(r=>r.slice());let d=1;
 for(let k=0;k<A.length;k++){const a=A[k][k];d*=a;
  for(let i=k+1;i<A.length;i++){const b=A[i][k]/a;for(let j=k+1;j<A.length;j++)A[i][j]-=b*A[k][j];}
 }return d;}


function build(m){
 const edges=[],eMap=new Map,tets=new Map,Ts=[],tmap=new Map,sc=[];
 const sd=(a,b)=>a===b?0:a>b?sd(b,a):a===0?(b<3?x:1):a<3?x-1:2-2*c;
 const all=(n,k)=>k===0?[[]]:n===0?[]:[...all(n-1,k),...all(n-1,k-1).map(a=>[...a,n-1])];
 const ePairs=all(5,2),tTriples=all(5,3),fQuads=all(5,4),bases=[];
 for(let a=0;a<m;a++)for(let b=a;b<m;b++)for(let c=b;c<m;c++)for(let d=c;d<m;d++)bases.push([a,b,c,d]);
 for(const coarse of cells){
  const V=coarse.slice(1),G=V.map(i=>V.map(j=>(sd(0,i)+sd(0,j)-sd(i,j))/2));
  const toB=Y=>[Y[0],Y[1]-Y[0],Y[2]-Y[1],Y[3]-Y[2],m-Y[3]];
  const embed=B=>{const a=Array(7).fill(0);for(let i=0;i<5;i++)a[coarse[i]]=B[i];return a.join(",");};
  const sq=(a,b)=>{const d=sub(a,b).slice(1);return dot(d,G.map(row=>dot(row,d)))/m**2;};
  for(const base of bases)for(const order of permutations){
    const pts=[base];for(const j of order){const q=pts.at(-1).slice();q[j]++;pts.push(q);}
    if(!pts.every(seq))continue;
    const Q=pts.map(toB),V=Q.map(embed);
    const N=Array.from({length:5},()=>Array(5).fill(-1));
    for(const [i,j] of ePairs){
     const k=[V[i],V[j]].sort().join(";");
     if(!eMap.has(k)){eMap.set(k,edges.length);edges.push({id:k,s:sq(Q[i],Q[j]),bd:false});}
     N[i][j]=N[j][i]=eMap.get(k);
    }
    const tris=tTriples.map(f=>{
     const k=f.map(i=>V[i]).sort().join(";");
     if(!tmap.has(k)){tmap.set(k,Ts.length);Ts.push({k,bd:false,e:[N[f[0]][f[1]],N[f[0]][f[2]],N[f[1]][f[2]]]});}
     return {t:tmap.get(k),opp:[0,1,2,3,4].filter(i=>!f.includes(i))};
    });
    sc.push({V,N,tris});
    for(const f of fQuads){
     const F=f.map(i=>V[i]).sort(),k=F.join(";");
     if(!tets.has(k))tets.set(k,{count:0,F});tets.get(k).count++;
    }
  }
 }
 for(const {F,count} of tets.values())if(count===1){
    for(const f of all(4,2))edges[eMap.get(f.map(i=>F[i]).join(";"))].bd=true;
    for(const f of all(4,3))Ts[tmap.get(f.map(i=>F[i]).join(";"))].bd=true;
 }
 const int=edges.map((e,i)=>e.bd?-1:i).filter(i=>i>=0),ei=edges.map(()=>-1);int.forEach((e,j)=>ei[e]=j);
 return {m,edges,Ts,sc,int,ei,y0:int.map(e=>edges[e].s)};
}

function positive(G){
 const L=G.map(r=>r.map(()=>0));let mn=Infinity,mx=0;
 for(let i=0;i<G.length;i++)for(let j=0;j<=i;j++){
  let t=G[i][j];for(let k=0;k<j;k++)t-=L[i][k]*L[j][k];
  if(i===j){if(t<1e-11)return;L[i][j]=Math.sqrt(t);mn=Math.min(mn,t);mx=Math.max(mx,t);}
  else L[i][j]=t/L[j][j];
 }
 return mn/mx;
}
function calc(M,y){
 const s=M.edges.map((e,i)=>M.ei[i]<0?e.s:y[M.ei[i]]);
 if(s.some(x=>!(x>0)))return;
 const a=M.Ts.map(t=>t.bd?pi:2*pi);
 let quality=1;
 for(const {N,tris} of M.sc){
  const e=(i,j)=>i===j?0:s[N[i][j]],G=[1,2,3,4].map(i=>[1,2,3,4].map(j=>(e(0,i)+e(0,j)-e(i,j))/2));
  const q=positive(G);if(!q)return;quality=Math.min(quality,q);
  const D=inv(G),w=D.map(r=>-r.reduce((a,b)=>a+b,0)),W=-w.reduce((a,b)=>a+b,0);
  const ip=(i,j)=>i&&j?D[i-1][j-1]:(i||j)?w[(i||j)-1]:W;
  for(const {t,opp:[i,j]} of tris)a[t]-=Math.acos(clamp(-ip(i,j)/Math.sqrt(ip(i,i)*ip(j,j))));
 }
 const g=y.map(()=>0);let action=0,maxd=0;
 for(let i=0;i<a.length;i++){
  const t=M.Ts[i],d=a[i],[u,v,w]=t.e.map(j=>s[j]),A=.25*Math.sqrt(2*(u*v+u*w+v*w)-u*u-v*v-w*w);
  action+=A*d;if(t.bd)continue;maxd=Math.max(maxd,Math.abs(d));
  for(const [n,ei] of t.e.entries()){const j=M.ei[ei];if(j>=0)g[j]+=d*(u+v+w-2*[u,v,w][n])/(16*A);}
 }
 const norm=Math.sqrt(dot(g,g)),maxg=Math.max(...g.map(Math.abs));
 return {g,norm,maxg,action,quality,maxd};
}

const area=(u,v,w)=>.25*Math.sqrt(2*(u*v+u*w+v*w)-u*u-v*v-w*w);
const support=k=>{
 const a=k.split(";").map(v=>v.split(",").map(Number));
 return a[0].map((_,i)=>i).filter(i=>a.some(v=>v[i]));
};
const ek=(a,b)=>[a,b].sort((x,y)=>x-y).join(",");
function augment(M){
 const re=new Map;
 for(const [i,e] of M.edges.entries()){
  const a=support(e.id);
  if(a.length!==2)continue;
  const k=ek(...a);if(!re.has(k))re.set(k,[]);re.get(k).push(i);
 }
 if([...re.values()].some(l=>l.length!==M.m))throw Error("bad restriction");
 const parents=M.Ts.map(t=>support(t.k)).map(a=>a.length===3?
  [ek(a[0],a[1]),ek(a[0],a[2]),ek(a[1],a[2])]:null);
 if(parents.some(a=>a?.some(k=>!re.has(k))))throw Error("missing coarse edge");
 return {...M,re,parents};
}
function action(M,y,embeddingGradient=false,withDetails=false){
 const s=M.edges.map((e,i)=>M.ei[i]<0?e.s:y[M.ei[i]]);
 if(s.some(x=>!(x>0)))return;
 const a=M.Ts.map(t=>t.bd?pi:2*pi);
 let q=1;
 for(const {N,tris} of M.sc){
  const e=(i,j)=>i===j?0:s[N[i][j]],G=[1,2,3,4].map(i=>[1,2,3,4].map(j=>(e(0,i)+e(0,j)-e(i,j))/2));
  const z=positive(G);if(!z)return;q=Math.min(q,z);
  const D=inv(G),w=D.map(r=>-r.reduce((a,b)=>a+b,0)),W=-w.reduce((a,b)=>a+b,0);
  const ip=(i,j)=>i&&j?D[i-1][j-1]:(i||j)?w[(i||j)-1]:W;
  for(const {t,opp:[i,j]} of tris)a[t]-=Math.acos(clamp(-ip(i,j)/Math.sqrt(ip(i,i)*ip(j,j))));
 }
 const Rc=new Map([...M.re].map(([k,l])=>[k,M.m*l.reduce((s0,i)=>s0+s[i],0)]));
 const gc=y.map(()=>0),g=y.map(()=>0);let total=0,old=0,areaMismatch=0,flatDefect=0,maxDefect=0;
 for(let i=0;i<a.length;i++){
  const t=M.Ts[i],d=a[i],[u,v,w]=t.e.map(j=>s[j]),A=area(u,v,w),F=M.parents[i];
  const U=F?.map(k=>Rc.get(k)),A0=U?area(...U):null,P=F?A0/M.m**2:A;
  old+=d*A;total+=d*P;
  if(withDetails)areaMismatch=Math.max(areaMismatch,Math.abs(P-A));
  if(t.bd)continue;
  if(!F)flatDefect=Math.max(flatDefect,Math.abs(d));else maxDefect=Math.max(maxDefect,Math.abs(d));
  if(embeddingGradient){
   for(const [j,id] of t.e.entries()){
    const k=M.ei[id],p=d*(u+v+w-2*[u,v,w][j])/(16*A);
    if(k>=0){g[k]+=p;if(!F)gc[k]+=p;}
   }
   if(F)for(const [j,key] of F.entries()){
    const z=d*(U[0]+U[1]+U[2]-2*U[j])/(16*A0*M.m);
    for(const id of M.re.get(key)){
     const k=M.ei[id];if(k>=0)gc[k]+=z;
    }
   }
  }
 }
 return {total,old,g,modifiedEmbeddingGradient:gc,areaMismatch,flatDefect,maxDefect,quality:q};
}
const max=a=>Math.max(...a.map(Math.abs)),norm=a=>Math.sqrt(dot(a,a));
function directions(M){
 const candidates=M.y0.map((s,i)=>i).filter(i=>![...M.re.values()].some(es=>es.includes(M.int[i])));
 return [
  M.y0.map((s,i)=>i===candidates[0]?1:0),
  M.y0.map((s,i)=>i===candidates[Math.floor(candidates.length/2)]?1:0),
  M.y0.map((s,i)=>.1*Math.sin(i+1))
 ];
}

function hierarchy(F,M){
 const V=new Map, p=k=>{if(!V.has(k)) V.set(k,k.split(",").map(Number));return V.get(k)};
 const eF=F.edges.map(e=>e.id.split(";").map(p)),tF=F.Ts.map(e=>e.k.split(";").map(p));
 const eMid=new Map(M.edges.map((e,i)=>[e.id,i])),tMid=new Map(M.Ts.map((e,i)=>[e.k,i]));
 const re=M.edges.map(()=>new Set),pa=F.Ts.map(()=>null),n=F.m/M.m;
 for(const {V:v} of M.sc){
  const X=v.map(p), supp=[0,1,2,3,4,5,6].filter(j=>X.some(x=>x[j]));
  if(supp.length!==5) throw Error("bad coarse cell");
  const D=inv(supp.map(j=>X.map(x=>x[j]))), w=new Map;
  const lim=supp.map(j=>[Math.min(...X.map(x=>x[j]))*n,Math.max(...X.map(x=>x[j]))*n]);
  function mask(Y){if(w.has(Y))return w.get(Y);
   let ans=-1;
   if(!Y.some((y,j)=>y>0&&!supp.includes(j))&&supp.every((j,k)=>Y[j]>=lim[k][0]&&Y[j]<=lim[k][1])){
    const B=D.map(row=>row.reduce((s,b,k)=>s+b*Y[supp[k]],0));
    if(B.every(b=>b>=-1e-9))ans=B.reduce((s,b,i)=>b>1e-9?s|(1<<i):s,0);
   }
   w.set(Y,ans);return ans;
  }
  const ps=[[],...Array.from({length:31},(_,k)=>v.filter((_,j)=>(k+1)>>j&1))];
  const ii=ps.map(a=>a.length===2?eMid.get(a.sort().join(";")):null),
        tt=ps.map(a=>a.length===3?tMid.get(a.sort().join(";")):null);
  eF.forEach(([a,b],i)=>{const k=mask(a)|mask(b);if(k>=0&&ii[k]!=null)re[ii[k]].add(i);});
  tF.forEach(([a,b,c],i)=>{const k=mask(a)|mask(b)|mask(c);if(k>=0&&tt[k]!=null){if(pa[i]!==null&&pa[i]!==tt[k])throw Error("ambiguous face");pa[i]=tt[k];}});
 }
 if(re.some(r=>r.size!==n))throw Error("bad edge restrictions "+JSON.stringify(re.map(r=>r.size)));
 const reA=re.map(r=>[...r]);
 for(const [k,ids] of F.re){ const direct=new Set(ids), composed=new Set(M.re.get(k).flatMap(i=>reA[i]));if(direct.size!==composed.size||ids.some(i=>!composed.has(i)))throw Error("composition");}
 const counts=M.Ts.map(()=>0);pa.forEach(i=>{if(i!==null)counts[i]++});
 if(counts.some(x=>x!==n*n))throw Error("bad restricted areas "+JSON.stringify(counts));
 const route=pa.map((j,i)=>j===null?null:M.parents[j]?{coarse:M.parents[j],d:F.m**2}:{mid:M.Ts[j].e,d:n**2});
 if(route.some((t,i)=>!!t?.coarse!==!!F.parents[i]))throw Error("hierarchy must share every old coarse hinge");
 return {re:reA,route,n,pa,counts};
}
function runAction(M,y,paths,keep=false){
 const s=M.edges.map((e,i)=>M.ei[i]<0?e.s:y[M.ei[i]]);
 const a=M.Ts.map(t=>t.bd?pi:2*pi);
 for(const {N,tris} of M.sc){
  const e=(i,j)=>i===j?0:s[N[i][j]],G=[1,2,3,4].map(i=>[1,2,3,4].map(j=>(e(0,i)+e(0,j)-e(i,j))/2));
  if(!positive(G))throw Error("nonpositive metric");
  const D=inv(G),w=D.map(r=>-r.reduce((a,b)=>a+b,0)),W=-w.reduce((a,b)=>a+b,0);
  const ip=(i,j)=>i&&j?D[i-1][j-1]:(i||j)?w[(i||j)-1]:W;
  for(const {t,opp:[i,j]} of tris)a[t]-=Math.acos(clamp(-ip(i,j)/Math.sqrt(ip(i,i)*ip(j,j))));
 }
 const Rc=new Map([...M.re].map(([k,l])=>[k,M.m*l.reduce((s0,i)=>s0+s[i],0)]));
 const Rm=paths.map(({re,n})=>re.map(l=>n*l.reduce((sum,i)=>sum+s[i],0)));
 const total=[0,0,0],diff=[0,0],areaErr=[0,0],gmax=[0,0],defMax=[0,0];
 for(let i=0;i<a.length;i++){
  const A=area(...M.Ts[i].e.map(j=>s[j])),F=M.parents[i],d=a[i];
  const val=F?area(...F.map(k=>Rc.get(k)))/M.m**2:A;
  total[0]+=d*val;
  paths.forEach(({route},j)=>{
   const t=route[i];const v=t?.mid?area(...t.mid.map(k=>Rm[j][k]))/t.d:val;
   const delta=v-val;
   total[j+1]+=d*v;diff[j]+=d*delta;areaErr[j]=Math.max(areaErr[j],Math.abs(v-A));
   if(t?.mid&&!M.Ts[i].bd)defMax[j]=Math.max(defMax[j],Math.abs(d));
  });
 }
 return {total,diff,areaErr,defMax,...(keep?{a}:{})};
}

function deficitDerivative(F,tangent){
 const result=F.Ts.map(()=>0);
 for(const {N,tris} of F.sc){
  const g=(i,j)=>i===j?0:tangent[F.ei[N[i][j]]]||0;
  const DG=[1,2,3,4].map(i=>[1,2,3,4].map(j=>(g(0,i)+g(0,j)-g(i,j))/2));
  if(!DG.some(r=>r.some(x=>x!==0)))continue;
  const s=(i,j)=>i===j?0:F.edges[N[i][j]].s;
  const G=[1,2,3,4].map(i=>[1,2,3,4].map(j=>(s(0,i)+s(0,j)-s(i,j))/2));
  const D=inv(G),D1=D.map(u=>D.map(v=>-dot(u,DG.map(r=>dot(r,v)))));
  function full(M){
   const p=M.map(r=>-r.reduce((a,b)=>a+b,0));const q=-p.reduce((a,b)=>a+b,0);
   return [[q,...p],...M.map((r,i)=>[p[i],...r])];
  }
  const B=full(D),B1=full(D1);
  for(const {t,opp:[i,j]} of tris){
   const k=Math.sqrt(B[i][i]*B[j][j]),c=-B[i][j]/k;
   result[t]+=(-B1[i][j]/k-c*(B1[i][i]/B[i][i]+B1[j][j]/B[j][j])/2)/Math.sqrt(1-c*c);
  }
 }
 return result;
}
function exactDifference(F,M,H,tangent){
 const S=F.edges.map(e=>e.s),d=F.edges.map((_,i)=>tangent[F.ei[i]]||0);
 const R=H.re.map(l=>H.n*l.reduce((sum,k)=>sum+S[k],0)), R1=H.re.map(l=>H.n*l.reduce((sum,k)=>sum+d[k],0));
 const A1=(E,s,v)=>{const K=E.map(j=>s[j]), A=area(...K);return E.reduce((s,k,j)=>s+(K[0]+K[1]+K[2]-2*K[j])*v[k],0)/(16*A)};
 const D=deficitDerivative(F,tangent);
 let Hdiff=0;for(const [i,t] of H.route.entries())if(t?.mid&&!F.Ts[i].bd)
  Hdiff+=2*D[i]*(A1(t.mid,R,R1)/t.d-A1(F.Ts[i].e,S,d));
 return Hdiff;
}
function probeDeficitGradient(F,t){const set=new Set;
 for(const {N,tris} of F.sc)if(tris.some(z=>z.t===t))for(const e of N.flat()){const i=F.ei[e];if(i>=0)set.add(i);}
 const v=F.int.map(()=>0),e=v.slice();
 for(const i of set){e[i]=1;v[i]=deficitDerivative(F,e)[t];e[i]=0;}
 return v;
}
function main(){
 const F=augment(build(6)), mids=[2,3].map(m=>augment(build(m))), paths=mids.map(M=>hierarchy(F,M));
 const base=runAction(F,F.y0,paths,true);
 const byCoarse=new Set([...F.re.values()].flat());
 const inPath=paths.map(p=>new Set(p.re.flat()));
 const select=F.int.map((e,i)=>i).filter(i=>{const e=F.int[i];return inPath[0].has(e)&&!inPath[1].has(e)&&!byCoarse.has(e);});
 const other=F.int.map((e,i)=>i).filter(i=>{const e=F.int[i];return inPath[1].has(e)&&!inPath[0].has(e)&&!byCoarse.has(e);});
 function evalProbe(i,h){
  const p=F.y0.slice(),q=p.slice();p[i]+=h;q[i]-=h;
  const U=runAction(F,p,paths,true), L=runAction(F,q,paths,true);
  const I=F.Ts.map((t,j)=>j).filter(j=>!F.Ts[j].bd&&!F.parents[j]);
  const t=I.reduce((a,j)=>Math.abs(U.a[j]-L.a[j])>Math.abs(U.a[a]-L.a[a])?j:a,I[0]);
  return {h,i,edge:F.edges[F.int[i]].id,
   curvatureHinge:F.Ts[t].k,curvatureDerivative:(U.a[t]-L.a[t])/(2*h),
   grad:U.total.map((u,k)=>(u-L.total[k])/(2*h)),
   H:U.total.map((u,k)=>(u+L.total[k]-2*base.total[k])/h**2),
   DH:U.diff.map((u,k)=>(u+L.diff[k]-2*base.diff[k])/h**2)};
 }
 console.log(JSON.stringify({cells:F.sc.length,interior:F.int.length,middle:mids.map(m=>m.sc.length),flatNewFaceDefects:base.defMax,total:base.total,diff:base.diff,maxProxyAreaMismatch:base.areaErr,routeFaceCounts:paths.map(p=>p.route.filter(t=>t?.mid).length),pureVerticalCounts:[select.length,other.length]},null,2));

 for(const i of [select[0],select[Math.floor(select.length/3)],other[0],other[Math.floor(other.length/3)]]){
  const v=F.int.map((_,j)=>+(i===j)),D=deficitDerivative(F,v);
  const exactDiff=paths.map((p,j)=>exactDifference(F,mids[j],p,v));
  let t=F.Ts.map((_,k)=>k).filter(k=>!F.Ts[k].bd&&!F.parents[k]).reduce((a,k)=>Math.abs(D[k])>Math.abs(D[a])?k:a,0);
  if(F.Ts[t].bd||F.parents[t])throw Error('bad curvature probe');
  const z=probeDeficitGradient(F,t),sz=norm(z),j=z.map(x=>x/sz);
  const curvatureSourceQuadratic=paths.map((p,k)=>exactDifference(F,mids[k],p,j));
  const checks=[.0001,.00005,.000025].map(h=>evalProbe(i,h));
  if(checks[2].DH.some((d,k)=>Math.abs(d-exactDiff[k])>0.01))throw Error("Hessian check failed");
  console.log(JSON.stringify({i,curvatureHinge:F.Ts[t].k,exactCurvatureDerivative:D[t],curvatureGradientNorm:sz,analyticHessianDifference:exactDiff,curvatureSourceQuadratic,checks}));
 }

}
main();
