// Exact Node.js replay
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3, assert=(x,m="assertion")=>{if(!x)throw Error(m)}, count=(c,k)=>c[k]=(c[k]||0)+1;
 const offsets=[0,6,4], labels=R(21).map(i=>[Math.floor(i/3),i%3]), L=(m,d)=>(m+offsets[d])%7, idx=(m,d)=>3*((m%7+7)%7)+d;
 const P=labels.map(([m,d])=>idx(m,(d+1)%3)),Q=labels.map(([m,d])=>idx(L(m,d)-offsets[(d+1)%3],(d+1)%3));
 const inv=p=>R(p.length).map(i=>p.indexOf(i)),Pi=inv(P),Qi=inv(Q);
 function face(b){
  let p=P.map((x,i)=>(b>>labels[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(b>>(7+L(...labels[i]))&1)?Qi[i]:x),c=q.map(x=>p[x]),seen=new Uint8Array(21),fs=[];
  for(let i=0;i<21;i++)if(!seen[i]){let z=R(21).map(()=>0),j=i;while(!seen[j]){seen[j]=1;z[j]++;z[q[j]]--;j=c[j]}fs.push(z)}
  return fs;
 }
 function echelon(rows){
  let a=rows.map(r=>r.map(mod)),k=0,piv=[];
  for(let j=0;j<21&&k<a.length;j++){
   let i=a.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;
   [a[i],a[k]]=[a[k],a[i]];let v=a[k][j];if(v===2)a[k]=a[k].map(x=>mod(2*x));
   for(let i=k+1;i<a.length;i++)if(a[i][j]){let c=a[i][j];for(let l=j;l<21;l++)a[i][l]=mod(a[i][l]-c*a[k][l])}
   piv.push(j);k++;
  }return [a.slice(0,k),piv];
 }
 function contains([a,p],v){v=v.map(mod);for(let i=0;i<p.length;i++){let j=p[i],c=v[j];if(c)for(let k=j;k<21;k++)v[k]=mod(v[k]-c*a[i][k])}return v.every(x=>x===0)}
 let all=R(16384).map(b=>{let f=face(b),e=echelon(f);assert(e[0].length===f.length-1);return {f,e,g:(9-f.length)/2}});
 const inc=b=>R(21).filter(e=>b<7?labels[e][0]===b:L(...labels[e])===b-7);
 const G=echelon(R(14).map(b=>R(21).map(e=>inc(b).includes(e)?b<7?-1:1:0)));
 function removed(a,u){let keep=new Set(u.f.map(r=>r.join(',')));return R(a.f.length).filter(f=>!keep.has(a.f[f].join(',')));}
 function basis(a,u,b,labels){
  let fs=removed(a,u), es=inc(b);
  assert(fs.length===3);
  const r=(labels??fs.slice(0,2)).map(i=>a.f[i]);
  for(let j=0;j<3;j++)for(let k=j+1;k<3;k++){
   const x=es[j],y=es[k],d=mod(r[0][x]*r[1][y]-r[0][y]*r[1][x]);
   if(!d)continue;
   const e=(i,j)=>R(21).map(z=>z===x?mod(i*d):z===y?mod(j*d):0);
   return [e(r[1][y],-r[1][x]),e(-r[0][y],r[0][x])];
  }throw Error('rank');
 }
 const edge=labels.map(([m,d])=>[m,7+L(m,d)]);
 function bfs(b,omit=[]){let d=new Array(14).fill(-1);d[b]=0;let queue=[b];
   for(let u of queue)for(let i of inc(u)){let v=edge[i][0]+edge[i][1]-u;if(d[v]<0&&!omit.includes(v)){d[v]=d[u]+1;queue.push(v);}}
   return d;
 }
 let dist=R(14).map(b=>bfs(b)),n=0,stat={},examples={};
 for(let b=0;b<14;b++)for(let c=b+1;c<14;c++){
   const v=R(14).find(i=>i!==b&&i!==c);
   assert(bfs(v,[b,c]).filter(x=>x>=0).length===12);
 }
 const dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0));
 for(let i=0;i<all.length;i++){
  const a=all[i],ups=R(14).filter(b=>all[i^(1<<b)].g===a.g+1);
  for(let k=0;k<ups.length;k++)for(let l=k+1;l<ups.length;l++){
   const b=ups[k],c=ups[l],u=all[i^(1<<b)],v=all[i^(1<<c)];
   if(removed(a,u).join(',')!==removed(a,v).join(','))continue;
   const B=basis(a,u,b),C=basis(a,v,c);n++;
   // Correct branch v to branch u. Move one shared-edge contribution to u.
   const D=B.map((x,j)=>x.map((z,e)=>mod(z-C[j][e])));
   const rank=echelon([...G[0],...D])[0].length-G[0].length;
   const bs=inc(b),cs=inc(c),shared=cs.filter(e=>bs.includes(e)),remote=cs.filter(e=>!bs.includes(e));
   assert(shared.length===(dist[b][c]===1?1:0));
   let F=D.map(x=>x.slice());
   if(shared.length) F=F.map(x=>x.map((z,e)=>cs.includes(e)?mod(z-x[remote[0]]):z));
   const coeff=remote.map(e=>F.map(x=>x[e])).filter(row=>row.some(Boolean));
   const messages=echelon(coeff)[0].length;
   assert(messages===2-shared.length && coeff.length===messages);
   const W=removed(a,u).slice(0,2).map(r=>a.f[r]);
   assert(B.every((x,j)=>W.every((f,k)=>dot(x,f)===(j===k?1:0))));
   assert(C.every((x,j)=>W.every((f,k)=>dot(x,f)===(j===k?1:0))));
   assert(F.every((x,j)=>contains(G,x.map((z,e)=>mod(z-D[j][e])))));
   // Exact action for all nine syndrome values. Root controls every edge in its
   // star, remote receives one computed neutral qutrit per nonzero remote row.
   for(let j=0;j<3;j++)for(let k=0;k<3;k++){
    let h=R(21).map(()=>0), J=[j,k];
    for(let e of bs)h[e]=dot(F.map(x=>x[e]),J);
    for(let e of remote)h[e]=dot(F.map(x=>x[e]),J);
    let end=C.map(x=>x).map((x,t)=>x.map(z=>mod(z*J[t])));
    assert(contains(G,B[0].map((z,e)=>mod(j*z+k*B[1][e]-end[0][e]-end[1][e]-h[e]))));
   }
   let midpointRows;
   if(dist[b][c]===2){
    const w=R(14).find(x=>dist[x][b]===1&&dist[x][c]===1);
    const ws=inc(w),be=bs.find(e=>ws.includes(e)),ce=cs.find(e=>ws.includes(e));
    let compact;
    for(let bz of bs.filter(e=>e!==be))for(let cz of cs.filter(e=>e!==ce)){
     let x=D.map(row=>row.map((z,e)=>mod(z-(bs.includes(e)?row[bz]:0)-(cs.includes(e)?row[cz]:0))));
     if(x.some(row=>row[be]!==row[ce]))continue;
     compact=x.map(row=>row.map((z,e)=>mod(z-(ws.includes(e)?row[be]:0))));
    }
    assert(compact&&compact.every((row,j)=>contains(G,row.map((z,e)=>mod(z-D[j][e])))));
    const sup=R(21).filter(e=>compact.some(row=>row[e]!==0));assert(sup.length===3);
    midpointRows={midpoint:w,rows:Object.fromEntries(sup.map(e=>[e,compact.map(x=>x[e])]))};
   }
   const key=[a.g,rank,dist[b][c],messages].join(':');
   count(stat,key);examples[key]??={mask:i,root:b,remote:c,
      root_rows:Object.fromEntries(bs.map(e=>[e,F.map(x=>x[e])])),
      remote_rows:Object.fromEntries(remote.map(e=>[e,F.map(x=>x[e])])),midpointRows};
  }
 }
 assert(n===60032);
 return {pair_count:n,columns:['start_genus','old_logical_rank','vertex_distance','neutral_message_rank'],stat,examples};
}
console.log(JSON.stringify(run(),null,2));
