// Standalone Node.js replay
function test(){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=(x,n)=>((x%n)+n)%n,assert=(x,s)=>{if(!x)throw Error(s)},comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y])),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),tr=A=>A[0].map((_,i)=>A.map(r=>r[i])),mm=(A,B)=>A.map(a=>tr(B).map(b=>dot(a,b))),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const E=comb(R(7),2),F=R(7).map(i=>[i,mod(i+1,7),mod(i+3,7)]);
 const m=E.map(([a,b])=>mod(4*(a+b),7)),f=E.map(([a,b])=>F.find(t=>t.includes(a)&&t.includes(b)).find(x=>x!==a&&x!==b));
 const M=R(7).map(i=>E.map((_,j)=>+(m[j]===i))),C=R(7).map(i=>E.map((_,j)=>+(f[j]===i))),N=mm(M,tr(C));
 assert(eq(mm(N,tr(N)),R(7).map(i=>R(7).map(j=>i===j?3:1))),"Fano");
 for(let a of [m,f])assert(R(7).every(i=>new Set(E.filter((_,j)=>a[j]===i).flat()).size===6),"matching");
 const S=mm(tr(M),M).map((a,i)=>a.map((x,j)=>x+mm(tr(C),C)[i][j])),I=R(21).map(i=>R(21).map(j=>+(i===j))),sub=(A,B,k=1)=>A.map((a,i)=>a.map((x,j)=>x-k*B[i][j]));
 const t=mm(S,sub(S,I,6)),v=sub(mm(sub(S,I,3),sub(S,I,3)),I,2);
 assert(mm(t,v).every(a=>a.every(x=>x===0)),"polynomial");
 const trace=A=>A.reduce((s,a,i)=>s+a[i],0);assert(trace(S)===42&&trace(mm(S,S))===168,"trace");
 const square=R(5).map(i=>[i,mod(i+1,5),mod(i+3,5),mod(i+2,5)]),key=a=>[...a].sort((a,b)=>a-b).join(",");
 const sqE=square.map(a=>R(4).map(i=>key([a[i],a[(i+1)%4]])));
 assert(comb(R(5),2).every(e=>sqE.filter(f=>f.includes(key(e))).length===2),"K5 edges");
 assert(comb(R(5),2).every(([i,j])=>sqE[i].filter(e=>sqE[j].includes(e)).length===1&&square[i].filter(x=>square[j].includes(x)).length===3),"K5 faces");
 const spec=[];
 for(let n of [1,2,3,4,8,16]){
  let vals=[];for(let i=0;i<7*n;i++)for(let j=0;j<n;j++){let x=2*Math.PI*i/(7*n),y=3*x+2*Math.PI*j/n;let a=6-2*(Math.cos(x)+Math.cos(y)+Math.cos(x-y));if(a>1e-10)vals.push(a)}
  let a=Math.min(...vals),b=3-Math.sqrt(9-a);assert(Math.abs(a-b*(6-b))<1e-9,"dispersion");spec.push({n,vertices:7*n*n,primal:a,dual:b,ratio:a/b,scaled_primal:a*n*n,scaled_dual:6*b*n*n});
 }
 return {edges:E,midpoint:m,fano_third:f,incidence:N,offsets:N[0].flatMap((v,i)=>v?[i]:[]),projector_sum_spectrum:[[2,1],[1+Math.sqrt(2)/3,6],[1-Math.sqrt(2)/3,6],[0,8]],square_torus:{faces:square,V:5,E:10,F:5,genus:1},refinement:spec};
}
console.log(JSON.stringify(test(),null,2));
