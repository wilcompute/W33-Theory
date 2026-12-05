// Node.js standalone replay
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),eq=(a,b)=>a.every((x,i)=>x===b[i]),assert=(x,s="assertion")=>{if(!x)throw Error(s)},count=(o,k)=>o[k]=(o[k]||0)+1;
 const t=[0,6,4],lab=R(21).map(i=>[Math.floor(i/3),i%3]),L=(m,d)=>(m+t[d])%7,ix=(m,d)=>3*((m%7+7)%7)+d;
 const P=lab.map(([m,d])=>ix(m,(d+1)%3)),Q=lab.map(([m,d])=>ix(L(m,d)-t[(d+1)%3],(d+1)%3)),inv=p=>R(p.length).map(i=>p.indexOf(i)),Pi=inv(P),Qi=inv(Q);
 const edges=lab.map(([m,d])=>[m,7+L(m,d)]),stars=R(14).map(v=>R(21).filter(j=>edges[j].includes(v)));
 let par=R(14),root=i=>{while(par[i]!==i)i=par[i];return i},tree=[],ch=[];
 edges.forEach(([a,b],i)=>{let x=root(a),y=root(b);if(x===y)ch.push(i);else{tree.push(i);par[x]=y}});
 const unit=(n,i)=>R(n).map(j=>+(i===j));
 function gauge(x){let p=R(14).map(()=>null);p[0]=0;let todo=[0];for(let v of todo)for(let j of tree){let [a,b]=edges[j];if(a===v&&p[b]===null){p[b]=mod(p[a]+x[j]);todo.push(b)}if(b===v&&p[a]===null){p[a]=mod(p[b]-x[j]);todo.push(a)}}assert(todo.length===14);return ch.map(j=>mod(x[j]-p[edges[j][1]]+p[edges[j][0]]))}
 const U=R(21).map(j=>gauge(unit(21,j)));
 function faces(bits){let p=P.map((x,i)=>(bits>>lab[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(bits>>(7+L(...lab[i]))&1)?Qi[i]:x),c=q.map(x=>p[x]),seen=new Uint8Array(21),fs=[];
  for(let i=0;i<21;i++)if(!seen[i]){let z=R(21).map(()=>0),j=i;while(!seen[j]){seen[j]=1;z[j]++;z[q[j]]--;j=c[j]}fs.push(z)}return fs
 }
 function rref(A){A=A.map(r=>r.map(mod));let k=0,p=[];for(let j=0;j<8&&k<A.length;j++){let i=A.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];A[k]=A[k].map(x=>mod(x*A[k][j]));for(let i=0;i<A.length;i++)if(i!==k){let c=A[i][j];A[i]=A[i].map((x,j)=>mod(x-c*A[k][j]))}p.push(j);k++}return {rows:A.slice(0,k),p}}
 function kernel(E){return R(8).filter(i=>!E.p.includes(i)).map(j=>{let x=unit(8,j);for(let i=0;i<E.p.length;i++)x[E.p[i]]=mod(-E.rows[i][j]);return x})}
 const F=R(16384).map(i=>{let f=faces(i),rr=rref(f.map(z=>ch.map(j=>z[j])));return {f,rr,g:(9-f.length)/2,K:kernel(rr)}}),ok=(m,x)=>F[m].rr.rows.every(row=>mod(dot(row,x))===0);
 const linear=(cols,x)=>cols[0].map((_,i)=>mod(cols.reduce((s,c,j)=>s+c[i]*x[j],0)));
 const add=(a,b,k=1)=>a.map((x,i)=>mod(x+k*b[i]));
 const restrict=f=>ch.map(j=>f[j]),subspaceEqual=(a,b)=>JSON.stringify(F[a].rr.rows)===JSON.stringify(F[b].rr.rows);
 function move(a,b,v){const A=F[a],B=F[b],s=stars[v];
  if(A.g===B.g){
   if(subspaceEqual(a,b))return {type:"same_identity",f:x=>x,back:x=>x};
   const l=A.f.filter(f=>s.some(j=>f[j])),m=B.f.filter(f=>s.some(j=>f[j]));assert(l.length===2&&m.length===2,"rank1");
   let j=s.find(j=>l[0][j]&&m[0][j]);assert(j!==undefined,"common pivot");
   const f=restrict(l[0]).map(x=>mod(x*l[0][j])),g=restrict(m[0]).map(x=>mod(x*m[0][j])),u=U[j].concat(0,0);
   const go=(x,f,g)=>add(x,u,mod(dot(f,x)-dot(g,x)));
   return {type:"same_transvection",f:x=>go(x,f,g),back:x=>go(x,g,f)};
  }
  if(A.g>B.g){let m=move(b,a,v);return {type:"down",f:m.back,back:m.f}}
  assert(A.g===1&&B.g===2);
  let lost=A.f.filter(f=>s.some(j=>f[j]));assert(lost.length===3,"rank2");let j=s[0],k=s[1],a00=lost[0][j],a01=lost[0][k],a10=lost[1][j],a11=lost[1][k],det=mod(a00*a11-a01*a10);assert(det);
  let M=[[a11,-a01],[-a10,a00]].map(r=>r.map(x=>mod(det*x))),u=U[j],w=U[k],rows=lost.slice(0,2).map(restrict);
  const shift=(x,z,sign)=>{let p=M.map(r=>mod(dot(r,z)));return add(add(x,u,sign*p[0]),w,sign*p[1])};
  return {type:"up",f:x=>shift(x.slice(0,8),x.slice(8),1).concat(0,0),back:x=>{let z=rows.map(r=>mod(dot(r,x)));return shift(x.slice(0,8),z,-1).concat(z)}}
 }
 let paths=new Map([[0,[]]]),frames=new Map([[0,[...F[0].K.map(x=>x.concat(0,0)),...R(2).map(i=>unit(10,8+i))]]]),Qb=[0],allEdges=[],types={};
 for(let a of Qb)for(let v=0;v<14;v++){let b=a^(1<<v);if(F[b].g>2)continue;let m=move(a,b,v),old=frames.get(a),next=old.map(m.f);
  assert(next.every(x=>ok(b,x)&&(F[b].g===1||x.slice(8).every(x=>x===0))),`valid ${a},${b}`);assert(old.every((x,i)=>eq(x,m.back(next[i]))),"inverse");
  if(!frames.has(b)){frames.set(b,next);paths.set(b,[...paths.get(a),v]);Qb.push(b)}
  if(a<b){allEdges.push([a,b,v,m]);count(types,m.type)}
 }
 assert(Qb.length===912);
 // Each frame is an isomorphism from 4 ternary digits to the code+reservoir fiber.
 const vecs=R(81).map(k=>R(4).map(i=>Math.floor(k/3**i)%3)),enc=x=>x.reduce((s,v,i)=>s+v*3**i,0);
 let dictionaries=new Map();for(let [a,B] of frames){let d=new Map(vecs.map(x=>[linear(B,x).join(""),x]));assert(d.size===81);dictionaries.set(a,d)}
 let gens=new Map(),cycleStats={},identity=R(4).map(i=>unit(4,i)),key=M=>M.flat().join("");
 for(let [a,b,v,m] of allEdges){let M=frames.get(a).map(m.f).map(x=>dictionaries.get(b).get(x.join("")));assert(M.every(Boolean));let k=key(M);if(k===key(identity)){count(cycleStats,"identity");continue}
  count(cycleStats,"nonidentity");if(!gens.has(k))gens.set(k,{M,path:[...paths.get(a),v,...paths.get(b).slice().reverse()],a,b,v});
 }
 let G=[...gens.values()];const trans=(M,k)=>enc(linear(M,vecs[k]));
 let orbit=new Map([[1+81*3,[]]]),queue=[1+81*3],actions=G.map(g=>R(81).map(i=>trans(g.M,i)));
 for(let s of queue){let x=s%81,y=Math.floor(s/81);for(let i=0;i<G.length;i++){let a=actions[i][x],b=actions[i][y],n=a+81*b;if(!orbit.has(n)){orbit.set(n,[s,i]);queue.push(n)}}}
 const target=1+81*4;let witness=null;
 if(orbit.has(target)){let ids=[],s=target;while(orbit.get(s).length){let [p,i]=orbit.get(s);ids.push(i);s=p}ids.reverse();let path=ids.flatMap(i=>G[i].path);let reduced=[];for(let v of path){if(reduced.at(-1)===v)reduced.pop();else reduced.push(v)}let M=identity,mask=0;for(let v of reduced){let b=mask^(1<<v),m=move(mask,b,v);M=M.map(x=>dictionaries.get(b).get(m.f(linear(frames.get(mask),x)).join("")));mask=b}assert(mask===0&&eq(M[0],unit(4,0))&&eq(M[1],[1,1,0,0]));witness={generator_ids:ids,loop:reduced,steps:reduced.length,columns:M,genus_path:reduced.reduce((o,v)=>{let n=o.at(-1).mask^(1<<v);o.push({mask:n,g:F[n].g});return o},[{mask:0,g:1}])}}
 let clean={};for(let s of queue){let a=vecs[s%81],b=vecs[Math.floor(s/81)];if(a.slice(2).every(x=>!x)&&b.slice(2).every(x=>!x))count(clean,"clean_ordered_pairs")}
 return {component_vertices:Qb.length,undirected_edges:allEdges.length,edge_types:types,cycle_rank:allEdges.length-Qb.length+1,fundamental_edge_cycles:cycleStats,distinct_nonidentity_generators:G.length,ordered_pair_orbit:queue.length,clean_pair_orbit:clean.clean_ordered_pairs,witness,root_basis:F[0].K,chords:ch,scope:"Explicit local rank-one transport choice, two clean reservoir qutrits for flat charts; no fault-tolerance or canonical connection. Orbit of ordered independent pair, not full GL4 order."};
}
console.log(JSON.stringify(run(),null,2));
