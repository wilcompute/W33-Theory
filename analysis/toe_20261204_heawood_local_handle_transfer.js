// Standalone Node.js replay
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,assert=(x,s="assertion")=>{if(!x)throw Error(s)},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 const t=[0,6,4],lab=R(21).map(i=>[Math.floor(i/3),i%3]),L=(m,d)=>(m+t[d])%7,ix=(m,d)=>3*((m%7+7)%7)+d;
 const P=lab.map(([m,d])=>ix(m,(d+1)%3)),Q=lab.map(([m,d])=>ix(L(m,d)-t[(d+1)%3],(d+1)%3)),inv=p=>R(p.length).map(i=>p.indexOf(i)),Pi=inv(P),Qi=inv(Q);
 const edges=lab.map(([m,d])=>[m,7+L(m,d)]),stars=R(14).map(v=>R(21).filter(j=>edges[j].includes(v)));
 function faces(bits){let p=P.map((x,i)=>(bits>>lab[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(bits>>(7+L(...lab[i]))&1)?Qi[i]:x),c=q.map(x=>p[x]),seen=new Uint8Array(21),fs=[];
  for(let i=0;i<21;i++)if(!seen[i]){let z=R(21).map(()=>0),j=i;while(!seen[j]){seen[j]=1;z[j]++;z[q[j]]--;j=c[j]}fs.push(z)}return fs
 }
 let F=R(16384).map(faces),total=0,tests=0,byVertex=R(14).map(()=>0),sameCheck=0,localCompatible=0,localIncompatible=0,example=null;
 for(let a=0;a<F.length;a++)for(let v=0;v<14;v++){let b=a^(1<<v);if(b<a)continue;let old=F[a],ne=F[b];if(old.length===ne.length)continue;if(old.length<ne.length)[old,ne]=[ne,old];
  let keys=new Set(ne.map(x=>x.join(","))),lost=old.filter(x=>!keys.has(x.join(","))),newf=ne.filter(x=>!old.some(y=>y.join(",")===x.join(",")));assert(lost.length===3&&newf.length===1);
  const e=stars[v],pick=e.slice(0,2),A=lost.slice(0,2).map(f=>pick.map(j=>mod(f[j]))),det=mod(A[0][0]*A[1][1]-A[0][1]*A[1][0]);
  assert(det!==0,"local syndrome inverse");const J=[[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]].map(r=>r.map(x=>mod(det*x)));
  assert(ne.every(f=>pick.every(j=>mod(f[j])===0)),"new checks unaffected");
  for(let s of [0,1,2])for(let t of [0,1,2]){let u=J.map(r=>mod(dot(r,[s,t]))),y=lost.map(f=>mod(dot(pick.map(j=>f[j]),u)));assert(y[0]===s&&y[1]===t&&y[2]===mod(-s-t));tests++}
  total++;byVertex[v]++;if(!example)example={from:a,to:b,vertex:v,localEdges:pick,A,J,lostFaceRows:lost,newFaceRow:newf[0]};
 }
 assert(total===47264&&tests===425376);
 // In the full physical space the controlled SUM copy stores two syndromes and their
 // inverse local edge shifts reset them. These are basis permutations, hence coherent.
 // On a three-state flux coordinate x, local controlled addition is a qutrit Clifford.
 return {genus_changing_moves:total,syndrome_pairs_checked:tests,per_vertex:byVertex,example,local_shift_support:2,ancilla_qutrits:2,scope:"Exact gauge-invariant code deformation for genus-changing moves with two clean ancillas; not a unitary between unequal ground spaces; not circuit-level fault-tolerance or globally flat transport across arbitrary paths."}
}
console.log(JSON.stringify(run(),null,2));
