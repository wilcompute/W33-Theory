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

function reconstruct(d,c,data){
 const ck=(v,m)=>{if(!v)throw Error(m)},mod=x=>(x%3+3)%3,key=x=>x.join(","),canon=x=>x.map(v=>mod(v*x.find(y=>y))),S=c.rootPairSpreadMap.map(x=>x.contexts),I=S.map((a,i)=>S.map((b,j)=>i===j?10:a.filter(x=>b.includes(x)).length)),adj=I.map(r=>r.map(x=>Number(x===1)));
 // Find an E6 tree using only intersections.
 let chosen;function seek(a,start){if(chosen)return;if(a.length===6){let ds=a.map(i=>a.reduce((s,j)=>s+adj[i][j],0));if(ds.slice().sort().join(",")!=="1,1,1,2,2,3")return;let center=a[ds.indexOf(3)],arms=[];for(let i of a.filter(i=>adj[center][i])){let n=1,p=center,j=i;while(ds[a.indexOf(j)]===2){let k=a.find(k=>k!==p&&adj[j][k]);if(n>5)return;p=j;j=k;n++;}arms.push(n);}if(arms.sort().join(",")==="1,2,2")chosen=a;return;}for(let i=start;i<36;i++)seek([...a,i],i+1);}
 seek([],0);ck(chosen,"E6 tree");
 const G=chosen.map(i=>chosen.map(j=>i===j?2:-adj[i][j])),ip=(a,b)=>a.reduce((s,x,i)=>s+x*b.reduce((z,y,j)=>z+y*G[i][j],0),0),unit=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>Number(i===j)));
 const lineKeys=d.mapping.map(l=>l.symplecticLine.slice().sort().join(";")),lineIndex=new Map(lineKeys.map((x,i)=>[x,i])),spreadIndex=new Map(S.map((a,i)=>[a.join(","),i]));
 const perms=data.rows.map(({columns:C})=>{let act=x=>key(canon(Array.from({length:4},(_,i)=>mod(C.reduce((s,c,j)=>s+c[i]*x[j],0))))),linePerm=d.mapping.map(l=>lineIndex.get(l.symplecticLine.map(x=>act(x.split(",").map(Number))).sort().join(";")));return S.map(a=>spreadIndex.get(a.map(i=>linePerm[i]).sort((a,b)=>a-b).join(",")));});
 // Use simple reflection action and Cartan matrix to generate root labels in coordinates; signs determined up to chosen orientations.
 const roots=unit.map((v,i)=>({v,label:chosen[i]})),idx=new Map(roots.map(x=>[key(x.v),x.label]));
 for(let i=0;i<roots.length;i++){let {v,label}=roots[i];for(let j=0;j<6;j++){let w=v.map((x,k)=>x-ip(v,unit[j])*unit[j][k]),l=perms[chosen[j]][label],k=key(w);ck(l!==undefined,"permutation");if(idx.has(k))ck(idx.get(k)===l,"label consistency");else{idx.set(k,l);roots.push({v:w,label:l});}}}
 ck(roots.length===72&&new Set(roots.map(x=>x.label)).size===36,"roots");
 let checks=0;for(let a of roots)for(let b of roots){ck(I[a.label][b.label]===(a.label===b.label?10:ip(a.v,b.v)===0?4:1),"metric");let v=b.v.map((x,i)=>x-ip(a.v,b.v)*a.v[i]);ck(idx.get(key(v))===perms[a.label][b.label],"reflection");checks++;}
 // Signs of triple Gram products are orientation invariant.
 let triple={};for(let i=0;i<36;i++)for(let j=i+1;j<36;j++)if(adj[i][j])for(let k=j+1;k<36;k++)if(adj[i][k]&&adj[j][k]){let a=roots.find(x=>x.label===i).v,b=roots.find(x=>x.label===j).v,c=roots.find(x=>x.label===k).v,s=ip(a,b)*ip(b,c)*ip(c,a);let image=perms[i][j],w=I[image][k];ck((s===1&&w===4)||(s===-1&&w===10),"triangle sign");triple[s]=(triple[s]||0)+1;}
 // Lie bracket in root coordinates plus Cartan, exact cocycle Jacobi.
 let dim=78,eps=(a,b)=>{let n=0;for(let i=0;i<6;i++){n+=a[i]*b[i];for(let j=0;j<i;j++)n+=a[i]*b[j]*G[i][j];}return n%2?-1:1;},ri=new Map(roots.map((r,i)=>[key(r.v),i])),B=Array.from({length:dim},()=>Array(dim));for(let i=0;i<dim;i++)for(let j=0;j<dim;j++){let z=[];if(i<72&&j<72){let a=roots[i].v,b=roots[j].v,k=ri.get(key(a.map((x,i)=>x+b[i]))),s=eps(a,b);if(k!==undefined)z=[[k,s]];else if(a.every((x,i)=>x===-b[i]))z=a.flatMap((v,i)=>v?[[72+i,s*v]]:[]);}else if(i>=72&&j<72){let n=ip(unit[i-72],roots[j].v);if(n)z=[[j,n]];}else if(i<72&&j>=72){let n=-ip(unit[j-72],roots[i].v);if(n)z=[[i,n]];}B[i][j]=z;}
 let jac=0;for(let i=0;i<dim;i++)for(let j=i+1;j<dim;j++)for(let k=j+1;k<dim;k++){let z=new Int16Array(dim);for(let [a,b,c] of [[i,j,k],[j,k,i],[k,i,j]])for(let [l,v] of B[b][c])for(let [m,w] of B[a][l])z[m]+=v*w;ck(z.every(x=>!x),"Jacobi");jac++;}
 return {simpleSpreadIndices:chosen,cartan:G,rootCount:roots.length,reflectionMetricChecks:checks,triangleSignProducts:triple,jacobiTriples:jac,roots};
}
const data=require('../2026-12-09_context_triality_cartan/reflection_intertwiners_results.json');const r=exceptional(),d=duality(r);console.log(JSON.stringify(reconstruct(d,context(r,d),data),null,2));
