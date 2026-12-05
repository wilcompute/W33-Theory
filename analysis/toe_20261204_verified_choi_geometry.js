const fs=require('fs');
function run(w){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),unit=(n,i)=>R(n).map(j=>+(i===j)),wt=a=>a.filter(x=>x).length,assert=(x,m)=>{if(!x)throw Error(m)},zeros=n=>R(n).map(()=>0);
 const E=R(21).map(j=>[Math.floor(j/3),7+(Math.floor(j/3)+[0,6,4][j%3])%7]),ch=[8,11,13,14,16,17,19,20];
 const G=R(14).slice(1).map(i=>E.map(([a,b])=>mod(+(b===i)-+(a===i))));
 function rref(A,n){A=A.map(a=>a.map(mod));let k=0,p=[];for(let j=0;j<n&&k<A.length;j++){let i=A.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];A[k]=A[k].map(x=>mod(x*A[k][j]));for(let i=0;i<A.length;i++)if(i!==k){let c=A[i][j];A[i]=A[i].map((x,j)=>mod(x-c*A[k][j]))}p.push(j);k++}return {rows:A.slice(0,k),p}}
 function kernel(A,n){let B=rref(A,n);return R(n).filter(i=>!B.p.includes(i)).map(j=>{let x=unit(n,j);for(let i=0;i<B.p.length;i++)x[B.p[i]]=mod(-B.rows[i][j]);return x})}
 const L=w.exact_stage_checks.map(s=>s.active_basis.map(v=>R(21).map(j=>ch.includes(j)?v[ch.indexOf(j)]:0)));
 function sparse(a){return a.flatMap((c,i)=>c?[[i,c]]:[])}
 let stages=[];
 for(let i=0;i<24;i++){
  let a=L[i],b=L[i+1],X=[...G.map(v=>v.concat(zeros(21))),...G.map(v=>zeros(21).concat(v)),...a.map((v,j)=>v.concat(b[j]))],Z=kernel(X,42);
  assert(rref(X,42).rows.length===28&&Z.length===14&&X.every(x=>Z.every(z=>dot(x,z)===0)),"Choi CSS");
  // Source syndrome correction table for any error on one measured pair.
  const zx=kernel([...G,...a],21),xx=G,entries=new Map();
  let all=[{x:zeros(21),z:zeros(21)}];for(let j=0;j<21;j++)for(let u=0;u<9;u++)if(u)all.push({x:unit(21,j).map(t=>t*(u%3)),z:unit(21,j).map(t=>t*Math.floor(u/3))});
  const signature=(x,z)=>zx.map(v=>dot(v,x)).concat(xx.map(v=>dot(v,z))).join("");
  for(let {x,z} of all){let key=signature(x,z);assert(!entries.has(key),"distinct single fault Bell syndrome");entries.set(key,{x,z})}
  // Model a fault after SUM(a,b) then Fourier on a: on measurement outcomes error (phase on a, shift on b).
  let bell=0;for(let j=0;j<21;j++)for(let e=1;e<81;e++){
   let xa=e%3,za=Math.floor(e/3)%3,xb=Math.floor(e/9)%3,zb=Math.floor(e/27)%3;
   let x=unit(21,j).map(t=>t*xb),z=unit(21,j).map(t=>t*za),k=signature(x,z),q=entries.get(k);assert(q&&q.x.join("")===x.join("")&&q.z.join("")===z.join(""),"Bell decode");bell++
  }
  // A deterministic complete Choi verification: use 42 independent checks, not just code stabilizers.
  // choose lower-weight basis among rows of Z; weight-bounded cat check count.
  let zWeight=Z.map(wt),xWeight=X.map(wt),catSum=[...zWeight,...xWeight].reduce((s,n)=>s+n,0);
  stages.push({step:i+1,source:w.exact_stage_checks[i].mask,target:w.exact_stage_checks[i+1].mask,resource_X:X.map(sparse),resource_Z:Z.map(sparse),rank_X:28,rank_Z:14,bell_faults:bell,bell_syndromes:entries.size,check_weights:[...xWeight,...zWeight],max_cat:Math.max(...xWeight,...zWeight),cat_data_gates:catSum});
 }
 // Faults in cat preparation: propagate all 2-qutrit Pauli faults, detect with ideal chain equality checks.
 // Fault during equality verification: each pair of cat controls has own target, X errors do not spread to other cat controls.
 let cat=[];
 for(let n of [...new Set(stages.flatMap(s=>s.check_weights))].sort((a,b)=>a-b)){
  let gates=R(n-1).map(i=>[0,i+1]),detected=0,harmless=0,events=0;
  for(let k=0;k<gates.length;k++)for(let e=1;e<81;e++){
   let x=zeros(n),z=zeros(n),[a,b]=gates[k];x[a]=e%3;z[a]=Math.floor(e/3)%3;x[b]=Math.floor(e/9)%3;z[b]=Math.floor(e/27)%3;
   for(let [a,b] of gates.slice(k+1)){x[b]=mod(x[b]+x[a]);z[a]=mod(z[a]-z[b])}
   events++;if(x.some(v=>v!==x[0]))detected++;else harmless++;
  }
  // Initial single-wire prep errors in all cat wires.
  let init=0;for(let j=0;j<n;j++)for(let e=1;e<9;e++){
   let x=unit(n,j).map(t=>t*(e%3));for(let [a,b] of gates)x[b]=mod(x[b]+x[a]);init++;if(x.some(v=>v!==x[0]))detected++;else harmless++;
  }
  cat.push({weight:n,prep_faults:events+init,rejected:detected,accepted_no_correlated_X:harmless});
 }
 return {stages,resource_qutrits:42,source_bell_data_qutrits:21,maximum_cat:Math.max(...stages.map(s=>s.max_cat)),total_bell_faults:stages.reduce((s,v)=>s+v.bell_faults,0),cat_verification:cat,scope:"Postselected offline full CSS Choi verification plus transversal destructive Bell measurement. One Pauli fault total per gadget, ideal classical processing and trusted reset/measurement basis up to local Pauli. No simultaneous input+internal fault guarantee, no threshold, geometry chart externally controlled; full physical Gauss-preserving implementation of cat gates not shown."}
}
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(0,'utf8')).thresholds[0].SUM),null,2));
