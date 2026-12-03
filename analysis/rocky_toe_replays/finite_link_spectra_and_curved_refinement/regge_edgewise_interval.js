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

{
// Node.js dependency-free IEEE-outward interval certificate for vacuum branch.
const bytes=new DataView(new ArrayBuffer(8));
function next(a,n){if(!Number.isFinite(a))throw Error("infinite");if(a===0)return n*Number.MIN_VALUE;bytes.setFloat64(0,a);const z=bytes.getBigUint64(0);bytes.setBigUint64(0,z+BigInt((a>0?1:-1)*n));return bytes.getFloat64(0);}
const I=x=>[x,x], out=(a,b)=>[next(a,-1),next(b,1)],add=([a,b],[c,d])=>out(a+c,b+d),neg=([a,b])=>[-b,-a],sub=(a,b)=>add(a,neg(b));
function mul([a,b],[c,d]){const x=[a*c,a*d,b*c,b*d];return out(Math.min(...x),Math.max(...x));}
function div(a,[c,d]){if(c<=0&&d>=0)throw Error("zero denominator");return mul(a,out(1/d,1/c));}
const S=(a,x)=>mul(I(a),x), total=xs=>xs.reduce(add,I(0));
const sq=x=>mul(x,x),pi=[3.141592653589793,3.1415926535897936],one=I(1),zero=I(0),c=div(I(-2),I(5));
function rt([a,b]){
 if(a<0)throw Error("negative sqrt");
 let l=next(Math.sqrt(a),-1),u=next(Math.sqrt(b),1);
 while(sq(I(l))[1]>a)l=next(l,-1);
 while(sq(I(u))[0]<b)u=next(u,1);
 return [l,u];
}
function atanPoint(p){
 if(p<0)return neg(atanPoint(-p));
 if(p>1)return sub(S(.5,pi),atan(div(one,I(p))));
 if(p>.4143)return add(S(.25,pi),atan(div(sub(I(p),one),add(I(p),one))));
 const q=I(p);let a=q,z=zero;
 for(let k=0;k<40;k++){
  z=add(z,div(a,I(2*k+1)));a=neg(mul(a,sq(q)));
 }
 return add(z,[-1e-30,1e-30]);
}
function atan([a,b]){return [atanPoint(a)[0],atanPoint(b)[1]]}
function acos(z){return sub(S(.5,pi),atan(div(z,rt(sub(one,sq(z))))));}
function ivInv(Q){
 const n=Q.length,K=Q.map((a,i)=>[...a,...a.map((_,j)=>I(+(i===j)))]);
 for(let i=0;i<n;i++){
  const x=K[i][i];K[i]=K[i].map(z=>div(z,x));
  for(let j=0;j<n;j++)if(i!==j){const b=K[j][i];K[j]=K[j].map((z,k)=>sub(z,mul(b,K[i][k])));}
 }
 return K.map(r=>r.slice(n));
}
function station(x){
 const ss=sub(x,I(15)),R=add(div(I(15),I(7)),div(I(25),ss)),O=add(div(I(10),I(7)),div(I(25),ss));
 const da=sub(S(2,pi),S(3,acos(neg(div(O,R))))),db=sub(S(2,pi),S(4,acos(div(I(5),rt(mul(ss,R))))));
 const g=add(S(.5,mul(da,rt(sub(x,one)))),div(S(.75,mul(db,sub(one,c))),rt(sub(one,sq(c)))));
 return {da,db,g};
}
const xx=[28.056287970,28.056287975];
const gl=station(I(xx[0])).g,gh=station(I(xx[1])).g;
if(!(gl[0]>0&&gh[1]<0))throw Error(JSON.stringify({gl,gh}));
console.log(JSON.stringify({stationaryRootBracket:xx,leftG:gl,rightG:gh,rootDeficits:station(xx)},null,2));



const M=build(2), num=calc(M,M.y0), choose=num.g.reduce((a,v,i)=>Math.abs(v)>Math.abs(num.g[a])?i:a,0),eid=M.int[choose];
function exclude(rel){
 const coarse=(i,j)=>i===j?zero:i>j?coarse(j,i):i===0?(j<3?xx:one):i<3?sub(xx,one):S(2,sub(one,c));
 const es=M.edges.map(({id,bd})=>{
  const [a,b]=id.split(";").map(k=>k.split(",").map(Number)),w=a.map((x,i)=>(x-b[i])/2);
  let S0=zero;
  for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)if(w[i]&&w[j])S0=sub(S0,S(w[i]*w[j],coarse(i,j)));
  return bd?S0:mul(S0,out(1-rel,1+rel));
 });
 const T=M.Ts.map((x,i)=>!x.bd&&x.e.includes(eid)?i:-1).filter(i=>i>=0);
 const da=new Map(T.map(t=>[t,S(2,pi)]));
 for(const {N,tris} of M.sc){
  const C=tris.filter(({t})=>da.has(t));if(!C.length)continue;
  const q=(i,j)=>i===j?zero:es[N[i][j]];
  for(const {t,opp:[i,j]} of C){
   const face=[0,1,2,3,4].filter(n=>n!==i&&n!==j),[a,b,c]=face;
   const p=(i,j)=>S(.5,sub(add(q(a,i),q(a,j)),q(i,j))),A=p(b,b),B=p(b,c),D=p(c,c),
        det=sub(mul(A,D),sq(B));
   const ip=(i,j)=>{
    const u=p(i,b),v=p(i,c),r=p(j,b),s=p(j,c);
    return sub(p(i,j),div(sub(add(mul(D,mul(u,r)),mul(A,mul(v,s))),mul(B,add(mul(u,s),mul(v,r)))),det));
   };
   const X=ip(i,i),Y=ip(j,j),Z=ip(i,j), th=acos(div(Z,rt(mul(X,Y))));
   da.set(t,sub(da.get(t),th));
  }
 }
 let U=zero;
 for(const t of T){
  const p=M.Ts[t].e,u=es[eid],Vs=p.filter(i=>i!==eid).map(i=>es[i]),v=Vs[0],w=Vs[1];
  const A=S(.5,rt(sub(mul(v,w),sq(S(.5,sub(add(v,w),u))))));
  U=add(U,mul(da.get(t),div(sub(add(v,w),u),S(16,A))));
 }
 return {rel,edgeGradientInterval:U,hinges:T.length};
}
const rows=[];
for(const r of [0,1e-7,1e-6,1e-5,2e-5,5e-5,1e-4,2e-4,5e-4,1e-3]){
 try{rows.push(exclude(r));}catch(e){rows.push({r,error:e.message});}
}
if(!rows.some(y=>y.rel>=2e-5&&(y.edgeGradientInterval[1]<0||y.edgeGradientInterval[0]>0)))throw Error("no interval box certified");
console.log(JSON.stringify({eid,edge:M.edges[eid].id,baseline:num.g[choose],rows},null,2));
}
