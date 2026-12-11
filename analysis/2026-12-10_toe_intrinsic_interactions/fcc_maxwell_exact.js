function photons(){
const R=n=>Array.from({length:n},(_,i)=>i),z=(a=0,b=0)=>[a,b],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],con=a=>[a[0],-a[1]],sc=(a,s)=>a.map(x=>s*x),abs=a=>Math.hypot(...a),cis=t=>[Math.cos(t),Math.sin(t)],dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),neg=a=>a.map(x=>-x),sub=(a,b)=>a.map((x,i)=>x-b[i]),lex=(a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2],ck=(x,m)=>{if(!x)throw Error(m)};
let D=[];for(let i of R(3))for(let j of R(i))for(let s of [-1,1])D.push(R(3).map(k=>k===i?1:k===j?s:0));
let ds=D.concat(D.map(neg)),tr=new Map();for(let a of ds)for(let b of ds)if(ds.some(d=>d.join()===sub(b,a).join())){let A=[[0,0,0],a,b].sort(lex),T=A.map(x=>sub(x,A[0]));tr.set(T.map(x=>x.join()).join(";"),T)}
let triangles=[...tr.values()];ck(triangles.length===8,"8 triangles");

const K="0,0,0",mon=(v,c=1)=>new Map(c?[[v.join(),c]]:[]),one=mon([0,0,0]),zero=new Map(),plus=(a,b)=>{let c=new Map(a);for(let [k,x] of b){let y=(c.get(k)||0)+x;if(y)c.set(k,y);else c.delete(k)}return c},scale=(a,s)=>new Map([...a].map(([k,x])=>[k,x*s]).filter(([k,x])=>x)),prod=(a,b)=>{let c=new Map();for(let [k,x] of a)for(let [l,y] of b){let r=k.split(",").map((v,i)=>Number(v)+Number(l.split(",")[i])).join(),q=(c.get(r)||0)+x*y;if(q)c.set(r,q);else c.delete(r)}return c},star=a=>new Map([...a].map(([k,x])=>[k.split(",").map(x=>-Number(x)).join(),x])),summ=a=>a.reduce(plus,zero),mulM=(a,b)=>a.map(r=>R(b[0].length).map(j=>summ(r.map((x,k)=>prod(x,b[k][j]))))),id=R(6).map(i=>R(6).map(j=>i===j?one:zero)),ma=(a,b)=>a.map((r,i)=>r.map((x,j)=>plus(x,b[i][j]))),ms=(a,s)=>a.map(r=>r.map(x=>scale(x,s))),mp=(a,s)=>a.map(r=>r.map(x=>prod(x,s))),trace=a=>summ(a.map((r,i)=>r[i]));
let C=triangles.map(T=>{let a=R(6).map(()=>zero);for(let i of R(3)){let x=T[i],y=T[(i+1)%3],d=sub(y,x),j=D.findIndex(e=>e.join()===d.join()),s=1;if(j<0){j=D.findIndex(e=>e.join()===neg(d).join());s=-1}a[j]=plus(a[j],mon(s===1?x:y,s))}return a}),g=D.map(d=>plus(mon(d),scale(one,-1)));
ck(C.every(r=>summ(r.map((x,i)=>prod(x,g[i]))).size===0),"exact gauge null");
let M=mulM(R(6).map(i=>C.map(r=>star(r[i]))),C),L=plus(scale(one,12),scale(summ(ds.map(d=>mon(d))),-1)),M2=mulM(M,M),quad=ma(ma(M2,ms(M,-8)),mp(id,L)),quart=mulM(mulM(M,ma(M,ms(id,-8))),quad);
ck(quart.every(r=>r.every(x=>x.size===0)),"quartic matrix identity");
ck(plus(trace(M),scale(one,-24)).size===0,"trace");
ck(plus(trace(M2),plus(scale(one,-192),scale(L,4))).size===0,"trace2");
return {exactLaurentGaugeIdentities:8,quarticMatrixEntries:36,trace:24,traceSquared:"192-4L",formula:"0,4-sqrt(16-L) twice,4+sqrt(16-L) twice,8",directions:D,triangles}
}
console.log(JSON.stringify(photons(),null,2));
