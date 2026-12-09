function exceptional(){
const ck=(v,m)=>{if(!v)throw Error(m)},pop=x=>{let n=0;for(;x;x&=x-1)n++;return n},key=a=>a.join(","),sub=(a,b)=>a.map((x,i)=>x-b[i]),neg=a=>a.map(x=>-x),mod=x=>(x%3+3)%3;
const W=[[0,0,0,0,0,4]];for(let i=0;i<5;i++)for(let s of [-1,1]){let a=Array(6).fill(0);a[i]=2*s;a[5]=-2;W.push(a)}for(let s=0;s<32;s++)if(!(pop(s)%2))W.push([...Array.from({length:5},(_,i)=>s>>i&1?1:-1),1]);
const ip=(a,b)=>(3*a.slice(0,5).reduce((s,x,i)=>s+x*b[i],0)+a[5]*b[5])/12;
const Rm=new Map();for(let a of W)for(let b of W){let r=sub(a,b);if(ip(r,r)===2)Rm.set(key(r),r)}const R=[...Rm.values()],pos=R.filter(a=>a.find(x=>x)>0),ps=new Set(pos.map(key)),S=pos.filter(a=>!pos.some(b=>ps.has(key(sub(a,b)))));ck(S.length===6,"simple");
const A=R.map(r=>S.map(s=>ip(r,s))),L=W.map(w=>S.map(s=>ip(w,s)));ck([...A,...L].flat().every(Number.isInteger),"integrality");
const dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),vec=Array.from({length:729},(_,i)=>Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3)),central=[],hist={},byRoot=new Map();
for(let t of vec){let rt=A.map(a=>dot(a,t)),wt=L.map(a=>dot(a,t)),z=rt.filter(x=>!x).length,k=rt.join("");hist[z]=(hist[z]||0)+1;if(z===72)central.push(t);if(z===18){if(!byRoot.has(k))byRoot.set(k,{t,rt,wt,lifts:[]});byRoot.get(k).lifts.push({t,wt});}}
const all=[...byRoot.values()],minus=x=>x.map(v=>mod(-v)),idx=new Map(all.map((x,i)=>[x.rt.join(""),i])),used=new Set(),P=[];for(let i=0;i<all.length;i++)if(!used.has(i)){let j=idx.get(minus(all[i].rt).join(""));ck(j!==undefined&&i!==j,"inverse");used.add(i);used.add(j);P.push(all[i]);}
const sets=P.map(p=>new Set(p.rt.flatMap((x,i)=>x===0?[i]:[]))),adj=sets.map((s,i)=>sets.map((t,j)=>i!==j&&[...s].every(x=>!t.has(x))?1:0));ck(P.length===40&&adj.every(r=>r.reduce((s,x)=>s+x,0)===12),"W33");
let line=new Map(),composition=0;for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(adj[i][j]){let k=[i,j];for(let a=0;a<40;a++)if(adj[i][a]&&adj[j][a])k.push(a);k.sort((a,b)=>a-b);ck(k.length===4,"line");line.set(k.join(","),k);let a=P[i].rt,b=P[j].rt,plus=a.map((x,i)=>mod(x+b[i])),minus=a.map((x,i)=>mod(x-b[i]));for(let c of [plus,minus]){let z=P.findIndex(x=>x.rt.join("")===c.join("")||x.rt.join("")===c.map(v=>mod(-v)).join(""));ck(k.includes(z),"composition");composition++;}}
ck(line.size===40,"lines");
let spectra={};for(let p of all)for(let {wt} of p.lifts){let c=[0,0,0];for(let z of wt)c[z]++;spectra[c.join(",")]=(spectra[c.join(",")]||0)+1;}
const common={};for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let c=adj[i].reduce((s,x,k)=>s+x*adj[j][k],0),k=adj[i][j]+":"+c;common[k]=(common[k]||0)+1;}
 // Lift into E8 with SU3 family weights (A2 unaffected): fixed algebra 8 Cartan+18 E6+6 A2+2*3*9 mixed if counts 9 each.
 const fixedE8={};for(let p of all)for(let {wt} of p.lifts){let n=8+18+6+6*wt.filter(x=>x===0).length;fixedE8[n]=(fixedE8[n]||0)+1;}
 return {P:P.map(p=>({t:p.t,rt:p.rt})),adj,simple:S,simplyConnectedTorusElements:729,centralKernel:central,rootFixedCountHistogram:hist,adjointTrinificationElements:all.length,simplyConnectedTrinificationElements:all.reduce((s,p)=>s+p.lifts.length,0),inversePairs:P.length,lines:line.size,compositionChecks:composition,commonNeighbors:common,matterEigenMultiplicity:spectra,E8FixedDimension:fixedE8};
}


function duality(r){
 const ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3,key=x=>x.join(","),ip=(a,b)=>(3*a.slice(0,5).reduce((s,x,i)=>s+x*b[i],0)+a[5]*b[5])/12,G=r.simple.map(a=>r.simple.map(b=>ip(a,b))),bil=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b.reduce((t,y,j)=>t+G[i][j]*y,0),0)),scale=(a,k)=>a.map(x=>mod(x*k)),P=r.P.map(p=>p.t),v=Array.from({length:729},(_,i)=>Array.from({length:6},(_,j)=>Math.floor(i/3**j)%3));
 let a=P[0],b=P.find(x=>bil(a,x));b=scale(b,bil(a,b));let c=P.find(x=>!bil(x,a)&&!bil(x,b)),d=P.find(x=>!bil(x,a)&&!bil(x,b)&&bil(c,x));d=scale(d,bil(c,d));let g=v.find(x=>!bil(x,a)&&!bil(x,b)&&!bil(x,c)&&!bil(x,d)&&bil(x,x));
 const s=mod(2*bil(g,g)),canon=x=>{let k=x.find(v=>v);return scale(x,k)};
 const coords=t=>canon([bil(t,b),mod(s*bil(t,a)),bil(t,d),mod(s*bil(t,c)),mod(bil(t,g)*bil(g,g))]);
 let Q=P.map(coords);ck(new Set(Q.map(key)).size===40&&Q.every(x=>mod(x[0]*x[1]+x[2]*x[3]+x[4]*x[4])===0),"quadric coordinates");
 const vec=Array.from({length:81},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3)),sym=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]),lines=new Map();
 for(let a of vec)for(let b of vec)if(sym(a,b)===0){let m=(i,j)=>mod(a[i]*b[j]-a[j]*b[i]);let p=[m(0,1),m(2,3),m(0,3),m(1,2),m(0,2)];if(!p.some(x=>x))continue;let k=key(canon(p));if(!lines.has(k)){let pts=new Set();for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i||j)pts.add(key(canon(a.map((x,l)=>mod(i*x+j*b[l])))));ck(pts.size===4,"line");lines.set(k,pts);}}
 ck(lines.size===40,"all lines");
 let match=Q.map(x=>lines.get(key(x)));ck(match.every(Boolean),"mapped");
 let count=0;for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let intersect=[...match[i]].filter(x=>match[j].has(x)).length;ck(intersect===r.adj[i][j],"dual adjacency");count++;}
 return {basis:{a,b,c,d,g,scale:s},projectiveNullPoints:Q.length,pluckerLines:lines.size,dualAdjacencyChecks:count,mapping:Q.map((x,i)=>({wilsonRepresentative:P[i],quadric:x,symplecticLine:[...match[i]]}))};
}

function context(r,d){
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const profiles=new Map();for(let i=0;i<72;i++){let z=r.P.flatMap((p,j)=>p.rt[i]===0?[j]:[]);ck(z.length===10,"spread size");let k=z.join(",");if(!profiles.has(k))profiles.set(k,[]);profiles.get(k).push(i);let pts=z.flatMap(j=>d.mapping[j].symplecticLine);ck(pts.length===40&&new Set(pts).size===40,"spread");}
 let spreads=[];const points=[...new Set(d.mapping.flatMap(x=>x.symplecticLine))];function visit(covered,sel){if(covered.size===40){spreads.push(sel.slice());return;}let pt=points.find(x=>!covered.has(x));for(let i=0;i<40;i++){let l=d.mapping[i].symplecticLine;if(!l.includes(pt)||l.some(x=>covered.has(x)))continue;visit(new Set([...covered,...l]),[...sel,i]);}}
 visit(new Set(),[]);let ss=new Set(spreads.map(x=>x.sort((a,b)=>a-b).join(",")));ck(ss.size===spreads.length,"unique");
 const hist={};for(let [k,v] of profiles)hist[v.length]=(hist[v.length]||0)+1;
 const P=d.mapping.map(x=>new Set(x.symplecticLine));let overlaps={};for(let i=0;i<40;i++)for(let j=0;j<40;j++){let n=[...P[i]].filter(x=>P[j].has(x)).length,roots=r.P[i].rt.filter((x,k)=>!x&&!r.P[j].rt[k]).length;ck(roots===6*(1-n)+(i===j?36:0),"overlap");let k=n+":"+roots;overlaps[k]=(overlaps[k]||0)+1;}
 let per=[];for(let i=0;i<40;i++){let s=[...profiles.keys()].filter(k=>k.split(",").map(Number).includes(i)).length;per.push(s);}
 const incidence=[...profiles.keys()].map(k=>Array.from({length:40},(_,j)=>Number(k.split(",").map(Number).includes(j))));let gram=Array.from({length:40},(_,i)=>Array.from({length:40},(_,j)=>incidence.reduce((s,r)=>s+r[i]*r[j],0)));
 ck(gram.every((r,i)=>r.every((v,j)=>v===(i===j?9:3*(1-rd(i,j))))),"Gram");
 function rd(i,j){return Number([...P[i]].some(x=>P[j].has(x)));}
 return {rootProfiles:profiles.size,profileMultiplicity:hist,totalSpreads:ss.size,rootSpreadsAmongAll:[...profiles.keys()].filter(k=>ss.has(k)).length,overlaps,spreadExamples:[...profiles.keys()].slice(0,3),contextsPerSpread:10,spreadsPerContext:per,rootPairSpreadMap:[...profiles].map(([k,v])=>({contexts:k.split(",").map(Number),rootIndices:v}))};
}

function reflections(r,d,c){
 const ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3,key=x=>x.join(","),pop=x=>{let n=0;for(;x;x&=x-1)n++;return n},ip=(a,b)=>(3*a.slice(0,5).reduce((s,x,i)=>s+x*b[i],0)+a[5]*b[5])/12,canon=x=>x.map(v=>mod(v*x.find(y=>y))),sym=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1]);
 const W=[[0,0,0,0,0,4]];for(let i=0;i<5;i++)for(let s of [-1,1]){let a=Array(6).fill(0);a[i]=2*s;a[5]=-2;W.push(a)}for(let s=0;s<32;s++)if(!(pop(s)%2))W.push([...Array.from({length:5},(_,i)=>s>>i&1?1:-1),1]);
 const Rm=new Map();for(let a of W)for(let b of W){let v=a.map((x,i)=>x-b[i]);if(ip(v,v)===2)Rm.set(key(v),v)}let R=[...Rm.values()],ix=new Map(R.map((x,i)=>[key(x),i])),points=[...new Set(d.mapping.flatMap(x=>x.symplecticLine))].sort(),pts=points.map(x=>x.split(",").map(Number)),pointPencils=points.map(x=>d.mapping.flatMap((l,i)=>l.symplecticLine.includes(x)?[i]:[]).join(",")),pidx=new Map(pointPencils.map((x,i)=>[x,i])),phaseLabels=r.P.map(x=>[x.rt.join(""),x.rt.map(v=>mod(-v)).join("")].sort()[0]),qidx=new Map(phaseLabels.map((x,i)=>[x,i])),e=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>Number(i===j)));
 let rows=[],intersectionChecks=0;
 for(let i=0;i<36;i++)for(let j=i+1;j<36;j++){let a=c.rootPairSpreadMap[i],b=c.rootPairSpreadMap[j],m=a.contexts.filter(x=>b.contexts.includes(x)).length,inner=ip(R[a.rootIndices[0]],R[b.rootIndices[0]]);ck(m===(inner===0?4:1),"root metric");intersectionChecks++;}
 for(let s of c.rootPairSpreadMap){
  let a=R[s.rootIndices[0]],perm=R.map(b=>ix.get(key(b.map((x,i)=>x-ip(a,b)*a[i]))));ck(perm.every(x=>x!==undefined),"root reflection");
  let qperm=r.P.map(p=>{let v=perm.map(j=>p.rt[j]),k=[v.join(""),v.map(x=>mod(-x)).join("")].sort()[0];return qidx.get(k)});ck(qperm.every(x=>x!==undefined),"context permutation");
  let pp=pointPencils.map(x=>pidx.get(x.split(",").map(Number).map(j=>qperm[j]).sort((a,b)=>a-b).join(",")));ck(pp.every(x=>x!==undefined),"point perm");
  const cols=e.map(v=>pts[pp[points.indexOf(key(v))]]),apply=(C,x)=>Array.from({length:4},(_,i)=>mod(C.reduce((s,c,j)=>s+c[i]*x[j],0)));
  let lifts=[];for(let mask=0;mask<8;mask++){let C=cols.map((c,i)=>c.map(x=>mod(x*(i===0?1:(mask>>(i-1)&1)?2:1))));if(pts.every((x,i)=>key(canon(apply(C,x)))===points[pp[i]]))lifts.push(C);}
  ck(lifts.length===1,"unique lift");let C=lifts[0],m=sym(C[0],C[2]);ck(m!==0&&e.every((a,i)=>e.every((b,j)=>sym(C[i],C[j])===mod(m*sym(a,b)))),"similitude");
  let square=e.map(v=>apply(C,apply(C,v)));ck(square.every((v,i)=>key(v)===key(e[i])||key(v)===key(e[i].map(x=>mod(-x)))),"square");
  rows.push({root:a,multiplier:m,fixedContexts:qperm.filter((x,i)=>x===i).length,fixedPoints:pp.filter((x,i)=>x===i).length,liftSquare:square[0][0],columns:C});
 }
 const hist={};for(let x of rows){let k=[x.multiplier,x.fixedContexts,x.fixedPoints,x.liftSquare].join(",");hist[k]=(hist[k]||0)+1;}return {intersectionChecks,reflectionCount:rows.length,histogram:hist,example:rows[0],rows};
}
const r=exceptional(),d=duality(r);console.log(JSON.stringify(reflections(r,d,context(r,d)),null,2));
