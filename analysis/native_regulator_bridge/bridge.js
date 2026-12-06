function bridge(){
 const m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},v=i=>Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3),idx=a=>a.reduce((s,x,i)=>s+m(x)*3**i,0),dot=(a,b)=>m(a.reduce((s,x,i)=>s+x*b[i],0)),can=i=>{let a=v(i),k=a.find(Boolean);return idx(a.map(x=>k*x))};
 let pts=[...new Set(Array.from({length:80},(_,i)=>can(i+1)))],iso=pts.filter(i=>dot(v(i),v(i))===0),planes=new Map();for(let i of iso)for(let j of iso)if(i<j&&dot(v(i),v(j))===0){let p=[...new Set(Array.from({length:9},(_,k)=>idx(v(i).map((x,l)=>x*(k%3)+v(j)[l]*Math.floor(k/3)))))].sort((a,b)=>a-b);planes.set(p.join(","),p)}
 const pl=[...planes.values()],ix=new Map(pl.map((p,i)=>[p.join(","),i])),ps=[];function perm(a,i){if(i===4){ps.push(a.slice());return}for(let j=i;j<4;j++){[a[i],a[j]]=[a[j],a[i]];perm(a,i+1);[a[i],a[j]]=[a[j],a[i]]}}perm([0,1,2,3],0);let G=[],H=[];const parity=s=>s.toString(2).split("1").length%2===1;
 for(let p of ps)for(let s=0;s<8;s++){let f=pl.map(q=>ix.get(q.map(x=>idx(p.map((j,i)=>v(x)[j]*(s>>i&1?-1:1)))).sort((a,b)=>a-b).join(",")));G.push({p,s,f});if(parity(s))H.push(f)}
 const stab=G.filter(g=>g.f[0]===0),orbit=[...new Set(H.map(f=>f[0]))];ok(stab.length===24&&new Set(stab.map(g=>g.p.join(""))).size===24,"stabilizer");ok(H.length===96,"tomotope");
 // a single glue line corresponds to a projective signed-support face (weight 3); verify its action agrees with incidence face permutation under all 192 elements.
 let tests=0;for(let {p,s,f} of G)for(let x of iso){let y=can(idx(p.map((j,i)=>v(x)[j]*(s>>i&1?-1:1)))),a=pl.flatMap((r,i)=>r.includes(x)?[f[i]]:[]).sort(),b=pl.flatMap((r,i)=>r.includes(y)?[i]:[]).sort();ok(a.join()===b.join(),"incidence equivariance");tests++}
 return {completionStabilizerOrder:stab.length,stabilizerPermutationProjection:24,evenSignSubgroupOrder:H.length,evenSignOrbit:orbit,evenSignStabilizer:H.filter(f=>f[0]===0).length,stabilizerOddSigns:stab.filter(g=>!parity(g.s)).length,faceIncidenceEquivarianceTests:tests};
}
console.log(JSON.stringify(bridge(),null,2));
