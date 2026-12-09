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
 return {W,R,S,F,E8,linesData:lines,singleE8RootComponentSizes:singleTypes,lineE8RootComponentSizes:lineTypes,joint27EigenMultiplicity:jointMatter,linePositiveHamiltonianEnergyMultiplicity:lineEnergy,allW33AdjointE6EnergyMultiplicity:uniform,lines:lines.length};
}

function triality(d){
 const ck=(v,m)=>{if(!v)throw Error(m)},mod=x=>(x%3+3)%3,key=x=>x.join(","),ip=(a,b)=>(3*a.slice(0,5).reduce((s,x,i)=>s+x*b[i],0)+a[5]*b[5])/12,ip8=(a,b)=>ip(a,b)+a.slice(6).reduce((s,x,i)=>s+x*b[i+6],0)/9,phase=(r,t)=>mod(d.S.reduce((s,a,i)=>s+ip(r,a)*t[i],0)),add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),rs=new Set(d.E8.map(key));
 const triples=[];for(let i=0;i<27;i++)for(let j=i;j<27;j++)for(let k=j;k<27;k++)if(add(add(d.W[i],d.W[j]),d.W[k]).every(x=>!x))triples.push([i,j,k]);ck(triples.length===45,"cubic");
 let patterns={},cubicPatterns={},complements={},massPatterns={},lineData=[];
 for(let {a,b} of d.linesData){
 const charge=r=>3*phase(r,a)+phase(r,b),R0=d.E8.filter(r=>!charge(r)),pos=R0.filter(r=>r.find(x=>x)>0),ps=new Set(pos.map(key)),S=pos.filter(r=>!pos.some(s=>ps.has(key(sub(r,s)))));ck(S.length===4,"D4 simple");
 let orth=d.E8.filter(r=>S.every(s=>ip8(r,s)===0));let orthohist={};for(let r of orth)orthohist[charge(r)]=(orthohist[charge(r)]||0)+1;complements[JSON.stringify(orthohist)]=(complements[JSON.stringify(orthohist)]||0)+1;
 let sector=[];
 for(let c=1;c<9;c++){let roots=d.E8.filter(r=>charge(r)===c),ix=new Map(roots.map((r,i)=>[key(r),i])),seen=new Set(),parts=[];
 for(let i=0;i<roots.length;i++)if(!seen.has(i)){let q=[i];seen.add(i);for(let j=0;j<q.length;j++)for(let t of R0){let k=ix.get(key(add(roots[q[j]],t)));if(k!==undefined&&!seen.has(k)){seen.add(k);q.push(k);}}let weights=q.map(i=>S.map(s=>ip8(roots[i],s))),highest=weights.find(w=>w.every(x=>x>=0));parts.push({dim:q.length,highest});}
 let k=parts.map(x=>x.dim).sort((a,b)=>a-b).join(",");patterns[k]=(patterns[k]||0)+1;sector.push({charge:c,parts});
 }
 let cp={},byChar=Array.from({length:9},(_,c)=>d.W.flatMap((w,i)=>charge(w)===c?[i]:[]));
 for(let t of triples){let ch=t.map(i=>charge(d.W[i])).sort((a,b)=>a-b),k=ch.join(",");cp[k]=(cp[k]||0)+1;ck(mod(ch.reduce((s,x)=>s+Math.floor(x/3),0))===0&&mod(ch.reduce((s,x)=>s+x%3,0))===0,"neutral cubic");}
 let hist={};for(let n of Object.values(cp))hist[n]=(hist[n]||0)+1;cubicPatterns[JSON.stringify(hist)]=(cubicPatterns[JSON.stringify(hist)]||0)+1;
 // Hessian support with single occupied weight: perfect matching on ten other weights (5 pairs), known E6 rank.
 for(let i=0;i<27;i++){let T=triples.filter(t=>t.includes(i)),verts=new Set(T.flatMap(t=>t.filter(j=>j!==i)));ck(T.length===5&&verts.size===10,"Hessian matching");let h={};for(let j of verts){let c=charge(d.W[j]);h[c]=(h[c]||0)+1;}let k=Object.values(h).sort((a,b)=>a-b).join(",");massPatterns[k]=(massPatterns[k]||0)+1;}
 if(!lineData.length)lineData.push({simpleD4:S,sector,orthogonalRoots:orth.length,orthogonalChargeHistogram:orthohist,cubicCharacterPatterns:cp,weightTriples:triples,characterSpaces:byChar});
 }
 return {lines:d.linesData.length,sectorComponentPatterns:patterns,orthogonalD4Patterns:complements,cubicPatterns,massPatterns,example:lineData[0]};
}
console.log(JSON.stringify(triality(dynamics()),null,2));
