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
function star(m,F,target){
 const tri=new Map;let count=0,minDet=Infinity,share=0;
 for(const coarse of cells.filter(K=>F.every(v=>K.includes(v)))){
  const nu=coarse.map(v=>F.includes(v)?m/3:0),py=nu.slice(0,4).map((_,k)=>nu.slice(0,k+1).reduce((a,b)=>a+b,0));
  const G=[[x,1,1,1],[1,1,c,c],[1,c,1,c],[1,c,c,1]];
  const toB=Y=>[Y[0],Y[1]-Y[0],Y[2]-Y[1],Y[3]-Y[2],m-Y[3]];
  const embed=B=>{const a=Array(7).fill(0);for(let i=0;i<5;i++)a[coarse[i]]=B[i];return a;};
  const sq=(a,b)=>{const d=sub(a,b).slice(1);return dot(d,G.map(row=>dot(row,d)));};
  for(const base of prod(py.map(v=>[v-1,v].filter(y=>y>=0&&y<m))).filter(seq))
  for(const order of permutations){
   const pts=[base];for(const j of order){const q=pts[pts.length-1].slice();q[j]++;pts.push(q);}
   if(!pts.every(seq)||!pts.some(q=>eq(q,py)))continue;
   const Q=[nu,...pts.filter(q=>!eq(q,py)).map(toB)],V=Q.map(embed),E=Q.slice(1);
   const K=E.map(a=>E.map(b=>(sq(a,nu)+sq(b,nu)-sq(a,b))/2));
   minDet=Math.min(minDet,det(K));const D=inv(K);count++;
   for(let i=1;i<5;i++)for(let j=i+1;j<5;j++){
    const face=[0,1,2,3,4].filter(v=>v!==i&&v!==j);
    const k=face.map(v=>V[v].join(",")).sort().join(";");
    const [p,a,b]=face.map(v=>Q[v]),U=sq(p,a),T=sq(p,b),o=sq(a,b),g=(U+T-o)/2,A2=.5*Math.sqrt(U*T-g*g);
    const inF=face.every(v=>V[v].every((w,l)=>!w||F.includes(l)));
    const angle=Math.acos(clamp(-D[i-1][j-1]/Math.sqrt(D[i-1][i-1]*D[j-1][j-1])));
    if(!tri.has(k))tri.set(k,{sum:0,inF,A2,o});
    const v=tri.get(k);share=Math.max(share,Math.abs(v.A2-A2),Math.abs(v.o-o));v.sum+=angle;
   }
  }
 }
 const list=[...tri.values()],raw=list.map(({sum})=>2*pi-sum);
 const dSdu=list.reduce((s,{A2,o},i)=>s+raw[i]*o/(8*A2),0);
 const angleResidual=Math.max(...list.map(({inF},i)=>Math.abs(raw[i]-(inF?target:0))));
 if(!(angleResidual<2e-12&&minDet>0&&share<1e-12))throw Error(JSON.stringify({m,F,angleResidual,minDet,share}));
 const curved=list.filter(q=>q.inF).length;
 return {m,F,curved,count,flat:list.length-curved,minScaledGramDeterminant:minDet,share,angleResidual,dSdu};
}
const predicted=[da*x/Math.sqrt(x-1),db*(4-2*c)/(2*Math.sqrt(1-c*c))];
const rows=[3,6,12,24,48].flatMap(m=>[star(m,[0,1,3],da),star(m,[0,3,4],db)]);
for(const y of rows)if(Math.abs(y.dSdu-predicted[y.F[1]===1?0:1])>1e-11)throw Error(JSON.stringify({y,predicted}));
console.log(JSON.stringify({coarse:{x,da,db},predicted,rows},null,2));

