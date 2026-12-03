// Node.js standalone. Euclidean dual-face torsion and fixed-boundary curved Regge refinement.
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
const rows=[2,3].map(m=>{
 const M=augment(build(m)),base=action(M,M.y0,true,true),g=base.g,gc=base.modifiedEmbeddingGradient;
 const dir=[...directions(M),g.map(v=>v/norm(g))];
 const probe=dir.map(v=>{
   const h=1e-5,p=action(M,M.y0.map((x,i)=>x+h*v[i])),q=action(M,M.y0.map((x,i)=>x-h*v[i]));
   return {bareDerivative:(p.old-q.old)/(2*h),modifiedDerivative:(p.total-q.total)/(2*h),predictBare:dot(g,v),
     modifiedDirectionalHessian:(p.total+q.total-2*base.total)/h**2};
 });
 if(!(base.areaMismatch<1e-12&&Math.abs(base.total-base.old)<1e-10&&max(gc)<2e-11&&max(g)>1
    &&max(probe.map(p=>p.modifiedDerivative))<2e-6))throw Error(JSON.stringify({base,probe}));
 return {m,cells:M.sc.length,interior:M.int.length,coarseEdges:M.re.size,action:base.total,geomAreaError:base.areaMismatch,
   flatHingeDefect:base.flatDefect,curvedMax:base.maxDefect,bareGmax:max(g),modifiedGmax:max(gc),probe};
});
console.log(JSON.stringify(rows,null,2));
