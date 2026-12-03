// Node.js standalone. Fixed-boundary curved Regge refinement.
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

function action(m,S){
 const tets=new Map,tri=new Map,sd=(i,j)=>i===j?0:i>j?sd(j,i):i===0?S[j-1]:i<3?x-1:2-2*c;
 let count=0,share=0;
 const bases=[];for(let a=0;a<m;a++)for(let b=a;b<m;b++)for(let c=b;c<m;c++)for(let d=c;d<m;d++)bases.push([a,b,c,d]);
 for(const coarse of cells){
  const V=coarse.slice(1),G=V.map(i=>V.map(j=>(sd(0,i)+sd(0,j)-sd(i,j))/2));
  const toB=Y=>[Y[0],Y[1]-Y[0],Y[2]-Y[1],Y[3]-Y[2],m-Y[3]];
  const embed=B=>{const a=Array(7).fill(0);for(let i=0;i<5;i++)a[coarse[i]]=B[i];return a.join(",");};
  const sq=(a,b)=>{const d=sub(a,b).slice(1);return dot(d,G.map(row=>dot(row,d)));};
  for(const base of bases)for(const order of permutations){
   const pts=[base];for(const j of order){const q=pts.at(-1).slice();q[j]++;pts.push(q);}
   if(!pts.every(seq))continue;
   const Q=pts.map(toB),V=Q.map(embed),E=Q.slice(1),p=Q[0];
   const K=E.map(a=>E.map(b=>(sq(a,p)+sq(b,p)-sq(a,b))/2)),D=inv(K);
   const ip=(i,j)=>i&&j?D[i-1][j-1]:(i||j)?-D.reduce((s,r)=>s+r[(i||j)-1],0):D.flat().reduce((a,b)=>a+b,0);
   for(let i=0;i<5;i++){
    const F=V.filter((_,j)=>i!==j).sort(),k=F.join(";");
    if(!tets.has(k))tets.set(k,{count:0,F});tets.get(k).count++;
    for(let j=i+1;j<5;j++){
     const face=[0,1,2,3,4].filter(v=>v!==i&&v!==j),k=face.map(v=>V[v]).sort().join(";");
     const [a,b,c]=face.map(v=>Q[v]),U=sq(a,b),T=sq(a,c),C=sq(b,c),g=(U+T-C)/2,A=.5*Math.sqrt(U*T-g*g)/m**2;
     const angle=Math.acos(clamp(-ip(i,j)/Math.sqrt(ip(i,i)*ip(j,j))));
     if(!tri.has(k))tri.set(k,{A,z:0});
     const v=tri.get(k);share=Math.max(share,Math.abs(v.A-A));v.z+=angle;
    }
   }
   count++;
  }
 }
 if(count!==8*m**4||share>1e-12)throw Error("bad mesh");
 const btri=new Set;
 for(const {count,F} of tets.values()){
  if(count!==1&&count!==2)throw Error("nonmanifold facet");
  if(count===1)for(let i=0;i<4;i++)btri.add(F.filter((_,j)=>j!==i).join(";"));
 }
 let s=0;
 for(const [k,{A,z}] of tri)s+=A*((btri.has(k)?pi:2*pi)-z);
 return s;
}
const a0=[x,x,1,1,1,1],d1=[1,-1,0,0,0,0],d2=[0,0,1,-1,0,0],d3=[0,0,1,1,1,1];
const baseOps=[d1,d2,d3], S=(v,h)=>a0.map((a,i)=>a+h*v[i]),h=.001;
const rows=[1,2,3,4].map(m=>{
 const s=action(m,a0),samples=baseOps.map(v=>[action(m,S(v,h)),action(m,S(v,-h))]);
 return {m,s,samples,projectedDirectionalHessian:samples.map(([a,b])=>(a+b-2*s)/h**2)};
});
const maxActionMismatch=Math.max(...rows.flatMap(row=>[row.s-rows[0].s,...row.samples.flatMap((pair,i)=>pair.map((v,j)=>v-rows[0].samples[i][j]))]).map(Math.abs));
if(!(maxActionMismatch<5e-11))throw Error("projected action mismatch");
console.log(JSON.stringify({maxActionMismatch,rows},null,2));
