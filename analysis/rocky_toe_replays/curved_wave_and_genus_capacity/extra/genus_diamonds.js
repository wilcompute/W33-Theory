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
 let stats={}, examples={}, n=0, squares=0, upward=0, local_rank2=0;
 for(let i=0;i<all.length;i++){
  let a=all[i], ups=R(14).filter(b=>all[i^(1<<b)].g===a.g+1);
  upward+=ups.length;
  let removals=ups.map(b=>{
   let u=all[i^(1<<b)], keep=new Set(u.f.map(r=>r.join(','))),
       gone=R(a.f.length).filter(f=>!keep.has(a.f[f].join(','))),
       inc=R(21).filter(e=>b<7?labels[e][0]===b:L(...labels[e])===b-7);
   assert(gone.length===3&&inc.length===3);
   assert(u.f.every(r=>inc.every(e=>mod(r[e])===0)));
   let local=echelon(gone.map(f=>[...inc.map(e=>a.f[f][e]),...R(18).map(()=>0)]));
   assert(local[0].length===2);
   local_rank2++;
   return gone;
  });
  for(let k=0;k<ups.length;k++)for(let l=k+1;l<ups.length;l++){
   let b=ups[k],c=ups[l],u=all[i^(1<<b)],v=all[i^(1<<c)],w=all[i^(1<<b)^(1<<c)],rank=a.e[0].length;
   assert(u.e[0].every(r=>contains(a.e,r))&&v.e[0].every(r=>contains(a.e,r)));
   let overlap=rank-echelon([...u.e[0], ...v.e[0]])[0].length;
   assert(overlap===Math.max(0,removals[k].filter(f=>removals[l].includes(f)).length-1));
   let nested=w.e[0].every(r=>contains(u.e,r)&&contains(v.e,r));
   let k2=[a.g,w.g,overlap,nested?'nested':'not nested'].join(':');
   count(stats,k2);examples[k2]??={base:i,b,c};
   if(w.g===a.g+2){assert(nested&&overlap===0); squares++}
   n++;
  }
 }
 assert(upward===47264);
 return {upward,local_rank2,n,squares,stats,examples};
}
console.log(JSON.stringify(run(),null,2));
