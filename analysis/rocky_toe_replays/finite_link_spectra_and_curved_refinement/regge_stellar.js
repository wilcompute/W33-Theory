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
const addStep=(y,z,h)=>y.map((x,i)=>x+h*z[i]);
function linear(A,b){
 let B=A.map((r,i)=>[...r,b[i]]);
 for(let i=0;i<B.length;i++){
  let k=i;for(let j=i+1;j<B.length;j++)if(Math.abs(B[j][i])>Math.abs(B[k][i]))k=j;
  [B[k],B[i]]=[B[i],B[k]];if(Math.abs(B[i][i])<1e-16)return;
  for(let j=i+1;j<B.length;j++){const r=B[j][i]/B[i][i];for(let l=i+1;l<=B.length;l++)B[j][l]-=r*B[i][l];}
 }
 const v=b.map(()=>0);
 for(let i=B.length-1;i>=0;i--){let t=B[i].at(-1);for(let j=i+1;j<B.length;j++)t-=B[i][j]*v[j];v[i]=t/B[i][i];}
 return v;
}
function Hess(M,y,last){
 const cols=y.map((v,i)=>{
   let h=1e-7*Math.max(.1,Math.abs(v)),sp,sm;
   for(let j=0;j<12;j++){const p=y.slice(),q=y.slice();p[i]+=h;q[i]-=h;sp=calc(M,p);sm=calc(M,q);if(sp&&sm)break;h/=4;}
   if(!(sp&&sm))throw Error("small Hessian step failed");
   return sp.g.map((x,i)=>(x-sm.g[i])/(2*h));
 });
 return cols.map((r,i)=>r.map((x,j)=>(x+cols[j][i])/2));
}
function solve(M,y,iter=60){
 let records=[];
 for(let k=0;k<iter;k++){
  const v=calc(M,y);records.push({k,norm:v.norm,maxg:v.maxg,q:v.quality,action:v.action});
  if(v.maxg<1e-9)break;
  const H=Hess(M,y,v),z=linear(H,v.g.map(x=>-x));
  let best;
  if(z)for(let h=1;h>=1e-7;h/=2){
   const Y=addStep(y,z,h),r=calc(M,Y);if(r&&r.norm<v.norm*(1-1e-5*h)){best=Y;break;}
  }
  if(!best){
   const hg=H.map(row=>-dot(row,v.g)),hh=H.map(row=>H.map(w=>dot(row,w)));
   for(let mu=1e-10;mu<=1e9&&!best;mu*=10){
    const w=linear(hh.map((r,i)=>r.map((x,j)=>x+(i===j?mu:0))),hg);
    if(w)for(let h=1;h>=1e-6;h/=2){const Y=addStep(y,w,h),u=calc(M,Y);if(u&&u.norm<v.norm*(1-1e-5*h)){best=Y;break;}}
   }
  }
  if(!best)break;y=best;
 }
 return {result:calc(M,y),records,y};
}

function stellar(){
 const edges=[],eMap=new Map,tets=new Map,Ts=[],tmap=new Map,sc=[],nullVectors=[];
 const sd=(i,j)=>i===j?0:i>j?sd(j,i):i===0?(j<3?x:1):i<3?x-1:2-2*c;
 const edge=(a,b,s)=>{
  const k=[a,b].sort().join(";");if(!eMap.has(k)){eMap.set(k,edges.length);edges.push({id:k,s,bd:false});}
  return eMap.get(k);
 };
 for(const [idx,coarse] of cells.entries()){
  const r=coarse.slice(1),G=r.map(i=>r.map(j=>(sd(0,i)+sd(0,j)-sd(i,j))/2));
  const coord=Array.from({length:5},(_,i)=>r.map((_,k)=>+(i===k+1)));
  coord.push(r.map(()=>.2));
  const ids=coarse.map(String).concat("P"+idx);
  const norm=(u,v)=>dot(sub(u,v),G.map(a=>dot(a,sub(u,v))));
  const pe=coord.slice(0,5).map((v,i)=>edge(ids[5],ids[i],norm(coord[5],v)));
  nullVectors.push(...r.map((_,j)=>pe.map((ei,i)=>[ei,2*dot(G[j],sub(coord[5],coord[i]))])));
  for(let omit=0;omit<5;omit++){
   const f=[0,1,2,3,4,5].filter(i=>i!==omit),V=f.map(i=>ids[i]),N=f.map(()=>f.map(()=>-1));
   for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)N[i][j]=N[j][i]=edge(V[i],V[j],norm(coord[f[i]],coord[f[j]]));
   const tris=[];
   for(let i=0;i<5;i++){
    const F=V.filter((_,j)=>i!==j).sort(),k=F.join(";");
    if(!tets.has(k))tets.set(k,{count:0,F});tets.get(k).count++;
    for(let j=i+1;j<5;j++){
     const l=[0,1,2,3,4].filter(v=>v!==i&&v!==j),k=l.map(z=>V[z]).sort().join(";");
     if(!tmap.has(k)){
      tmap.set(k,Ts.length);Ts.push({k,bd:false,e:[N[l[0]][l[1]],N[l[0]][l[2]],N[l[1]][l[2]]]});
     }
     tris.push({t:tmap.get(k),opp:[i,j]});
    }
   }
   sc.push({N,V,tris});
  }
 }
 for(const {count,F} of tets.values())if(count===1){
  for(let i=0;i<F.length;i++)for(let j=i+1;j<F.length;j++)edges[eMap.get([F[i],F[j]].join(";"))].bd=true;
  for(let i=0;i<F.length;i++)Ts[tmap.get(F.filter((_,j)=>j!==i).join(";"))].bd=true;
 }
 const int=edges.map((e,i)=>e.bd?-1:i).filter(i=>i>=0),ei=edges.map((_,i)=>int.indexOf(i));
 const y0=int.map(e=>edges[e].s);
 const kernel=nullVectors.map(a=>{const v=y0.map(()=>0);for(const [j,x] of a)v[ei[j]]=x;return v;});
 return {edges,Ts,sc,int,ei,y0,kernel};
}
function jacobi(A){
 A=A.map(r=>r.slice());const n=A.length;
 for(let t=0;t<160*n*n;t++){
  let p=0,q=1;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>Math.abs(A[p][q])){p=i;q=j;}
  if(Math.abs(A[p][q])<1e-11)break;
  const angle=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),s=Math.sin(angle),c=Math.cos(angle);
  const a=A[p][p],b=A[q][q],z=A[p][q];
  A[p][p]=c*c*a+s*s*b-2*s*c*z;A[q][q]=s*s*a+c*c*b+2*s*c*z;A[p][q]=A[q][p]=0;
  for(let i=0;i<n;i++)if(i!==p&&i!==q){
   const a=A[p][i],b=A[q][i];A[p][i]=A[i][p]=c*a-s*b;A[q][i]=A[i][q]=s*a+c*b;
  }
 }
 return A.map((row,i)=>row[i]).sort((a,b)=>a-b);
}
const coarse=build(1),fine=stellar(),e=calc(fine,fine.y0),H=Hess(fine,fine.y0,e),spec=jacobi(H);
const relNull=Math.max(...fine.kernel.map(v=>Math.max(...H.map(row=>Math.abs(dot(row,v))))/Math.sqrt(dot(v,v))));
const nulls=spec.filter(x=>Math.abs(x)<1e-5),active=spec.filter(x=>Math.abs(x)>=1e-5);
if(!(e.maxg<2e-10&&Math.abs(calc(coarse,coarse.y0).action-e.action)<1e-10&&nulls.length===32&&relNull<1e-5))throw Error("stellar benchmark");
console.log(JSON.stringify({cells:fine.sc.length,interiorVariables:fine.int.length,action:e.action,maxg:e.maxg,minQuality:e.quality,
  generatedNulls:fine.kernel.length,numericalNullcount:nulls.length,numericalNullMax:Math.max(...nulls.map(Math.abs)),relNull,activeSpectrum:active}));

