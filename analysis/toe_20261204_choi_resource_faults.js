const fs=require('fs');
function audit(D){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),zero=n=>R(n).map(()=>0),assert=(x,m)=>{if(!x)throw Error(m)},wt=x=>x.filter(v=>v).length;
 function rref(A,n){A=A.map(a=>a.slice());let k=0,p=[];for(let j=0;j<n&&k<A.length;j++){let i=A.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];A[k]=A[k].map(x=>mod(x*A[k][j]));for(let i=0;i<A.length;i++)if(i!==k){let c=A[i][j];A[i]=A[i].map((x,j)=>mod(x-c*A[k][j]))}p.push(j);k++}return {rows:A.slice(0,k),p}}
 function gate(x,z,[a,b,c]){x[b]=mod(x[b]+c*x[a]);z[a]=mod(z[a]-c*z[b])}
 function inject(n,gates,after,terms){let x=zero(n),z=zero(n);for(let [j,a,b] of terms){x[j]=a;z[j]=b}for(let g of gates.slice(after))gate(x,z,g);return [x,z]}
 function two(e,a,b){return [[a,e%3,Math.floor(e/3)%3],[b,Math.floor(e/9)%3,Math.floor(e/27)%3]]}
 let stages=[];
 for(let s of D.stages){
  let dense=a=>R(42).map(i=>a.find(([j])=>j===i)?.[1]||0),X=s.X.map(dense),Z=s.Z.map(dense),rr=rref(X,42),gs=[];
  for(let i=0;i<rr.p.length;i++)for(let j=0;j<42;j++)if(!rr.p.includes(j)&&rr.rows[i][j])gs.push([rr.p[i],j,rr.rows[i][j]]);
  assert(rr.p.length===28&&rref(Z,42).p.length===14,"rank");
  for(let i=0;i<rr.p.length;i++){let x=zero(42);x[rr.p[i]]=1;let z=zero(42);for(let g of gs)gate(x,z,g);assert(x.join("")===rr.rows[i].join(""),"preparation map")}
  let detected=0,accepted=0,maxSpread=0;
  function test(x,z){maxSpread=Math.max(maxSpread,wt(x.map((a,i)=>a||z[i])));if(X.some(v=>dot(v,z))||Z.some(v=>dot(v,x)))detected++;else {assert(rref([...X,x],42).p.length===28&&rref([...Z,z],42).p.length===14,"undetected logical");accepted++}}
  for(let k=0;k<gs.length;k++)for(let e=1;e<81;e++)test(...inject(42,gs,k+1,two(e,gs[k][0],gs[k][1])));
  for(let j=0;j<42;j++)for(let e=1;e<9;e++)test(...inject(42,gs,0,[[j,e%3,Math.floor(e/3)]]));
  stages.push({step:s.step,preparation_SUM_gates:gs.length,preparation_pivots:rr.p,gates:gs,detected,accepted_stabilizer:accepted,maxSpread})
 }
 let cats=[];
 for(let n of [...new Set(D.stages.flatMap(s=>[...s.X,...s.Z].map(a=>a.length)))].sort((a,b)=>a-b)){
  let gates=[];for(let i=0;i<n-1;i++){gates.push([i,n+i,1],[i+1,n+i,2])}
  let accepted=0,rejected=0,maxSpread=0;function test(x){if(x.slice(n).some(v=>v)){rejected++;return}accepted++;let z=x.slice(0,n),w=Math.min(...[0,1,2].map(c=>z.filter(x=>x!==c).length));maxSpread=Math.max(maxSpread,w);assert(w<=1,"cat verification fault")}
  for(let k=0;k<gates.length;k++)for(let e=1;e<81;e++)test(inject(2*n-1,gates,k+1,two(e,gates[k][0],gates[k][1]))[0]);
  for(let j=0;j<2*n-1;j++)for(let e=1;e<9;e++)test(inject(2*n-1,gates,0,[[j,e%3,Math.floor(e/3)]])[0]);
  cats.push({n,accepted,rejected,maxSpread})
 }
 return {stages,cat_verification_faults:cats,total_resource_preparation_faults:stages.reduce((s,x)=>s+x.detected+x.accepted_stabilizer,0),total_cat_verification_faults:cats.reduce((s,x)=>s+x.accepted+x.rejected,0),total_rejected:stages.reduce((s,x)=>s+x.detected,0),maximum_prep_error_spread:Math.max(...stages.map(x=>x.maxSpread)),scope:"Offline resource prep plus ideal full stabilizer verification, or one fault during cat equality verification with initially ideal cat. Separate single-fault cases, not simultaneous faults. Cat measurement uses separate control per resource wire; one fault in a coupling affects at most one resource wire."};
}
console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(0,'utf8'))),null,2));
