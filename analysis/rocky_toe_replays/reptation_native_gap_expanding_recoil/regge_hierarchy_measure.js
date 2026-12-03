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
function newMatrix(n){return Array.from({length:n},()=>new Map);}
function addTo(row,i,value){if(value!==0)row.set(i,(row.get(i)||0)+value);}
function rank1(H,u,v,z){if(z!==0)for(const [i,a] of u)for(const [j,b] of v)addTo(H[i],j,z*a*b);}
function areaJets(E,S,MapEdge,fn){
 const a=E.map(i=>S[i]),A=area(...a),D=a.map(v=>(a[0]+a[1]+a[2]-2*v)/(16*A)),g=new Map;
 for(let r=0;r<3;r++)for(const [i,v] of MapEdge(E[r]))addTo(g,i,D[r]*v);
 return {g,second(H,coefficient){
   if(coefficient===0)return;
   for(let r=0;r<3;r++)for(let c=0;c<3;c++){
    const h=(1-2*(r===c))/(16*A)-D[r]*D[c]/A;
    for(const [i,v] of MapEdge(E[r]))for(const [j,w] of MapEdge(E[c]))addTo(H[i],j,coefficient*h*v*w);
   }
 }};
}
function deficitJets(M){
 const result=M.Ts.map(()=>new Map);
 for(const {N,tris} of M.sc){
  const G=[1,2,3,4].map(i=>[1,2,3,4].map(j=>(M.edges[N[0][i]].s+M.edges[N[0][j]].s-(i===j?0:M.edges[N[i][j]].s))/2));
  function full(D){
   const p=D.map(r=>-r.reduce((a,b)=>a+b,0)); const q=-p.reduce((a,b)=>a+b,0);
   return [[q,...p],...D.map((r,i)=>[p[i],...r])];
  }
  const D=inv(G),B=full(D);
  const data=tris.map(({t,opp:[i,j]})=>{
    const k=Math.sqrt(B[i][i]*B[j][j]),c=-B[i][j]/k;
    return {t,i,j,k,c,w:1/Math.sqrt(1-c*c)};
  });
  for(let p=0;p<5;p++)for(let q=p+1;q<5;q++){
   const I=M.ei[N[p][q]];if(I<0)continue;
   const b=(i,j)=>(B[i][p]*B[j][q]+B[i][q]*B[j][p])/2;
   for(const {t,i,j,k,c,w} of data)if(!M.Ts[t].bd)addTo(result[t],I,w*(-b(i,j)/k-c*(b(i,i)/B[i][i]+b(j,j)/B[j][j])/2));
  }
 }
 return result;
}
function assemble(F,M,H,path,jets,base){
 const S=F.edges.map(e=>e.s),toFine=e=>F.ei[e]<0?[]:[[F.ei[e],1]];
 const ckeys=[...F.re.keys()],indices=new Map(ckeys.map((k,i)=>[k,i]));
 const R=ckeys.map(k=>F.m*F.re.get(k).reduce((z,e)=>z+S[e],0));
 const Rc=e=>F.re.get(ckeys[e]).filter(j=>F.ei[j]>=0).map(j=>[F.ei[j],F.m]);
 const fixed=path?path.re.map(es=>path.n*es.reduce((z,e)=>z+S[e],0)):null;
 const Rm=path?(e=>path.re[e].filter(j=>F.ei[j]>=0).map(j=>[F.ei[j],path.n])):null;
 for(const [i,t] of F.Ts.entries()){
   if(t.bd)continue;
   const da=jets[i], d=base.a[i];
   const a=areaJets(t.e,S,toFine);
   let p=a, fraction=1; const c=F.parents[i];
   if(c){p=areaJets(c.map(k=>indices.get(k)),R,Rc);fraction=1/F.m**2;}
   else if(path?.route[i]?.mid){const P=path.route[i];p=areaJets(P.mid,fixed,Rm);fraction=1/P.d;}
   p.second(H,d*fraction);
   // Hessian of sum(delta * bare), plus delta*(proxy-bare) correction.
   // Bare Jacobian is g_A outer g_delta; symmetrize for roundoff.
   rank1(H,a.g,da,-0.5);rank1(H,da,a.g,-0.5);
   rank1(H,p.g,da,fraction);rank1(H,da,p.g,fraction);
 }
 return H;
}
function rowBounds(H){let G=Infinity,U=0,asym=0,nnz=0;
 for(let i=0;i<H.length;i++){const d=H[i].get(i)||0;let o=0;for(const [j,a] of H[i]){nnz++;if(j!==i)o+=Math.abs(a);asym=Math.max(asym,Math.abs(a-(H[j].get(i)||0)));}G=Math.min(G,d-o);U=Math.max(U,Math.abs(d)+o);}
 return {G,U,asym,nnz};
}
function multiply(H,v){return H.map(r=>{let z=0;for(const [j,a] of r)z+=a*v[j];return z;});}
function projectMaker(F){
 const coarse=[...F.re.values()].map(es=>es.map(e=>F.ei[e]).filter(i=>i>=0)).filter(es=>es.length);
 if(new Set(coarse.flat()).size!==coarse.flat().length)throw Error("nonorthogonal rows");
 return {P(v){const u=v.slice();for(const es of coarse){const z=es.reduce((s,i)=>s+v[i],0)/es.length;for(const i of es)u[i]-=z;}return u;},coarse};
}
function cg(A,b,tolerance=1e-14,maxIter=250){
 const x=b.map(()=>0),r=b.slice();let p=r.slice(),rr=dot(r,r),k=0;
 for(;k<maxIter&&Math.sqrt(rr)>tolerance;k++){
  const Ap=A(p); const d=dot(p,Ap);if(d<=0)throw Error("CG non-SPD");
  const a=rr/d; for(let i=0;i<x.length;i++){x[i]+=a*p[i];r[i]-=a*Ap[i];}
  const rn=dot(r,r),ratio=rn/rr;
  for(let i=0;i<x.length;i++)p[i]=r[i]+ratio*p[i];rr=rn;
 }
 const check=norm(sub(b,A(x)));
 return {x,k,check};
}
function reportGaussian(){
 const F=augment(build(6)), M=[2,3].map(m=>augment(build(m))), paths=M.map(m=>hierarchy(F,m));
 const base=runAction(F,F.y0,paths,true),jets=deficitJets(F);
 const e=17, oldHinge="0,0,0,0,0,3,3;0,0,0,0,1,2,3;1,0,0,0,0,3,2",t=F.Ts.findIndex(x=>x.k===oldHinge);
 const {P,coarse}=projectMaker(F),z=F.int.map((_,i)=>jets[t].get(i)||0);
 const zP=P(z),zn=norm(zP),j=zP.map(y=>y/zn);
 const H=[null,...paths].map((path,i)=>assemble(F,M[i-1],newMatrix(F.int.length),path,jets,base));
 const checks=H.map(h=>rowBounds(h)),curvature=H.map(h=>dot(j,multiply(h,j)));
 const lambda=Math.ceil(-Math.min(...checks.map(x=>x.G)))+100;
 const dirH=H.map(h=>h[e].get(e));
 for(let i=0;i<3;i++)if(checks[i].asym>1e-8)throw Error("nonsymmetry");
 if(Math.abs(dirH[1]-dirH[0]-200.53169610992867)>1e-8)throw Error("wrong derivative");
 if(Math.abs(jets[t].get(e)-266.2739143887379)>1e-8)throw Error("deficit derivative");
 if(Math.max(...coarse.map(es=>Math.abs(es.reduce((z,i)=>z+j[i],0))))>1e-13)throw Error("source not vertical");
 console.log(JSON.stringify({n:F.int.length,coarse:coarse.map(es=>es.length),normalization:zn,edgeHessian:dirH,rowBounds:checks,curvature,lambda},null,2));
 for(const l of [lambda,2*lambda,4*lambda]){
  const row=H.map((h,a)=>{
   const A=v=>{const hP=P(multiply(h,P(v)));return hP.map((u,k)=>u+l*v[k]);};
   const {x,k,check}=cg(A,j);
   const variance=dot(j,x),error=check/(l+checks[a].G),f=1/variance;
   return {variance,error,retainedEffectiveStiffness:f,stiffnessError:error/(variance*(variance-error)),iterations:k,residual:check};
  });
  console.log(JSON.stringify({lambda:l,row,scaledDirectDifferences:row.slice(1).map(a=>(a.variance-row[0].variance)*l*l)}));
 }
}

function localityWitness(){
 const F=augment(build(6)),M=[2,3].map(m=>augment(build(m))),paths=M.map(m=>hierarchy(F,m));
 const base=runAction(F,F.y0,paths,true),jets=deficitJets(F),{P,coarse}=projectMaker(F),blocked=new Set(coarse.flat());
 const noStar=F.int.map(()=>new Set),starEdges=F.Ts.map(()=>new Set),edgesInSimplex=F.int.map(()=>new Set);
 for(const {N,tris} of F.sc){
  const es=[...new Set(N.flat().map(e=>F.ei[e]).filter(i=>i>=0))];
  for(const i of es)for(const j of es)edgesInSimplex[i].add(j);
  for(const {t} of tris)for(const i of es)starEdges[t].add(i);
 }
 for (const es of starEdges) for(const i of es)for(const j of es)noStar[i].add(j);
 const H=[null,...paths].map((path,i)=>assemble(F,M[i-1],newMatrix(F.int.length),path,jets,base));
 const csr=H.map(rowBounds), lambda=Math.ceil(-Math.min(...csr.map(x=>x.G)))+100;
 const diff=(H,G,i,j)=>(H[i].get(j)||0)-(G[i].get(j)||0);
 const get=(i,j)=>H.map(h=>h[i].get(j)||0);
 const dist=(i,j)=>{
  const seen=new Set([i]);let f=[i],d=0;
  while(f.length){if(f.includes(j))return d;f=[...new Set(f.flatMap(k=>[...edgesInSimplex[k]].filter(k=>!seen.has(k))))];for(const k of f)seen.add(k);d++;}
  return Infinity;
 };
 const witnesses=[];
 for(let a=0;a<2;a++){
  let w={v:0};
  for(const [i,row] of H[a+1].entries()){
   if(blocked.has(i))continue;
   for(const [j,q] of row){
    if(i>=j||blocked.has(j)||noStar[i].has(j))continue;
    const v=diff(H[a+1],H[0],i,j);
    if(Math.abs(v)>Math.abs(w.v))w={i,j,v};
   }
  }
  if(Math.abs(w.v)<1)throw Error("no nonlocal pair");
  let {i,j}=w;
  witnesses.push({route:a+1,...w,distance:dist(i,j),rawHessians:get(i,j),edges:[F.edges[F.int[i]].id,F.edges[F.int[j]].id],sources:[i,j]});
 }
 function mixed(i,j,H,bound){
  const s=F.int.map((_,k)=>+(k===j));const A=v=>{const h=P(multiply(H,P(v)));return h.map((u,k)=>u+lambda*v[k]);};
  const {x,check}=cg(A,s);
  return {value:x[i],absoluteNumericalSolveError:check/(lambda+bound.G)};
 }
 for(const w of witnesses)w.mixedCovariance=H.map((h,k)=>mixed(w.i,w.j,h,csr[k]));
 console.log(JSON.stringify({lambda,n:F.int.length,witnesses},null,2));
 // Holdout: move the same interior coarse squared edge; preserve geometry on its exact prolonged embedding.
 const baseLengths=F.edges.map(e=>e.s), dS=F.edges.map(e=>{
   const [a,b]=e.id.split(";").map(k=>k.split(",").map(Number));
   const d=-(a[0]-b[0])*(a[1]-b[1])/F.m**2;
   if(e.bd&&d!==0)throw Error("moves boundary");return d;
 });
 const rows=[];
 for(const offset of [-.01,.01]){
  for(const [k,e] of F.edges.entries())e.s=baseLengths[k]+offset*dS[k];
  const B=runAction(F,F.int.map(k=>F.edges[k].s),paths,true),J=deficitJets(F);
  const Z=[null,...paths].map((path,i)=>assemble(F,M[i-1],newMatrix(F.int.length),path,J,B));
  rows.push({offset,witnesses:witnesses.map(w=>({i:w.i,j:w.j,entries:Z.map(h=>h[w.i].get(w.j)||0),intH:[...F.int].length}))});
 }
 console.log(JSON.stringify(rows,null,2));
}
localityWitness();
