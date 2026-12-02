// Node.js standalone. Order: root, a, b, c, d.
const add=(a,b)=>a.map((x,i)=>x+b[i]), sub=(a,b)=>a.map((x,i)=>x-b[i]);
const m=(a,t)=>a.map(x=>t*x), dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const tr=A=>A[0].map((_,i)=>A.map(a=>a[i]));
const mv=(A,x)=>A.map(a=>dot(a,x)), mm=(A,B)=>tr(tr(B).map(x=>mv(A,x)));
const I=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=> +(i===j)));
const [X,Y,Z,W]=I, zero=m(X,0);
const norm=x=>Math.sqrt(dot(x,x));
const max=a=>Math.max(...a.flat(Infinity).map(Math.abs));
function frame(x,b) {
 const order=[...x.keys()].filter(c=>c>b).concat([...x.keys()].filter(c=>c<b));
 const v=[];
 for(const c of order){
  let w=sub(x[c],x[b]);
  for(const z of v)w=sub(w,m(z,dot(z,w)));
  const n=norm(w);if(n<1e-12)throw Error("degenerate frame");
  v.push(m(w,1/n));
 }
 // Each ordered frame has constant orientation in this chart; its pairwise product is SO(4).
 return tr(v);
}
function point(rootSign,t){
 const c=(1-t*t)/(1+t*t),s=2*t/(1+t*t);
 const R=[[c,-s,0,0],[s,c,0,0],Z,W];
 const U=[I,I,R,R,R];
 const A=m(Y,rootSign),B=add(A,X),C=add(B,Z),D=add(C,W);
 return {x:[zero,A,B,C,D],U,V:(a,b)=>mm(U[a],tr(U[b]))};
}
function move(p,shift){
 const x=p.x.map((q,a)=>add(q,mv(p.U[a],shift[a])));
 const S=x.map((_,b)=>b===0?I:mm(frame(x,b),tr(frame(p.x,b))));
 return {x,U:p.U,V:(a,b)=>mm(mm(S[b],p.V(a,b)),tr(S[b]))};
}
function fields(p){
 return {
  E:(a,b)=>mv(tr(p.U[a]),sub(p.x[b],p.x[a])),
  U:(a,b)=>a===0?p.U[b]:mm(mm(tr(p.U[a]),p.V(a,b)),p.U[b])
 };
}
function torsion(p){
 const {E,U}=fields(p);
 let value=0;
 for(let a=0;a<5;a++)for(let b=a+1;b<5;b++)for(let c=b+1;c<5;c++){
   value=Math.max(value,max(add(sub(E(a,b),E(a,c)),mv(U(a,b),E(b,c)))));
 }
 return value;
}
const results=[];
for(const den of [1,2,10,100]){
 const t=1/den,p=point(1,t),q=point(-1,0),epsilon=.0125;
 const a=[zero,zero,m(Y,epsilon),zero,zero];
 const b=[zero,m(Z,.005),zero,m(W,.009),m(X,.003)];
 const P=move(p,a),Q=move(q,a);
 const u=fields(P).E(1,2),v=fields(Q).E(1,2);
 const metricMismatch=dot(u,u)-dot(v,v), exactSlopeNumerator=-4*den, exactSlopeDenominator=den*den+1;
 if(Math.abs(metricMismatch-epsilon*exactSlopeNumerator/exactSlopeDenominator)>1e-13)throw Error("metric mismatch");
 const ab=move(move(p,a),b),ba=move(move(p,b),a);
 let comm=0;
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
   comm=Math.max(comm,max(fields(ab).U(i,j).map((r,k)=>sub(r,fields(ba).U(i,j)[k]))));
 }
 const maxTorsion=Math.max(torsion(p),torsion(q),torsion(P),torsion(Q),torsion(ab),torsion(ba));
 if(maxTorsion>1e-13||comm>1e-13)throw Error("repair or commuting displacement failed");
 results.push({t,epsilon,metricMismatch,exactSlope:exactSlopeNumerator+"/"+exactSlopeDenominator,maxTorsion,maxChartShiftCommutator:comm});
}
console.log(JSON.stringify(results,null,2));
