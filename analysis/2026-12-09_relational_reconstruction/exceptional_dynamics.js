function dynamics(){
 const ck=(v,m)=>{if(!v)throw Error(m)},mod=x=>(x%3+3)%3,key=a=>a.join(","),sub=(a,b)=>a.map((x,i)=>x-b[i]),neg=a=>a.map(x=>-x),pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
 const W=[[0,0,0,0,0,4]];for(let i=0;i<5;i++)for(let s of [-1,1]){let a=Array(6).fill(0);a[i]=2*s;a[5]=-2;W.push(a)}for(let s=0;s<32;s++)if(!(pop(s)%2))W.push([...Array.from({length:5},(_,i)=>s>>i&1?1:-1),1]);
 const ip=(a,b)=>(3*a.slice(0,5).reduce((s,x,i)=>s+x*b[i],0)+a[5]*b[5])/12;
 const Rm=new Map();for(let a of W)for(let b of W){let r=sub(a,b);if(ip(r,r)===2)Rm.set(key(r),r)}const R=[...Rm.values()],pos=R.filter(a=>a.find(x=>x)>0),ps=new Set(pos.map(key)),S=pos.filter(a=>!pos.some(b=>ps.has(key(sub(a,b)))));
 const A=R.map(r=>S.map(s=>ip(r,s))),L=W.map(w=>S.map(s=>ip(w,s))),dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0));
 const tlist=Array.from({length:729},(_,i)=>Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3)),P=new Map();
 for(let t of tlist){let r=A.map(a=>dot(a,t));if(r.filter(x=>!x).length!==18)continue;let k=r.join(""),k2=r.map(x=>mod(-x)).join("");if(k>k2)continue;if(!P.has(k))P.set(k,{t,r});}
 const points=[...P.values()];ck(points.length===40,"points");
 const F=[[2,-1,-1],[-1,2,-1],[-1,-1,2]],AR=F.flatMap((a,i)=>F.filter((_,j)=>i!==j).map(b=>sub(a,b))),E8=[...R.map(r=>[...r,0,0,0]),...AR.map(r=>[0,0,0,0,0,0,...r]),...W.flatMap(w=>F.flatMap(f=>[[...w,...f],neg([...w,...f])]))];
 const ip8=(a,b)=>ip(a,b)+a.slice(6).reduce((s,x,i)=>s+x*b[i+6],0)/9,phase=(r,t)=>dot(S.map(s=>ip(r,s)),t);
 function components(rs){let seen=new Set(),sizes=[];for(let i=0;i<rs.length;i++)if(!seen.has(i)){let q=[i];seen.add(i);for(let j=0;j<q.length;j++)for(let k=0;k<rs.length;k++)if(!seen.has(k)&&Math.abs(ip8(rs[q[j]],rs[k]))>1e-10){seen.add(k);q.push(k);}sizes.push(q.length);}return sizes.sort((a,b)=>a-b);}
 let singleTypes={},lineTypes={},jointMatter={},lineEnergy={},lineSets=new Set(),lines=[];
 for(let a of points){let fixed=E8.filter(r=>phase(r,a.t)===0),c=components(fixed).join(",");singleTypes[c]=(singleTypes[c]||0)+1;}
 for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(points[i].r.every((x,k)=>x||points[j].r[k])){
  let a=points[i].t,b=points[j].t,ts=[a,b,a.map((x,k)=>mod(x+b[k])),a.map((x,k)=>mod(x-b[k]))],labels=ts.map(t=>{let r=A.map(x=>dot(x,t));return [r.join(""),r.map(x=>mod(-x)).join("")].sort()[0];}).sort(),lk=labels.join(";");if(lineSets.has(lk))continue;lineSets.add(lk);
  let counts=Array(9).fill(0);for(let w of L)counts[dot(w,a)*3+dot(w,b)]++;ck(counts.every(x=>x===3),"joint eigenspaces");jointMatter[counts.join(",")]=(jointMatter[counts.join(",")]||0)+1;
  let fixed=E8.filter(r=>phase(r,a)===0&&phase(r,b)===0),c=components(fixed).join(",");lineTypes[c]=(lineTypes[c]||0)+1;let en={0:8};for(let r of E8){let e=3*ts.filter(t=>phase(r,t)!==0).length;en[e]=(en[e]||0)+1;}lineEnergy[JSON.stringify(en)]=(lineEnergy[JSON.stringify(en)]||0)+1;
  lines.push({a,b});
 }
 ck(lines.length===40,"lines");
 let uniform={0:6};for(let r of R){let e=3*points.filter(p=>phase(r,p.t)!==0).length;uniform[e]=(uniform[e]||0)+1;}
 return {singleE8RootComponentSizes:singleTypes,lineE8RootComponentSizes:lineTypes,joint27EigenMultiplicity:jointMatter,linePositiveHamiltonianEnergyMultiplicity:lineEnergy,allW33AdjointE6EnergyMultiplicity:uniform,lines:lines.length};
}
console.log(JSON.stringify(dynamics(),null,2));
