const fs=require('fs');
function optimize(w){
 const R=n=>Array.from({length:n},(_,i)=>i),m=x=>(x%3+3)%3,dot=(a,b)=>m(a.reduce((s,x,i)=>s+x*b[i],0)),wt=a=>a.filter(x=>x).length,unit=(n,j)=>R(n).map(i=>+(i===j)),assert=(x,s)=>{if(!x)throw Error(s)},add=(a,b,c=1)=>a.map((x,i)=>m(x+c*b[i])),zero=n=>R(n).map(()=>0);
 const E=R(21).map(j=>[Math.floor(j/3),7+(Math.floor(j/3)+[0,6,4][j%3])%7]),ch=[8,11,13,14,16,17,19,20],tree=R(21).filter(j=>!ch.includes(j)),G=R(14).slice(1).map(i=>E.map(([a,b])=>m(+(b===i)-+(a===i))));
 function gauge(x){let p=R(14).map(()=>null);p[0]=0;let todo=[0];for(let v of todo)for(let j of tree){let [a,b]=E[j];if(a===v&&p[b]===null){p[b]=m(p[a]+x[j]);todo.push(b)}if(b===v&&p[a]===null){p[a]=m(p[b]-x[j]);todo.push(a)}}return ch.map(j=>m(x[j]-p[E[j][1]]+p[E[j][0]]))}
 const U=R(21).map(j=>gauge(unit(21,j))),V=R(6561).map(k=>R(8).map(i=>Math.floor(k/3**i)%3)),enc=x=>x.reduce((s,v,i)=>s+v*3**i,0),q=[0],rep=R(6561).map(()=>null);rep[0]=zero(21);
 for(let a of q)for(let j=0;j<21;j++)for(let c of [1,2]){let b=enc(add(V[a],U[j],c));if(rep[b]===null){rep[b]=add(rep[a],unit(21,j),c);q.push(b)}}assert(q.length===6561,"BFS");
 const Z=V.slice(1).map(v=>U.map(u=>dot(v,u))).sort((a,b)=>wt(a)-wt(b));
 function rank(A,n){A=A.map(a=>a.slice());let k=0;for(let j=0;j<n&&k<A.length;j++){let i=A.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];A[k]=A[k].map(x=>m(x*A[k][j]));for(let i=k+1;i<A.length;i++){let c=A[i][j];A[i]=A[i].map((x,j)=>m(x-c*A[k][j]))}k++}return k}
 const S=w.exact_stage_checks.map(s=>{
  let L=s.active_basis.map(v=>rep[enc(v)]),z0=[],dual=new Map();
  for(let z of Z){let k=L.map(x=>dot(x,z)).join("");if(k==="00"){if(z0.length<6&&rank([...z0,z],21)>z0.length)z0.push(z)}else if(!dual.has(k))dual.set(k,z)}
  assert(z0.length===6&&dual.size===8,"code");
  return {L,z0,dual};
 });
 const sparse=a=>a.flatMap((c,i)=>c?[[i,c]]:[]);
 let stages=[];for(let i=0;i<24;i++){
  let a=S[i],b=S[i+1],X=[...G.map(v=>v.concat(zero(21))),...G.map(v=>zero(21).concat(v)),...a.L.map((v,j)=>v.concat(b.L[j]))];
  let zz=[...a.z0.map(v=>v.concat(zero(21))),...b.z0.map(v=>zero(21).concat(v))];let pair=["10","01","11","12"].map(k=>a.dual.get(k).concat(b.dual.get(k).map(x=>m(-x)))).sort((x,y)=>wt(x)-wt(y)).slice(0,2);zz.push(...pair);
  assert(rank(X,42)===28&&rank(zz,42)===14&&X.every(x=>zz.every(z=>dot(x,z)===0)),"optimized Choi");
  let weights=[...X,...zz].map(wt);
  stages.push({step:i+1,max:Math.max(...weights),total:weights.reduce((a,b)=>a+b),logical_X_pair_weights:X.slice(-2).map(wt),logical_Z_pair_weights:pair.map(wt),X:X.map(sparse),Z:zz.map(sparse)})
 }
 return {stages,max:Math.max(...stages.map(s=>s.max)),total:stages.reduce((s,v)=>s+v.total,0),scope:"Shortest individual logical representatives, greedy minimum-weight local Z basis; not globally optimized cross-check basis."};
}
console.log(JSON.stringify(optimize(JSON.parse(fs.readFileSync(0,'utf8')).thresholds[0].SUM),null,2));
