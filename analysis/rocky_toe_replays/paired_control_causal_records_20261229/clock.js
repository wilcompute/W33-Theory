// Node.js; Helstrom primal/dual check + exact redundant count cover.
const assert=(x,m)=>{if(!x)throw Error(m)};
const p0=8/11,p1=3/22;
const D=[[15/22,-Math.SQRT2/22],[-Math.SQRT2/22,-2/22]];
const lplus=(13+3*Math.sqrt(33))/44,lminus=(13-3*Math.sqrt(33))/44;
const P=D.map((r,i)=>r.map((x,j)=>(x-(i===j?lminus:0))/(lplus-lminus)));
const I=[[1,0],[0,1]],N=P.map((r,i)=>r.map((x,j)=>I[i][j]-x));
const d=[1,0],g=[1/Math.sqrt(3),Math.sqrt(2/3)];
const outer=x=>x.map(a=>x.map(b=>a*b));
const inner=(x,A)=>x.reduce((s,a,i)=>s+a*A[i].reduce((t,b,j)=>t+b*x[j],0),0);
let score=p0*inner(d,P)+p1*inner(g,N);
let val=(19+3*Math.sqrt(33))/44;
assert(Math.abs(score-val)<1e-14,"primal");
const Y=outer(g).map((r,i)=>r.map((x,j)=>p1*x+lplus*P[i][j]));
const psd=A=>A[0][0]>-1e-13&&A[1][1]>-1e-13&&A[0][0]*A[1][1]-A[0][1]**2>-1e-13;
assert(psd(Y.map((r,i)=>r.map((x,j)=>x-p0*d[i]*d[j]))),"dual p0");
assert(psd(Y.map((r,i)=>r.map((x,j)=>x-p1*g[i]*g[j]))),"dual p±");
assert(Math.abs(Y[0][0]+Y[1][1]-score)<1e-14,"duality");
console.log("No clock, retain record",score,"without record",p0,"with extra count",1);
console.log("Average pure-state fidelity",(3*score+1)/4,"worst pair nonorthogonality",1/3);
const mod=(x,n)=>(x%n+n)%n;
const next=(a,b,s,t,e,dir)=>e===0?[mod(a+dir,9),b,s,t]:
 [a,mod(b+dir,3),mod(s+dir*a,3),mod(t+dir,3)];
let checked=0,seen=new Set(["0,0,0,0"]),q=[[0,0,0,0]];
for(const u of q)for(const e of [0,1])for(const dir of [-1,1]){
 const v=next(...u,e,dir);
 assert(next(...v,e,-dir).join()===u.join(),"inverse");
 assert(v[1]===v[3],"count invariant");
 const [a,b,s,t]=v;
 if(mod(a-3*b,9)===0){
  // Weyl payload frame acts as phase omega^(s+b*n) on computational n.
  for(let n=0;n<3;n++){
   assert(mod(a,3)===0&&mod(s+b*n-t*n,3)===s,"count recovery preserves any coherent n");
  }
  checked++;
 }
 if(!seen.has(v.join())){seen.add(v.join());q.push(v)}
}
assert(seen.size===81,"unchanged graph");
assert(q.filter(v=>mod(v[0]-3*v[1],9)===0).length===9,"lock band count");
console.log("reachable cover states",seen.size,"lock-payload correction tests",3*checked,"quiet included record states",9);


