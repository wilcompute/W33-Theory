// Node standalone
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),m=x=>(x%3+3)%3,dot=(a,b)=>m(a.reduce((s,x,i)=>s+x*b[i],0)),unit=(n,j)=>R(n).map(i=>+(i===j)),add=(a,b,k=1)=>a.map((x,i)=>m(x+k*b[i])),assert=(x,s)=>{if(!x)throw Error(s)},key=A=>A.flat().join(""),zeros=n=>R(n).map(()=>0);
 const E=R(21).map(j=>[Math.floor(j/3),7+(Math.floor(j/3)+[0,6,4][j%3])%7]),ch=[8,11,13,14,16,17,19,20],tree=R(21).filter(j=>!ch.includes(j)),stars=R(14).map(v=>R(21).filter(j=>E[j].includes(v)));
 const lab=R(21).map(i=>[Math.floor(i/3),i%3]),t=[0,6,4],L=(a,d)=>(a+t[d])%7,ix=(a,d)=>3*((a%7+7)%7)+d,P=lab.map(([a,d])=>ix(a,(d+1)%3)),Q=lab.map(([a,d])=>ix(L(a,d)-t[(d+1)%3],(d+1)%3)),inv=p=>R(p.length).map(i=>p.indexOf(i)),Pi=inv(P),Qi=inv(Q);
 function gauge(x){let p=R(14).map(()=>null);p[0]=0;let todo=[0];for(let v of todo)for(let j of tree){let [a,b]=E[j];if(a===v&&p[b]===null){p[b]=m(p[a]+x[j]);todo.push(b)}if(b===v&&p[a]===null){p[a]=m(p[b]-x[j]);todo.push(a)}}return ch.map(j=>m(x[j]-p[E[j][1]]+p[E[j][0]]))}
 const U=R(21).map(j=>gauge(unit(21,j))),restr=f=>ch.map(j=>m(f[j]));
 function faces(bits){let p=P.map((x,i)=>(bits>>lab[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(bits>>(7+L(...lab[i]))&1)?Qi[i]:x),c=q.map(x=>p[x]),seen=new Uint8Array(21),fs=[];for(let i=0;i<21;i++)if(!seen[i]){let z=zeros(21),j=i;while(!seen[j]){seen[j]=1;z[j]++;z[q[j]]--;j=c[j]}fs.push(z)}return fs}
 function rref(A,n){A=A.map(r=>r.map(m));let k=0,p=[];for(let j=0;j<n&&k<A.length;j++){let i=A.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];A[k]=A[k].map(x=>m(x*A[k][j]));for(let i=0;i<A.length;i++)if(i!==k){let c=A[i][j];A[i]=A[i].map((x,j)=>m(x-c*A[k][j]))}p.push(j);k++}return {rows:A.slice(0,k),p}}
 const F=R(16384).map(i=>{let f=faces(i),rr=rref(f.map(restr),8);return {f,rr,g:(9-f.length)/2,key:key(rr.rows)}});
 function move(a,b,v){
  let A=F[a],B=F[b],s=stars[v];
  if(A.g===B.g){
   if(A.key===B.key)return {type:"identity",f:x=>x,back:x=>x};
   const l=A.f.find(f=>s.some(j=>f[j])),n=B.f.find(f=>s.some(j=>f[j])),j=s.find(j=>l[j]&&n[j]);assert(j!==undefined,"pivot");
   const f=restr(l).map(x=>m(x*l[j])),g=restr(n).map(x=>m(x*n[j])),u=U[j].concat(zeros(6));
   return {type:"rank1",f:x=>add(x,u,dot(f,x)-dot(g,x)),back:x=>add(x,u,dot(g,x)-dot(f,x))}
  }
  if(A.g>B.g){let z=move(b,a,v);return {type:"down",f:z.back,back:z.f}}
  let lost=A.f.filter(f=>s.some(j=>f[j])),j=s[0],k=s[1],a00=lost[0][j],a01=lost[0][k],a10=lost[1][j],a11=lost[1][k],d=m(a00*a11-a01*a10);assert(lost.length===3&&d,"rank2");
  let M=[[a11,-a01],[-a10,a00]].map(r=>r.map(x=>m(d*x))),u=U[j],w=U[k],rows=lost.slice(0,2).map(restr),pos=8+2*(A.g-1);
  function shift(x,z,k){let p=M.map(r=>dot(r,z));return add(add(x,u,k*p[0]),w,k*p[1])}
  return {type:"up",f:x=>{let z=x.slice(pos,pos+2),y=x.slice();y.splice(0,8,...shift(x.slice(0,8),z,1));y[pos]=y[pos+1]=0;return y},back:x=>{let z=rows.map(r=>dot(r,x)),y=x.slice();y.splice(0,8,...shift(x.slice(0,8),z,-1));y[pos]=z[0];y[pos+1]=z[1];return y}}
 }
 // 8 data gauge coordinates + 6 reservoir slots; active 8-dimensional fiber.
 const valid=(a,x)=>F[a].rr.rows.every(f=>dot(f,x)===0)&&x.slice(8,8+2*(F[a].g-1)).every(v=>!v);
 const k0=R(8).filter(i=>!F[0].rr.p.includes(i)).map(j=>{let x=unit(14,j);for(let i=0;i<F[0].rr.p.length;i++)x[F[0].rr.p[i]]=m(-F[0].rr.rows[i][j]);return x});
 const I=R(8).map(i=>unit(8,i)),frames=new Array(16384),parent=new Int32Array(16384).fill(-2),pv=new Int8Array(16384),paths=[],q=[0];frames[0]=[...k0,...R(6).map(i=>unit(14,8+i))];parent[0]=-1;
 function coords(a,x){let f=frames[a],A=R(14).map(j=>f.map(v=>v[j]).concat(x[j])),rr=rref(A,8);assert(rr.rows.length===8,"basis");let z=rr.rows.map(r=>r[8]);assert(f[0].every((_,i)=>m(f.reduce((s,v,j)=>s+v[i]*z[j],0))===x[i]),"coordinate");return z}
 // Cache left inverse from rref of transposed physical basis augmented by identity14.
 const inverse=new Array(16384);function makeInv(a){let f=frames[a],A=R(14).map(j=>f.map(v=>v[j]).concat(unit(14,j))),rr=rref(A,8);assert(rr.rows.length===8,"basis");return rr.rows.map(r=>r.slice(8))}
 function getcoords(a,x){let z=inverse[a].map(r=>dot(r,x));return z}
 for(let a of q){inverse[a]=makeInv(a);for(let v=0;v<14;v++){let b=a^(1<<v);if(parent[b]!==-2)continue;let op=move(a,b,v);frames[b]=frames[a].map(op.f);assert(frames[b].every(x=>valid(b,x)),"fiber");parent[b]=a;pv[b]=v;q.push(b)}}
 assert(q.length===16384,"connected");
 function path(a){let p=[];while(parent[a]>=0){p.push(pv[a]);a=parent[a]}return p.reverse()}
 let types={},stats={},gens=new Map(),tested=0;
 for(let a=0;a<16384;a++)for(let v=0;v<14;v++){let b=a^(1<<v);if(b<a)continue;let op=move(a,b,v),f=frames[a].map(op.f);
 assert(f.every(x=>valid(b,x))&&frames[a].every((x,i)=>x.join("")===op.back(f[i]).join("")),"inverse");
 let M=f.map(x=>getcoords(b,x)),k=key(M);types[op.type]=(types[op.type]||0)+1;tested++;
 if(k===key(I)){stats.identity=(stats.identity||0)+1;continue}
 stats.nonidentity=(stats.nonidentity||0)+1;if(!gens.has(k))gens.set(k,{M,a,b,v,path:[...path(a),v,...path(b).reverse()]});
 }
 let G=[...gens.values()],rank1=G.filter(g=>rref(g.M.map((v,j)=>v.map((x,i)=>m(x-I[j][i]))),8).rows.length===1);
 let elem=[];for(let i=0;i<8;i++)for(let j=0;j<8;j++)if(i!==j)for(let c of [1,2]){let T=I.map(v=>v.slice());T[j][i]=c;if(gens.has(key(T)))elem.push({i,j,c,path:gens.get(key(T)).path})}
 return {geometries:q.length,edges:tested,cycle_rank:tested-q.length+1,types,stats,distinct:gens.size,rank_one:rank1.length,elementary_direct:elem,rank1_generators:rank1.slice(0,1500),selected_generators:G.slice(0,1000),scope:"All genus1..4 fiber maps, exact 8-dimensional fixed fiber (14 coordinate embedding); no full GL8 group claim unless generation certificate follows."};
}
console.log(JSON.stringify(run(),null,2));
