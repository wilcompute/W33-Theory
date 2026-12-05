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
 function quotient(v){
  v=v.map(mod);
  for(let i=0;i<G[1].length;i++){
   let j=G[1][i],c=v[j];
   if(c)for(let k=j;k<21;k++)v[k]=mod(v[k]-c*G[0][i][k]);
  }
  return v.reduceRight((a,x)=>a*3+x,0);
 }
 const wgt=m=>{let k=0;while(m){m&=m-1;k++}return k;};
 const db=new Map(), vec=R(21).map(()=>0);
 function visit(i,s,m){
  let q=quotient(vec);
  if(!db.has(q))db.set(q,new Set());
  db.get(q).add(m);
  if(s===4)return;
  for(let j=i;j<21;j++){
   vec[j]=1;visit(j+1,s+1,m|(1<<j));vec[j]=2;visit(j+1,s+1,m|(1<<j));vec[j]=0;
  }
 }
 visit(0,0,0);
 let stats={}, exam={}, n=0, cache=new Map();
 for(let i=0;i<all.length;i++){
  let a=all[i], ups=R(14).filter(b=>all[i^(1<<b)].g===a.g+1);
  for(let k=0;k<ups.length;k++)for(let l=k+1;l<ups.length;l++){
   let b=ups[k],c=ups[l],u=all[i^(1<<b)],v=all[i^(1<<c)],w=all[i^(1<<b)^(1<<c)];
   let rb=removed(a,u),rc=removed(a,v);
   if(rb.join(',')!==rc.join(','))continue;
   const B=basis(a,u,b),C=basis(a,v,c);
   const diff=B.map((t,k)=>t.map((x,j)=>mod(x-C[k][j])));
   assert(diff.every(t=>a.f.every(f=>mod(t.reduce((s,x,j)=>s+x*f[j],0))===0)));
   const rk=echelon([...G[0],...diff])[0].length-G[0].length;
   const star=[...inc(b),...inc(c)].reduce((s,x)=>s|(1<<x),0);
   const qa=quotient(diff[0]),qb=quotient(diff[1]),ck=[b,c,qa,qb].join(',');
   if(!cache.has(ck)){
    const aa=[...db.get(qa)],bb=[...db.get(qb)], bs=inc(b).reduce((s,x)=>s|(1<<x),0),cs=inc(c).reduce((s,x)=>s|(1<<x),0);
    let global=99,near=99,one=99;
    for(let x of aa)for(let y of bb){
     let mask=x|y, wt=wgt(mask);
     global=Math.min(global,wt);
     if(!(mask&~star))near=Math.min(near,wt);
     if(!(mask&~bs)||!(mask&~cs))one=Math.min(one,wt);
    }
    assert(near<=4&&one===99);
    cache.set(ck,[near,global]);
   }
   const [near,global]=cache.get(ck);
   const k2=[a.g,w.g,rk,near,global].join(':');
   count(stats,k2);exam[k2]??={i,b,c};n++;
  }
 }
 assert(n===60032);
 return {n,classes:db.size,stats,examples:exam};
}
console.log(JSON.stringify(run(),null,2));
