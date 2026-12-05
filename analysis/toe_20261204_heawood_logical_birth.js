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
 let n=0,stats={},examples={},direct=0;
 for(let i=0;i<all.length;i++)for(let b=0;b<14;b++){let j=i^(1<<b);if(j<i)continue;
  let a=all[i],c=all[j],lo=a.g<=c.g?a:c,hi=a.g<=c.g?c:a,change=hi.g-lo.g,sub=hi.e[0].every(r=>contains(lo.e,r)),k;
  if(change){assert(change===1&&sub);n++;k=`${lo.g}->${hi.g}:nested`;
   // all unchanged faces literally preserved, one new face equals sum of 3 old faces
   let old=lo.f.map(x=>x.join(",")),ne=hi.f.map(x=>x.join(",")),removed=lo.f.filter(x=>!ne.includes(x.join(","))),added=hi.f.filter(x=>!old.includes(x.join(",")));
   assert(removed.length===3&&added.length===1&&added[0].every((v,i)=>v===removed.reduce((s,r)=>s+r[i],0)),"literal face merge");direct++;
  }else{k=`${lo.g}->${hi.g}:`+(sub?"same":"changed");if(!sub){let d=echelon([...a.e[0],...c.e[0]])[0].length-a.e[0].length;assert(d===1);k+=" rank+1"}}
  count(stats,k);if(!(k in examples))examples[k]={before:i,after:j};
 }
 assert(n===47264&&direct===n);
 return {all_rotation_systems:all.length,genus_changing:n,literal_three_face_merges:direct,transition_subspace_census:stats,representative_masks:examples,scope:"Face-chain spans over F3 on oriented Heawood edges; genus-increasing ground spaces contain old CSS code and release two stabilizer constraints. Does not give physical time dynamics or a reversible isometry between unequal ground spaces."};
}
console.log(JSON.stringify(run(),null,2));
