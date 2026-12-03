// node fcc_recoil_soft_strain_no_go.js
// Exact Q(sqrt(3)) interpolation; no floating-point solving.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const z=a%b;a=b;b=z;}return a;};
function b(a=0,b=0,d=1){a=BigInt(a);b=BigInt(b);d=BigInt(d);if(d<0n){d=-d;a=-a;b=-b;}const g=gcd(gcd(a,b),d);return [a/g,b/g,d/g];}
const zero=b(),one=b(1);
const nz=([a,c])=>!!(a||c);
const add=([a,b0,d],[c,e,f])=>b(a*f+c*d,b0*f+e*d,d*f);
const neg=([a,c,d])=>[-a,-c,d],sub=(x,y)=>add(x,neg(y));
const mul=([a,c,d],[p,q,t])=>b(a*p+3n*c*q,a*q+c*p,d*t);
const div=(x,[a,c,d])=>mul(x,b(a*d,-c*d,a*a-3n*c*c));
const dot=(a,c)=>a.reduce((s,x,i)=>add(s,mul(x,c[i])),zero);
const cross=(a,c)=>[sub(mul(a[1],c[2]),mul(a[2],c[1])),sub(mul(a[2],c[0]),mul(a[0],c[2])),sub(mul(a[0],c[1]),mul(a[1],c[0]))];
const v=[[b(1,0,4),zero,b(1,0,4)],[zero,b(0,1,3),zero],[zero,b(1,0,4),b(1,0,4)],[b(0,1,3),zero,zero]];
const Q=[[b(1,0,2),zero,b(1,0,2)],[zero,one,zero],[zero,b(1,0,2),b(1,0,2)],[one,zero,zero]];
const sign=[b(-1),b(-1),one,one], eye=Q[0].map((_,i)=>Q[0].map((__,j)=>i===j?one:zero));
function npoint(s,t){
 const d=1+s*s+t*t;return [b(2*s,0,d),b(2*t,0,d),b(1-s*s-t*t,0,d)];
}
const st=[[0,0],[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1],[1,2],[2,1],[-1,2],[2,-1],[-2,-1],[2,2],[-2,2],[3,2],[2,3],[-3,1],[1,-3],[0,2],[2,0],[3,-2],[-2,3],[4,1],[1,4],[-3,4]];
const points=st.map(a=>npoint(...a));
const assert=(x,m)=>{if(!x)throw Error(m);};
function reduce(A,nvar){
 const X=A.map(z=>z.row.slice()), piv=[],source=A.map((r,i)=>[i]);
 let rank=0;
 for(let j=0;j<nvar;j++){
  let i=rank;while(i<X.length&&!nz(X[i][j]))i++;
  if(i===X.length)continue;
  [X[i],X[rank]]=[X[rank],X[i]];[source[i],source[rank]]=[source[rank],source[i]];piv.push(j);
  const d=X[rank][j];
  for(let k=j;k<=nvar;k++)X[rank][k]=div(X[rank][k],d);
  for(let p=rank+1;p<X.length;p++)if(nz(X[p][j])){
   const q=X[p][j];
   for(let k=j;k<=nvar;k++)X[p][k]=sub(X[p][k],mul(q,X[rank][k]));
   source[p]=Array.from(new Set([...source[p],...source[rank]]));
  }
  rank++;
 }
 const i=X.findIndex((r,i)=>i>=rank&&nz(r[nvar]));
 const bad=i>=0;
 return {rank,augmentedRank:rank+(bad?1:0),supportOfContradiction:bad?source[i].map(j=>A[j].label):[],oneNonzeroContradiction:bad?X[i][nvar].map(x=>x.toString()):null};
}
const dataX=[],dataT=[];
for(let nidx=0;nidx<points.length;nidx++){
 const n=points[nidx];assert(!nz(sub(dot(n,n),one)),"rational unit direction");
 const w=v.map((z,i)=>div(sign[i],sub(one,dot(n,z))));
 const base=eye.map((_,i)=>dot(w,Q.map(q=>q[i])));
 dataX.push({label:[...st[nidx],"x"],row:[...w.flatMap(f=>n.map(x=>mul(f,x))),base[0]]});
 const br=cross(n,base);
 for(let i=0;i<3;i++){
  const row=w.flatMap(f=>eye.flatMap(e=>n.map(x=>mul(mul(f,cross(n,e)[i]),x))));
  dataT.push({label:[...st[nidx],"cross",i],row:[...row,br[i]]});
 }
}
const x=reduce(dataX,12), t=reduce(dataT,36);
assert(x.rank===12&&x.augmentedRank===13,"no all-direction Cartesian cancellation");
assert(t.rank===32&&t.augmentedRank===33,"no all-direction transverse cancellation; 4 spanwise gauges");
console.log(JSON.stringify({directions:points.length,x,transverse:t},null,2));
function filteredSoft(n,eps,alpha){
 const w=v.map((p,i)=>div(mul(sign[i],sub(one,mul(alpha,dot(n,p)))),sub(one,dot(n,p))));
 return dot(w,Q.map(q=>dot(eps,q)));
}
// Test x−y unnormalized along +z and y polarization along +x.
const ex=eye[0], ey=eye[1], ez=eye[2], xmy=[one,b(-1),zero];
const zRaw=filteredSoft(ez,xmy,zero), zTuned=filteredSoft(ez,xmy,b(-2));
const xRaw=filteredSoft(ex,ey,zero), xTuned=filteredSoft(ex,ey,b(-2));
assert(!nz(sub(zRaw,b(2,0,3)))&&!nz(zTuned),"genuine +z angular cancel");
assert(!nz(sub(xRaw,b(-1,0,2)))&&!nz(sub(xTuned,b(-1,0,2))),"orthogonal angle stays bright");
console.log(JSON.stringify({finiteRangeAngularControl:{zRaw,zTuned,xRaw,xTuned}},(_,v)=>typeof v==="bigint"?v.toString():v));

