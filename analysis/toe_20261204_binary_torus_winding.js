// Standalone Node.js replay
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=(x,n)=>((x%n)+n)%n,assert=(x,s)=>{if(!x)throw Error(s||"assertion")},comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y])),count=(o,k)=>o[k]=(o[k]||0)+1,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),fact=n=>n<2?1:n*fact(n-1);
 function stir(n,k){if(!n)return k===0?1:0;if(k<1||k>n)return 0;return k*stir(n-1,k)+stir(n-1,k-1)}
 function rank(A,p=3){A=A.map(r=>r.map(x=>mod(x,p)));let k=0;for(let j=0;j<A[0].length&&k<A.length;j++){let i=A.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];let u=R(p).find(x=>mod(x*A[k][j],p)===1);A[k]=A[k].map(x=>mod(u*x,p));for(let i=k+1;i<A.length;i++){let c=A[i][j];if(c)for(let l=j;l<A[i].length;l++)A[i][l]=mod(A[i][l]-c*A[k][l],p)}k++}return k}
 let res=[];
 for(let d=2;d<=6;d++){
  let n=2**(d+1)-1,M=2**d-1,pow=R(d).map(i=>2**i),vec=s=>R(d).map(i=>(s>>i)&1);
  function step(a,b){let t=mod(b-a,n),s=t<=M?t:n-t,sg=t<=M?1:-1;return vec(s).map(x=>sg*x)}
  function w(a,b){let v=step(a,b);return [(dot(v,pow)-(b-a))/n,...v.slice(1)]}
  let fs=0,missing=0,hist={},zeroMod3=0,windset=new Map(),through=new Map(),counts={};
  for(let [a,b,c] of comb(R(n),3)){
   let z=w(a,b).map((x,i)=>x+w(b,c)[i]+w(c,a)[i]);assert(z.every(Number.isInteger));
   if(z.every(x=>x===0)){fs++;continue}
   missing++;let s=z.find(x=>x!==0)>0?1:-1;z=z.map(x=>s*x);let k=z.join(",");count(hist,k);windset.set(k,z);if(a===0)count(counts,k);if(z.every(x=>mod(x,3)===0))zeroMod3++;
  }
  let f=R(d+1).map(k=>n*fact(k)*stir(d+1,k+1));assert(fs===f[2]&&missing+fs===n*(n-1)*(n-2)/6&&zeroMod3===0&&rank([...windset.values()])===d);
  let ops=new Set(comb(R(d+1).map(i=>2**i),2).map(([a,b])=>Math.min(b-a,n-b+a)));assert(ops.size===d*(d+1)/2);
  let row={dimension:d,vertices:n,fvector:f,zero_winding_triangles:fs,nonzero_winding_triangles:missing,unoriented_winding_classes:windset.size,wind_hist:hist,rank_mod3:rank([...windset.values()]),blocked_ridges:f[d-1],opposition_edges:n*ops.size,multiplicity:fact(d-1)};
  // Upper bound from tree gauge (all vertex-0 incident cocycle values set zero);
  // lower bound by bad-triangle covering, improve by integer vertex-star counting.
  if(d<=4){
   let char=[];
   for(let j=1;j<3**d;j++){let a=R(d).map(i=>Math.floor(j/3**i)%3);if(a.find(x=>x)!==1)continue;
    let bad=0,bad0=0;for(let [k,z] of windset){if(mod(dot(a,z),3)){bad+=hist[k];bad0+=counts[k]||0}}
    // Any edge belongs to at most n-2 triangles, and actual bad triangle count
    // through each edge may be smaller. Compute exact maximum incidence of bad triangles.
    let max=0,dist={};for(let x=1;x<n;x++){let q=0;for(let y=1;y<n;y++)if(y!==x){let v=w(0,x).map((z,i)=>z+w(x,y)[i]+w(y,0)[i]);if(mod(dot(a,v),3))q++}max=Math.max(max,q);count(dist,q)}
    char.push({character:a,bad_triangles:bad,max_bad_per_edge:max,lower:Math.ceil(bad/max),tree_gauge_upper:bad0,bad_per_edge_at_vertex0:dist})
   }
   row.cocycle_distance_bounds=char;row.global_dX_lower=Math.min(...char.map(x=>x.lower));row.global_dX_upper=Math.min(...char.map(x=>x.tree_gauge_upper));
  }
  res.push(row);
 }
 return {ladder:res,scope:"Exact triangle winding enumeration using integral period lattice basis; dZ=3 on edge CSS codes; dX bounds only, not exact dX for higher dimensions. No higher Pachner coherence proof."}
}
console.log(JSON.stringify(run(),null,2));
