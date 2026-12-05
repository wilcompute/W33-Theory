// Standalone Node.js replay
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),assert=(x,m)=>{if(!x)throw Error(m)},count=(o,k)=>o[k]=(o[k]||0)+1,wt=x=>{let n=0;for(;x;x&=x-1)n++;return n},gcd=(a,b)=>b?gcd(b,a%b):a;
 const t=[0,6,4],lab=R(21).map(i=>[Math.floor(i/3),i%3]),L=(m,d)=>(m+t[d])%7,ix=(m,d)=>3*((m%7+7)%7)+d;
 const P=lab.map(([m,d])=>ix(m,(d+1)%3)),Q=lab.map(([m,d])=>ix(L(m,d)-t[(d+1)%3],(d+1)%3)),inv=p=>R(p.length).map(i=>p.indexOf(i)),Pi=inv(P),Qi=inv(Q);
 const E=lab.map(([m,d])=>[m,7+L(m,d)]),stars=R(14).map(v=>R(21).filter(j=>E[j].includes(v)));
 const cycleKey=es=>[...es].sort((a,b)=>a-b).join(",");
 function faces(mask){let p=P.map((x,i)=>(mask>>lab[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(mask>>(7+L(...lab[i]))&1)?Qi[i]:x),c=q.map(x=>p[x]),seen=new Uint8Array(21),fs=[];
  for(let i=0;i<21;i++)if(!seen[i]){let j=i,es=[];while(!seen[j]){seen[j]=1;es.push(j,q[j]);j=c[j]}fs.push(es)}return fs
 }
 const all=R(16384).map(faces),cycles=[...new Set(all.flatMap(fs=>fs.filter(es=>es.length===6).map(cycleKey)))].sort();assert(cycles.length===28,"cycles");
 const F=all.map(fs=>{let id=fs.filter(es=>es.length===6).map(es=>cycles.indexOf(cycleKey(es)));return {g:(9-fs.length)/2,n:id.length,mask:id.reduce((s,x)=>s|(1<<x),0)}});
 let local=[];for(let i=0;i<28;i++){let es=cycles[i].split(",").map(Number),vs=[...new Set(es.flatMap(j=>E[j]))].sort((a,b)=>a-b),vm=vs.reduce((s,v)=>s|(1<<v),0),patterns=[...new Set(R(16384).filter(m=>F[m].mask>>i&1).map(m=>m&vm))];assert(vs.length===6&&patterns.length===2&&(patterns[0]^patterns[1])===vm,"face locality");assert(R(16384).every(m=>!!(F[m].mask>>i&1)===patterns.includes(m&vm)),"projector equality");local.push({edges:es,vertices:vs,rotation_patterns:patterns})}
 let hist={},maxByGenus={};for(let f of F){count(hist,`${f.g}:${f.n}`);maxByGenus[f.g]=Math.max(maxByGenus[f.g]||0,f.n)}
 assert(maxByGenus[1]===7&&maxByGenus[2]===4&&maxByGenus[3]===2&&maxByGenus[4]===0,"max");
 // all shortest six-hop paths between flat masks, classify by auxiliary overlap exponent.
 const flat=R(16384).filter(m=>F[m].n===7),pairs=[];
 let denom=60n**5n; // lcm of 1..6, all nonflat deficits 3..7 => use 420^5 instead
 denom=420n**5n;
 for(let a of flat)for(let b of flat)if(a<b&&wt(a^b)===6){
  let diff=a^b,coeff={},paths=0;
  function walk(m,left,prod,K){if(!left){paths++;let p=denom/prod;assert(denom%prod===0n,"rational denominator");coeff[K]=(coeff[K]||0n)+p;return}
   for(let x=left;x;x&=x-1){let bit=x&-x,next=m^bit,dk=wt(F[m].mask^F[next].mask);walk(next,left^bit,prod*BigInt(next===b?1:7-F[next].n),K+dk)}
  }
  walk(a,diff,1n,0);assert(paths===720,"paths");
  let reduced={};for(let [k,v] of Object.entries(coeff)){let d=gcd(v,denom);reduced[k]=[String(v/d),String(denom/d)]}pairs.push({a,b,coeff:reduced})
 }
 assert(pairs.length===56&&pairs.every(p=>JSON.stringify(p.coeff)===JSON.stringify(pairs[0].coeff)),"equal path weights");
 const sum=Object.values(pairs[0].coeff).reduce((s,[a,b])=>s+Number(a)/Number(b),0);
 let examples=[];for(let h of [.05,.1,.2,.5,1]){let Delta=1,eps=(Math.sqrt(Delta**2+4*h*h)-Delta)/2,c=Math.sqrt((1+Delta/Math.sqrt(Delta**2+4*h*h))/2),s=Object.entries(pairs[0].coeff).reduce((s,[k,[a,b]])=>s+Number(a)/Number(b)*c**Number(k),0);examples.push({h,eps,aux_overlap:c,geometry_gap:3*eps,logical_violation_gap:2*eps,coefficient_over_epsilon_minus5:s})}
 return {hex_cycles:cycles.length,local_projectors:local,genus_hex_histogram:hist,maxByGenus,flat_masks:flat,unperturbed_flat_code_degeneracy:144,geometry_gap_over_epsilon:3,syndrome_gap_over_epsilon:2,adiabatic_projected_six_hop_coefficients:pairs[0].coeff,coefficient_without_overlap:sum,examples,scope:"Exact static auxiliary ground energies; six-hop coefficient only in projection onto auxiliary ground state band at each geometry and zero flux, not full microscopic higher-order elimination."};
}
console.log(JSON.stringify(run(),null,2));
