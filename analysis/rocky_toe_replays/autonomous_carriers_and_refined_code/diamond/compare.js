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
 let flat=0, rel={}, examples={}, up=0,comp={};
 for(let i=0;i<all.length;i++){
  let a=all[i], ups=R(14).filter(b=>all[i^(1<<b)].g===a.g+1);
  for(let k=0;k<ups.length;k++)for(let l=k+1;l<ups.length;l++){
   let b=ups[k],c=ups[l],u=all[i^(1<<b)],v=all[i^(1<<c)],w=all[i^(1<<b)^(1<<c)];
   let rb=removed(a,u),rc=removed(a,v);
   if(w.g===a.g+2){
    const br=rb.filter(x=>!rc.includes(x)).slice(0,2), cr=rc.filter(x=>!rb.includes(x)).slice(0,2);
    const B=basis(a,u,b,br),C=basis(a,v,c,cr);
    const poly=f=>f.join(',');
    const br2=br.map(x=>v.f.findIndex(f=>poly(f)===poly(a.f[x])));
    const cr2=cr.map(x=>u.f.findIndex(f=>poly(f)===poly(a.f[x])));
    assert(br2.every(x=>x>=0)&&cr2.every(x=>x>=0));
    assert(JSON.stringify(B)===JSON.stringify(basis(v,w,b,br2)));
    assert(JSON.stringify(C)===JSON.stringify(basis(u,w,c,cr2)));
    const pairing=(A,fs)=>fs.map(f=>A.map(t=>mod(t.reduce((s,x,j)=>s+x*a.f[f][j],0))));
    assert(JSON.stringify(pairing(B,cr))==='[[0,0],[0,0]]');
    assert(JSON.stringify(pairing(C,br))==='[[0,0],[0,0]]');
    flat++;
   }
   if(rb.join(',')!==rc.join(','))continue;
   const B=basis(a,u,b),C=basis(a,v,c);
   const diff=B.map((t,k)=>t.map((x,j)=>mod(x-C[k][j])));
   assert(diff.every(t=>a.f.every(f=>mod(t.reduce((s,x,j)=>s+x*f[j],0))===0)));
   const rk=echelon([...G[0],...diff])[0].length-G[0].length;
   let key=[a.g,w.g,rk].join(':'); count(rel,key); examples[key]??={i,b,c,diff}; up++;
  }
 }
 assert(flat===15904&&up===60032);
 return {flat,up,relative_homology_rank:rel,examples};
}
console.log(JSON.stringify(run(),null,2));
