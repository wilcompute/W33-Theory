// Run after producing generators by the holonomy replay (see report).
const fs=require('fs');
function certify(G){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,unit=i=>R(4).map(j=>+(i===j)),I=R(4).map(unit),lin=(A,v)=>R(4).map(i=>mod(A.reduce((s,x,j)=>s+x[i]*v[j],0))),mul=(A,B)=>B.map(v=>lin(A,v)),key=A=>A.flat().join(""),assert=(x,m)=>{if(!x)throw Error(m)};
 function gauss(A){let B=R(4).map(i=>R(4).map(j=>A[j][i]).concat(unit(i))),det=1,k=0;for(let j=0;j<4;j++){let i=B.findIndex((x,i)=>i>=k&&x[j]);if(i<0){det=0;continue}if(i!==k){[B[i],B[k]]=[B[k],B[i]];det=mod(-det)}det=mod(det*B[k][j]);B[k]=B[k].map(x=>mod(x*B[k][j]));for(let l=0;l<4;l++)if(l!==k){let c=B[l][j];B[l]=B[l].map((x,i)=>mod(x-c*B[k][i]))}k++}return {rank:k,det,inverse:k===4?R(4).map(i=>B.map(x=>x[4+i])):null}}
 const rank1=A=>gauss(A.map((v,j)=>v.map((x,i)=>mod(x-I[j][i])))).rank===1;
 const inv=G.map(g=>gauss(g.M).inverse),ds=G.map(g=>gauss(g.M).det);
 let trans=G.findIndex((g,i)=>rank1(g.M)&&ds[i]===1);assert(trans>=0,"no transvection");
 let A=G[trans].M,keys=new Map([[key(A),[-1,-1]]]),queue=[A],parents=[];
 for(let j=0;j<queue.length;j++){
  let B=queue[j];for(let i=0;i<G.length;i++){
   let C=mul(mul(G[i].M,B),inv[i]),k=key(C);
   if(!keys.has(k)){keys.set(k,[j,i]);queue.push(C)}
  }
 }
 assert(queue.length===1040,"orbit");
 let elementary=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j)for(let x of [1,2]){
  let B=I.map(v=>v.slice());B[j][i]=x;let k=key(B);assert(keys.has(k),"elementary");let conjugating=[];while(keys.get(k)[0]>=0){let [p,g]=keys.get(k);conjugating.push(g);k=key(queue[p])}
  elementary.push({target:[i,j,x],conjugating_generators:conjugating.reverse()});
 }
 const flip=ds.findIndex(x=>x===2);assert(flip>=0,"determinant");
 let min=null;for(let g of G)if(g.M[0].join("")==="1000"&&g.M[1].join("")==="1100"&&(!min||g.path.length<min.path.length))min=g;
 return {transvection_generator:trans,transvection_matrix:A,conjugacy_orbit:queue.length,elementary,determinant_two_generator:flip,determinant_two_matrix:G[flip].M,group_order:80*78*72*54,shortest_direct_fundamental_SUM:min,scope:"All elementary transvections certified, determinant-two element yields GL(4,3); linear reversible Cliffords only."};
}
console.log(JSON.stringify(certify(JSON.parse(fs.readFileSync(0,'utf8'))),null,2));
