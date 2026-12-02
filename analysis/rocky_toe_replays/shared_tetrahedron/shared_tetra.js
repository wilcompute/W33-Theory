// Node.js; two ordered 4-simplices, shared curved tetrahedron.
const I=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>+(i===j)));
const [X,Y,Z,W]=I,O=[0,0,0,0];
const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),sc=(a,s)=>a.map(x=>s*x);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),n2=a=>dot(a,a);
const tr=A=>A[0].map((_,i)=>A.map(a=>a[i])),mv=(A,x)=>A.map(a=>dot(a,x)),mm=(A,B)=>tr(tr(B).map(x=>mv(A,x)));
const mx=a=>Math.max(...a.flat(Infinity).map(Math.abs)),h0=[O,Z,add(Z,X),add(add(Z,X),W)];
function frame(h,i){
 const v=[];
 const order=[...h.keys()].filter(j=>j>i).concat([...h.keys()].filter(j=>j<i));
 for(let w of [...order.map(j=>sub(h[j],h[i])),Y]){
  for(const z of v)w=sub(w,sc(z,dot(z,w)));
  v.push(sc(w,1/Math.sqrt(n2(w))));
 }
 return tr(v);
}
function chol(G){
 const L=G.map(r=>r.map(()=>0));
 for(let i=0;i<G.length;i++)for(let j=0;j<=i;j++){
  let t=G[i][j];for(let k=0;k<j;k++)t-=L[i][k]*L[j][k];
  L[i][j]=i===j?Math.sqrt(t):t/L[j][j];
 }
 return L;
}
function embed(d){
 const idx=[1,2,3],G=idx.map(i=>idx.map(j=>(d[0][i]+d[0][j]-d[i][j])/2));
 return [O,...chol(G).map(r=>[r[1],0,r[0],r[2]])];
}
function exterior(h,d,side){
 const H=h.slice(1).map(v=>[v[2],v[0],v[3]]),u=[];
 for(let i=0;i<3;i++){
  let t=(d[i+1]-d[0]-n2(h[i+1]))/2;for(let j=0;j<i;j++)t-=H[i][j]*u[j];u.push(t/H[i][i]);
 }
 return [u[1],side*Math.sqrt(d[0]-n2(u)),u[0],u[2]];
}
function test(t){
 const c=(1-t*t)/(1+t*t),s=2*t/(1+t*t),R=[[c,-s,0,0],[s,c,0,0],Z,W];
 const K0=(i,j)=>i===1&&j===2?R:I,J0=(w,i)=>w===1&&i>=2?R:I;
 const xi=[sc(X,.23),sc(Y,.72),Y,sc(Z,-.33)],eps=.03125;
 const df=h0.map(()=>h0.map(()=>0));
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
  const E=sub(h0[j],h0[i]);df[i][j]=df[j][i]=n2(E)+2*eps*dot(E,sub(mv(K0(i,j),xi[j]),xi[i]));
 }
 const sides=[1,-1],dr=sides.map(w=>h0.map((v,i)=>{
  const E=add(sc(Y,w),v),z=w===1?sc(Z,.2):sc(W,-.1);
  return n2(E)+2*eps*dot(E,sub(mv(J0(w,i),xi[i]),z));
 }));
 const h=embed(df),S=h.map((_,i)=>mm(frame(h,i),tr(frame(h0,i))));
 const rot=(V,i)=>mm(mm(S[i],V),tr(S[i])),K=(i,j)=>rot(K0(i,j),j),J=(w,i)=>rot(J0(w,i),i);
 let tor=0,err=0,count=0;
 for(const [idx,w] of sides.entries()){
  const y=exterior(h,dr[idx],w),p=[O,...h.map(v=>add(y,v))];
  const E=(a,b)=>sub(p[b],p[a]),U=(a,b)=>a===0?J(w,b-1):K(a-1,b-1);
  for(let a=0;a<5;a++)for(let b=a+1;b<5;b++){
   err=Math.max(err,Math.abs(n2(E(a,b))-(a===0?dr[idx][b-1]:df[a-1][b-1])));
   for(let c=b+1;c<5;c++){tor=Math.max(tor,mx(add(sub(E(a,b),E(a,c)),mv(U(a,b),E(b,c)))));count++;}
  }
 }
 const curv=Math.sqrt(K(1,2).flat().reduce((s,x,i)=>s+(x-I.flat()[i])**2,0));
 if(!(err<1e-12&&tor<1e-12&&curv>1e-4))throw Error(JSON.stringify({t,err,tor,curv}));
 return {t,epsilon:eps,faceTorsionChecks:count,maxTorsion:tor,maxAll14LengthError:err,sharedHolonomyFrobenius:curv,uniformChartShiftRawEdgeStrain:2*dot(X,sub(mv(R,Y),Y))};
}
console.log(JSON.stringify([1,.5,.1,.01].map(test),null,2));
function bracket(t,delta){
 const co=(1-t*t)/(1+t*t),si=2*t/(1+t*t),R=[[co,-si,0,0],[si,co,0,0],Z,W];
 const D=h0.map(a=>h0.map(b=>n2(sub(a,b))));
 const rate=(d,v)=>{
  D[1][2]=D[2][1]=1+d;
  const h=embed(D),S=mm(frame(h,2),tr(frame(h0,2))),K=mm(mm(S,R),tr(S));
  return 2*dot(sub(h[2],h[1]),sub(mv(K,v),v));
 };
 const estimate=rate(0,Y)*(rate(delta,Z)-rate(-delta,Z))/(2*delta)
                -rate(0,Z)*(rate(delta,Y)-rate(-delta,Y))/(2*delta);
 const exact=-8*t**3/(1+t*t)**2;
 if(!(Math.abs(estimate-exact)<5e-8))throw Error("bracket mismatch");
 return {t,delta,estimate,exact};
}
console.log(JSON.stringify([1,.5,.1,.01].map(t=>bracket(t,1e-4)),null,2));
