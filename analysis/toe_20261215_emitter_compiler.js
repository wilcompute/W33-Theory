// Exact Clifford compiler for the prior 20 emission maps, plus resource checks.
const mod=x=>(x%3+3)%3,assert=(b,m)=>{if(!b)throw Error(m)},V=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3)),key=a=>a.join(''),dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),zero=n=>Array(n).fill(0),Id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
function rank(A,n=A[0]?.length||0){A=A.map(r=>r.slice());let k=0;for(let j=0;j<n;j++){let i=A.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];let z=A[k][j];A[k]=A[k].map(x=>mod(z*x));for(let i=k+1;i<A.length;i++){let z=A[i][j];A[i]=A[i].map((x,h)=>mod(x-z*A[k][h]))}k++}return k}
function linearCircuit(A){let n=A.length,B=A.map(r=>r.slice()),ops=[];
 for(let i=0;i<n;i++){let j=B.findIndex((r,k)=>k>=i&&r[i]);assert(j>=0,'invertible');
 if(i!==j){[B[i],B[j]]=[B[j],B[i]];ops.push({type:'SWAP',i,j})}
 if(B[i][i]===2){B[i]=B[i].map(x=>mod(2*x));ops.push({type:'NEG',i})}
 for(let j=0;j<n;j++)if(j!==i&&B[j][i]){let c=B[j][i];B[j]=B[j].map((x,k)=>mod(x-c*B[i][k]));ops.push({type:'SUM',control:i,target:j,power:c})}
 }
 assert(B.every((r,i)=>key(r)===key(Id(n)[i])),'row reduction');
 return ops.reverse()
}
function apply(ops,x){x=x.slice();for(let g of ops){if(g.type==='SWAP')[x[g.i],x[g.j]]=[x[g.j],x[g.i]];else if(g.type==='NEG')x[g.i]=mod(-x[g.i]);else x[g.target]=mod(x[g.target]+g.power*x[g.control])}return x}
function compile(data){
 const steps=[];let tests=0,total={F:0,CZ:0,SUM:0,SWAP:0,NEG:0,ancilla:0};
 for(const st of data.steps){
  const r=st.inputRank,s=st.outputRank,coords=V(r),index=new Map(coords.map((a,i)=>[key(a),i]));
  const map=(a,x)=>st.maps[index.get(key(a))][x],basis=Id(r);
  const L=Array.from({length:s},(_,i)=>basis.map(e=>map(e,0).next[i])),v=map(zero(r),1).next,h=basis.map(e=>map(e,1).phase);
  const kernel=coords.filter(a=>L.every(row=>dot(row,a)===0)),def=kernel.length===1?0:1;assert(kernel.length===3**def,'kernel');
  let pre=[],prepRows=[],phaseH=h.slice(),inputCount=r+1;
  if(def){ // basis change so last input is phase h·a and other coordinates identify L a.
   let rows=[];for(let row of L)if(rank([...rows,row],r)>rows.length)rows.push(row);
   rows.push(h);assert(rank(rows,r)===r,'Fourier kernel');
   pre=linearCircuit(rows);prepRows=rows;
   phaseH=[];inputCount=r;
  }
  const n=s+1;assert(n>=inputCount,'output slots');
  const columns=[];
  if(!def){for(let i=0;i<r;i++)columns.push([...L.map(row=>row[i]),0])}
  else for(let i=0;i<r-1;i++){let a=coords.find(a=>key(prepRows.map(row=>dot(row,a)))===key(Id(r)[i]));columns.push([...L.map(row=>dot(row,a)),0])}
  columns.push([...v,1]);assert(rank(columns,n)===inputCount,'injection');
  for(let e of Id(n))if(columns.length<n&&rank([...columns,e],n)>columns.length)columns.push(e);
  assert(columns.length===n,'complete columns');
  const A=Id(n).map((_,i)=>columns.map(c=>c[i])),post=linearCircuit(A);
  for(let a of coords)for(let x=0;x<3;x++){
   const q=apply(pre,a),inp=def?[...q.slice(0,-1),x]:[...a,x];
   while(inp.length<n)inp.push(0);
   const out=apply(post,inp),expected=map(a,x);
   const phase=def?mod(q.at(-1)*x):mod(dot(h,a)*x);
   assert(key(out)===key([...expected.next,x])&&phase===expected.phase,'compiled amplitude');tests++
  }
  const row={vertex:st.vertex,r,s,case:def?'Fourier-existing':'Fourier-fresh',pre,phaseControls:def?[]:h.map((power,i)=>({i,power})).filter(g=>g.power),post,extraZero:n-inputCount,amplitude:'1/sqrt(3)'};
  total.F++;total.CZ+=row.phaseControls.length;total.ancilla+=row.extraZero+(def?0:1);
  for(let g of [...pre,...post])total[g.type]++;
  steps.push(row)
 }
 return {tests,total,steps}
}
function verify(data){
 const faults=data.faults.filter(f=>f.undetected),patterns=[...new Set(faults.map(f=>key([0,5,10,15].map(i=>f.error[i]))))].map(s=>s.split('').map(Number));
 const tests=V(4).filter(a=>a.some(Boolean)&&a.find(Boolean)===1),cover=tests.map(a=>patterns.map(p=>dot(a,p)!==0));
 let selected=null;for(let i=0;i<tests.length;i++){if(cover[i].every(Boolean)){selected=[i];break}for(let j=i+1;j<tests.length;j++)if(cover[i].every((x,k)=>x||cover[j][k])){selected=[i,j];break}if(selected)break}
 // ensure actual minimum: if any singleton exists, prefer it.
 const one=cover.findIndex(c=>c.every(Boolean));if(one>=0)selected=[one];
 assert(selected,'two checks sufficient');
 return {faults:faults.length,distinctPatterns:patterns,checks:selected.map(i=>tests[i]),minimum:selected.length,allSingleFaultsDetected:true}
}
function witness(){
 // W=(|12><12|+|21><21|-|11><22|-|22><11|)/2. Trace W† P exact counts.
 const P=V(4).filter(a=>a.some(Boolean)&&a.find(Boolean)===1),support=[];
 const terms=[[1,2,1,2,1],[2,1,2,1,1],[1,1,2,2,-1],[2,2,1,1,-1]];
 for(let p of P){let cnt=[0,0,0];for(let [a,b,c,d,sg] of terms){
  if(mod(a+p[0])===c&&mod(b+p[2])===d)cnt[mod(p[1]*a+p[3]*b)]+=sg
 }
 if(!(cnt[0]===cnt[1]&&cnt[1]===cnt[2]))support.push({p,cnt})
 }
 // Generate all W33 commuting lines in ordinary spatial Pauli convention.
 const norm=v=>{let t=v.find(Boolean);return key(v.map(x=>mod(t*x)))};
 const lines=new Map();for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let a=P[i],b=P[j];if(mod(a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]))continue;let l=[...new Set(V(2).filter(x=>x.some(Boolean)).map(([x,y])=>norm(a.map((t,k)=>mod(x*t+y*b[k])))))].sort();lines.set(l.join(','),l)}
 const want=support.map(x=>key(x.p));const candidates=[...lines.values()].map(l=>({l,mask:want.reduce((s,p,i)=>s|(l.includes(p)?1<<i:0),0)})).filter(x=>x.mask);
 let full=(1<<want.length)-1,dp=new Map([[0,[]]]);for(let m=0;m<1<<want.length;m++){let a=dp.get(m);if(!a)continue;for(let i=0;i<candidates.length;i++){let n=m|candidates[i].mask;if(n===m)continue;let b=dp.get(n);if(!b||b.length>a.length+1)dp.set(n,[...a,i])}}
 return {support,minimumContexts:dp.get(full).length,contexts:dp.get(full).map(i=>candidates[i].l),expectedWitness:'-t²/3'}
}
function main(data){return {compiler:compile(data),verification:verify(data),witness:witness()}}
const fs=require('fs');const p=__dirname+'/toe_20261215_coherent_stream_gauge_results.json';console.log(JSON.stringify(main(JSON.parse(fs.readFileSync(p,'utf8')).emitter),null,2));
