// Node.js exact root/weight enumeration and axis twirl
function run(){
 const assert=(x,s="assertion")=>{if(!x)throw Error(s)},R=n=>Array.from({length:n},(_,i)=>i),mod=(x,n=3)=>((x%n)+n)%n, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y]));
 const cart=(a,n)=>n===0?[[]]:a.flatMap(x=>cart(a,n-1).map(y=>[x,...y])),rank=A=>{A=A.map(a=>[...a]);let k=0;for(let j=0;j<8&&k<A.length;j++){let i=A.findIndex((r,i)=>i>=k&&Math.abs(r[j])>1e-9);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];let v=A[k][j];A[k]=A[k].map(x=>x/v);for(let i=k+1;i<A.length;i++){let c=A[i][j];A[i]=A[i].map((x,l)=>x-c*A[k][l])}k++}return k};
 const roots=[];for(let [i,j] of comb(R(8),2))for(let a of [-2,2])for(let b of [-2,2]){let x=R(8).map(()=>0);x[i]=a;x[j]=b;roots.push(x)}for(let x of cart([-1,1],8))if(x.filter(y=>y===-1).length%2===0)roots.push(x);
 const E=roots.filter(x=>x[0]===x[1]&&x[1]===x[2]),W=roots.filter(x=>x[0]===x[1]&&x[1]-x[2]===2);
 const pos=E.filter(x=>x.find(y=>y)!==undefined&&x.find(y=>y)>0),ps=new Set(pos.map(x=>x.join(","))),S=pos.filter(x=>!pos.some(y=>ps.has(x.map((z,i)=>z-y[i]).join(","))));
 assert(S.length===6&&E.length===72&&W.length===27);
 const er=E.map(x=>S.map(y=>dot(x,y)/4)),wr=W.map(x=>S.map(y=>dot(x,y)/4));assert([...er,...wr].every(r=>r.every(Number.isInteger)));
 let census={},example=null;
 for(let k of cart([0,1,2],6)){
  let rr=E.filter((x,i)=>mod(dot(er[i],k))===0),w=wr.map(x=>mod(dot(x,k))),c=[0,1,2].map(j=>w.filter(i=>i===j).length),key=[rr.length,rank(rr),...c].join(",");census[key]=(census[key]||0)+1;
  if(rr.length===18&&rank(rr)===6&&!example){
   const rootSet=new Set(rr.map(x=>x.join(","))),adj=W.map((x,i)=>R(27).filter(j=>j!==i&&rootSet.has(x.map((a,k)=>a-W[j][k]).join(","))));
   let seen=new Set(),blocks=[];for(let i=0;i<27;i++)if(!seen.has(i)){let q=[i];seen.add(i);for(let a of q)for(let b of adj[a])if(!seen.has(b)){seen.add(b);q.push(b)}blocks.push(q)}
   assert(blocks.length===3&&blocks.every(q=>q.length===9&&q.every(i=>w[i]===w[q[0]])));
   const rootAdj=rr.map((x,i)=>R(rr.length).filter(j=>j!==i&&dot(x,rr[j])!==0));let seenR=new Set(),sizes=[];
   for(let i=0;i<rr.length;i++)if(!seenR.has(i)){let q=[i];seenR.add(i);for(let a of q)for(let b of rootAdj[a])if(!seenR.has(b)){seenR.add(b);q.push(b)}sizes.push(q.length)}assert(sizes.length===3&&sizes.every(x=>x===6));
   example={cocharacter:k,root_components:sizes,blocks:blocks.map(q=>({weight_indices:q,character:w[q[0]],chiral_multiplicity:w[q[0]]===0?9:7,conjugate_multiplicity:w[q[0]]===0?6:4,net:3}))};
  }
 }
 assert(Object.values(census).reduce((s,x)=>s+x,0)===729&&census["18,6,9,9,9"]===240);
 // A4 average of rank2 tensor: cyclic coordinate rotations and even sign flips.
 const M=[[1,2,3],[2,4,5],[3,5,7]],signs=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],A=R(3).map(i=>R(3).map(j=>signs.reduce((s,v)=>s+R(3).reduce((s,k)=>s+v[i]*v[j]*M[(i+k)%3][(j+k)%3],0),0)/12));
 assert(A.every((r,i)=>r.every((x,j)=>x===(i===j?4:0))));
 return {E6_simple_roots:S,order_dividing_three_census:census,trinification:example,tian_yau_character_input:{h21:[9,7,7],h11:[6,4,4],source:"prior repo equivariant Hodge census, not recomputed here"},tetrahedral_axis_average:A,scope:"Root and weight arithmetic, conditional standard-embedding Hodge input, pure matter Higgs comparator only; no complete vacuum, normalized masses or native Hamiltonian."};
}
console.log(JSON.stringify(run(),null,2));
