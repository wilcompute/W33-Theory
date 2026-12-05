// Standalone Node.js checks
function extra(){
 const assert=(c,s)=>{if(!c)throw Error(s||"assertion")}, mod=(x,n=3)=>((x%n)+n)%n,range=n=>Array.from({length:n},(_,i)=>i),key=x=>[...x].sort((a,b)=>a-b).join(","),comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y])),count=a=>{let r={};for(let x of a)r[x]=(r[x]||0)+1;return r};
 const D=[1,3,2,6,4,5],tri=v=>v.length<3?[[]]:range(v.length-2).flatMap(k=>{let j=k+1;return tri(v.slice(0,j+1)).flatMap(a=>tri(v.slice(j)).map(b=>[...a,...b,[v[0],v[j],v[v.length-1]]]))});
 const T=tri(D),F=range(7).flatMap(i=>[1,2].map(a=>[[i,mod(i+a,7),mod(i+3,7)]]));
 const tk=t=>t.map(key).sort().join(";");
 function orb(t,g,n){return new Set(range(n).map(i=>tk(t.map(f=>f.map(x=>mod(x*g**i,7)))))).size}
 let orbits={C6:{triangulations:count(T.map(t=>orb(t,3,6))),faces:count(F.map(t=>orb(t,3,6)))},C3:{triangulations:count(T.map(t=>orb(t,2,3))),faces:count(F.map(t=>orb(t,2,3)))}};
 assert(orbits.C6.triangulations[3]===6&&orbits.C6.faces[3]===undefined&&JSON.stringify(orbits.C3.triangulations)===JSON.stringify(orbits.C3.faces));
 // Explicit local finite cyclic-register 2->3 and 1->4 maps.
 const edges=(tets)=>[...new Set(tets.flatMap(t=>comb(t,2).map(key)))].map(e=>e.split(",").map(Number)).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
 function check(old,newt,cs,tree=null){
  const a=edges(old),b=edges(newt),n=Math.max(...b.flat())+1,ix=new Map(b.map((e,i)=>[key(e),i]));
  let C=cs.map(c=>{let z=range(b.length).map(()=>0);for(let [u,v] of c){z[ix.get(key([u,v]))]+=u<v?1:-1}return z});
  let boundary=x=>range(n).map(v=>mod(b.reduce((s,[i,j],k)=>s+x[k]*(v===i?-1:v===j?1:0),0)));
  assert(C.every(z=>boundary(z).every(x=>!x)));
  let oldix=a.map(e=>ix.get(key(e))),newix=b.map((_,j)=>j).filter(j=>!oldix.includes(j)),labels=cs.map(c=>ix.get(key(c[0])));assert(labels.every(j=>newix.includes(j)));
  const pow=n=>3**n, digits=(x,n)=>range(n).map(i=>Math.floor(x/3**i)%3);
  let seen=new Set(),total=pow(a.length+cs.length);
  for(let i=0;i<total;i++){
   let d=digits(i,a.length+cs.length),z=range(b.length).map(()=>0);for(let j=0;j<a.length;j++)z[oldix[j]]=d[j];let q=boundary(z);
   for(let j=0;j<C.length;j++)z=z.map((x,k)=>mod(x+d[a.length+j]*C[j][k]));
   assert(JSON.stringify(q)===JSON.stringify(boundary(z)));let h=z.reduce((s,x,i)=>s+x*3**i,0);seen.add(h);
   assert(labels.every((j,k)=>z[j]===d[a.length+k]));if(tree!==null)assert(boundary(z)[tree]===0)
  }assert(seen.size===total);
  return {old_edges:a,new_edges:b,cycle_columns:C,verified_configurations:total,ancillas:cs.length};
 }
 let p23=check([[0,1,2,3],[0,1,2,4]],[[0,1,3,4],[0,2,3,4],[1,2,3,4]],[[[3,4],[4,0],[0,3]]]);
 let p14=check([[0,1,2,3]],[[0,1,2,4],[0,1,3,4],[0,2,3,4],[1,2,3,4]],[1,2,3].map(i=>[[i,4],[4,0],[0,i]]),4);
 // SU3_L x SU3_R stabilizer of two rank-one L matrices e3 e1^T and e3 e2^T.
 // Work over real matrices by separating real/imag parts of anti-Hermitian traceless generators.
 let gens=[];
 for(let [i,j] of comb(range(3),2)){let a=range(3).map(()=>range(3).map(()=>0)),b=a.map(r=>[...r]);a[i][j]=1;a[j][i]=-1;b[i][j]=b[j][i]=1;gens.push({r:a,i:a.map(r=>r.map(()=>0))},{r:b.map(r=>r.map(()=>0)),i:b})}
 for(let k=0;k<2;k++){let a=range(3).map(()=>range(3).map(()=>0));a[k][k]=1;a[2][2]=-1;gens.push({r:a.map(r=>r.map(()=>0)),i:a})}
 let columns=[];
 for(let side=0;side<2;side++)for(let g of gens){let out=[];for(let col=0;col<2;col++)for(let M of [g.r,g.i])for(let i=0;i<3;i++)for(let j=0;j<3;j++)out.push(side===0?(j===col?M[i][2]:0):-(i===2?M[col][j]:0));columns.push(out)}
 let A=columns[0].map((_,j)=>columns.map(c=>c[j])),rank=0;for(let j=0;j<16;j++){let k=A.findIndex((r,i)=>i>=rank&&Math.abs(r[j])>1e-9);if(k<0)continue;[A[k],A[rank]]=[A[rank],A[k]];let a=A[rank][j];A[rank]=A[rank].map(x=>x/a);for(let i=rank+1;i<A.length;i++){a=A[i][j];A[i]=A[i].map((x,k)=>x-a*A[rank][k])}rank++}assert(rank===12);
 // Holomorphic determinant polarization vanishes for all matrices supported on common row, regardless of family tensor.
 let singletFlat=range(3).flatMap(i=>range(3).map(j=>[i,j])).every(([i,j])=>{let M=range(3).map(()=>range(3).map(()=>0));M[2][i]=M[2][j]=1;return comb(range(3),2).every(([a,b])=>comb(range(3),2).every(([c,d])=>M[a][c]*M[b][d]-M[a][d]*M[b][c]===0))});assert(singletFlat);
 return {orbits,p23,p14,trinification:{stabilizer_real_rank:rank,unbroken_LR_dimension:16-rank,pure_matter_F_flat:singletFlat,vectorlike_D_flat:"choose conjugate equal-norm pairs",scope:"conditional matter-only vacuum; neutral-moduli F terms, actual Wilson spectrum and masses not solved"}};
}
console.log(JSON.stringify(extra(),null,2));
