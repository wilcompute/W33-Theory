// Independent finite-field controls for exchange graph, E8 characters and CSS distance.
const p=3,mod=x=>(x%3+3)%3;
const assert=(x,msg)=>{if(!x)throw Error(msg)};
const vec=(d)=>Array.from({length:3**d},(_,n)=>Array.from({length:d},(_,i)=>Math.floor(n/3**i)%3));
const pairs=(d)=>Array.from({length:d},(_,i)=>Array.from({length:d-i-1},(_,j)=>[i,i+j+1])).flat();
const ps=pairs(4),ps5=pairs(5);
const pf=v=>mod(v[0]*v[5]-v[1]*v[4]+v[2]*v[3]);
const add=(a,b)=>a.map((x,i)=>mod(x+b[i]));
const mat=(v)=>Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?0:i<j?v[ps.findIndex(([a,b])=>a===i&&b===j)]:mod(-v[ps.findIndex(([a,b])=>a===j&&b===i)])));
const key=A=>ps.map(([i,j])=>mod(A[i][j]));
const full=v=>{const A=mat(v),B=A.map(r=>r.concat(mod(-r.reduce((x,y)=>x+y,0)))); B.push(B[0].map((_,i)=>i===4?0:mod(-B[i][4])));return B;};
function move(v,i,j,t){
  const A=full(v);
  const B=A.map(r=>r.map((x,k)=>k===i?mod(x+t*(r[i]+r[j])):k===j?mod(x-t*(r[i]+r[j])):x));
  const C=B.map((r,k)=>r.map((x,l)=>k===i?mod(x+t*(B[i][l]+B[j][l])):k===j?mod(x-t*(B[i][l]+B[j][l])):x));
  return key(C);
}
function rank(A){
  A=A.map(r=>r.map(mod));let k=0;
  for(let j=0;j<A[0].length&&k<A.length;j++){
    let i=A.findIndex((r,i)=>i>=k&&r[j]);
    if(i<0)continue;[A[k],A[i]]=[A[i],A[k]];
    A[k]=A[k].map(x=>mod(x*A[k][j]));
    for(i=0;i<A.length;i++)if(i!==k){const c=A[i][j];A[i]=A[i].map((x,l)=>mod(x-c*A[k][l]));}
    k++;
  }return k;
}
function graph(all){
  const vs=vec(6).filter(pf), moves=(all?ps5:[[0,1],[1,2],[2,3],[3,4]]).flatMap(([i,j])=>[1,2].map(t=>[i,j,t]));
  const fixed=vs.filter(v=>moves.every(([i,j,t])=>move(v,i,j,t).join('')===v.join('')));
  const adjacency=new Map(vs.map(v=>[v.join(''),new Set(moves.map(([i,j,t])=>move(v,i,j,t).join('')).filter(w=>w!==v.join('')))]));
  const unseen=new Set(adjacency.keys()),comps=[];
  while(unseen.size){const root=unseen.values().next().value; const q=[root],dist=new Map([[root,0]]);
    for(let i=0;i<q.length;i++)for(const w of adjacency.get(q[i]))if(!dist.has(w)){q.push(w);dist.set(w,dist.get(q[i])+1);}
    q.forEach(w=>unseen.delete(w));
    let invs=[];
    if(fixed.length){
      const K=fixed[0];
      invs=[...new Set(q.map(w=>{const v=w.split('').map(Number);return [pf(v),pf(add(v,K)),rank(mat(add(v,K))),rank(mat(add(v,K.map(x=>mod(-x)))))].join(',');}))];
      assert(invs.length===1,'invariants');
    }
    comps.push({size:q.length,pfaffian:pf(root.split('').map(Number)),invariants:invs});
  }
  return {fixed,components:comps.sort((a,b)=>a.size-b.size)};
}
function exceptional(){
  const C=vec(2).map(([a,b])=>[a,mod(a+b),mod(a-b),b]);
  const coeff=(g,k)=>{
    const [a,b,c,d,t]=g;
    const terms=[[],[],[],[]]; // sum over weights as exact powers of zeta
    for(let j=0;j<4;j++){
      const aa=[a,c,c,0][j],bb=[b,mod(-d),mod(-d),0][j],zz=j===0?t:0;
      if(!aa)for(let i=0;i<3;i++)terms[j].push(mod(bb*i+zz));
    }
    const counts=[Array(3).fill(0),Array(3).fill(0),Array(3).fill(0)];
    for(const tr of terms){for(const x of tr)for(const y of tr)counts[0][mod(x-y)]++;counts[0][0]--;}
    for(const w of C.slice(1)){
      let ex=[0];
      for(let j=0;j<4;j++)if(w[j])ex=ex.flatMap(x=>terms[j].map(y=>mod(x+w[j]*y)));
      ex.forEach(x=>counts[w[0]][x]++);
    }
    return counts[k];
  };
  const gs=vec(5);
  const hist={};
  for(const q of vec(4)){
    const sum=[0,0,0];
    for(const g of gs){const ex=mod(-q.reduce((s,x,i)=>s+x*g[i],0));const c=coeff(g,0);c.forEach((v,i)=>sum[mod(i+ex)]+=v);}
    assert(sum[1]===sum[2]&&(sum[0]-sum[1])%243===0,'character');
    const m=(sum[0]-sum[1])/243;hist[m]=(hist[m]||0)+1;
  }
  assert(hist[14]===1&&hist[8]===8&&hist[1]===8&&hist[0]===64,'character census');
  return {neutral_character_hist:hist,center_dims:[0,1,2].map(k=>coeff([0,0,0,0,0],k)[0])};
}
function code(){
  // A dual logical word extended at the origin is a degree-7 RM word.
  // Independently check a 6-point affine-plane witness via all degree-2 moment sums.
  const points=vec(5);
  const support=points.filter(x=>x[0]!==2&&x.slice(2).every(a=>a===0));
  const moments=vec(5).filter(a=>a.reduce((s,x)=>s+x,0)<=2);
  assert(moments.every(m=>mod(support.reduce((s,x)=>s+(x[0]===0?1:2)*x.reduce((z,a,i)=>z*a**m[i],1),0))===0),'moments');
  // Transversal quartic on 242 sites: test all 81 logical basis inputs with independent nonconstant quadratic polynomials.
  let n=0; const poly=(x,i)=>mod(x[i%5]+2*x[(i+1)%5]*x[(i+2)%5]+x[(i+3)%5]**2);
  for(const l of vec(4)){
    let s=0;
    for(const x of points.slice(1))s+=l.reduce((v,a,i)=>v*mod(a+poly(x,i)),1);
    assert(mod(-s)===mod(l.reduce((v,a)=>v*a,1)),'quartic gate');n++;
  }
  return {extended_dual_witness_weight:support.length,logical_weight:support.length-1,logical_basis_tests:n};
}
const results={adjacent_exchange:graph(false),all_pair_exchange:graph(true),exceptional:exceptional(),quartic_gate:code()};
if(typeof process!=='undefined')console.log(JSON.stringify(results,null,2));
