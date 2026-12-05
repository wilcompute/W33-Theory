
function audit(cert){
const r=n=>Array.from({length:n},(_,i)=>i), m=x=>(x%3+3)%3, dot=(a,b)=>m(a.reduce((s,v,i)=>s+v*b[i],0)), unit=(n,i)=>r(n).map(j=>+(j===i));
const aadd=(a,b,k=1)=>a.map((v,i)=>m(v+k*b[i]));
const off=[0,6,4], lab=r(21).map(i=>[Math.floor(i/3),i%3]), l=(a,b)=>(a+off[b])%7, ix=(a,b)=>3*((a%7+7)%7)+b;
const P=lab.map(([a,b])=>ix(a,(b+1)%3)),Q=lab.map(([a,b])=>ix(l(a,b)-off[(b+1)%3],(b+1)%3)),Pi=P.map((_,i)=>P.indexOf(i)),Qi=Q.map((_,i)=>Q.indexOf(i));
const edges=lab.map(([a,b])=>[a,7+l(a,b)]), star=r(14).map(v=>r(21).filter(i=>edges[i].includes(v)));
const tree=[],ch=[],par=r(14),find=v=>{while(v!==par[v])v=par[v];return v};
for(let j of r(21)){let [a,b]=edges[j].map(find);if(a!==b){tree.push(j);par[a]=b}else ch.push(j)}
function gauge(x){const p=r(14).map(()=>null),t=[0];p[0]=0;for(let v of t)for(let e of tree){const [u,w]=edges[e];if(v===u&&p[w]===null){p[w]=m(p[u]+x[e]);t.push(w)}if(v===w&&p[u]===null){p[u]=m(p[w]-x[e]);t.push(u)}}
return ch.map(e=>m(x[e]-p[edges[e][1]]+p[edges[e][0]]))}
function fs(b){let p=P.map((x,i)=>(b>>lab[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(b>>(7+l(...lab[i]))&1)?Qi[i]:x),seen=new Set(),rs=[];
for(let e of r(21))if(!seen.has(e)){let row=r(21).map(()=>0),i=e;while(!seen.has(i)){seen.add(i);row[i]++;row[q[i]]--;i=p[q[i]]}rs.push(row.map(m))}return rs}
function rref(A){A=A.map(x=>x.slice());let u=0,P=[];for(let j of r(8)){let v=A.findIndex((x,i)=>i>=u&&x[j]);if(v<0)continue;[A[v],A[u]]=[A[u],A[v]];A[u]=A[u].map(x=>m(x*A[u][j]));for(let i of r(A.length))if(i!==u)A[i]=aadd(A[i],A[u],-A[i][j]);P.push(j);u++}
return [A.slice(0,u),P]}
function space(F){let [A,P]=rref(F.map(x=>ch.map(j=>x[j])));return r(8).filter(j=>!P.includes(j)).map(j=>{let x=unit(21,ch[j]);for(let k of r(P.length))x[ch[P[k]]]=m(-A[k][j]);return x.concat(0,0,0)})}
const lift=v=>r(21).map(i=>ch.includes(i)?v[ch.indexOf(i)]:0).concat(0,0,0);
const adj=(x,g)=>{let [a,b,k]=g;x=x.slice();x[b]=m(x[b]+k*x[a]);return x};
const apply=(x,G)=>G.reduce(adj,x);
function map(a,b,s,tag){
const F=fs(a),H=fs(b),g=F.length,h=H.length;
if(g<h)return map(b,a,s,0).reverse().map(([i,j,k])=>[i,j,m(-k)]);
const p=F.filter(x=>s.some(i=>x[i])),q=H.filter(x=>s.some(i=>x[i]));
if(g>h){
 const [e,f]=s;let A=p[0][e],B=p[0][f],C=p[1][e],D=p[1][f],det=m(A*D-B*C);
 if(!det)throw Error('minor');const K=[[D,-B],[-C,A]].map(z=>z.map(v=>m(det*v)));
 return [...[e,f].flatMap((j,u)=>[21,22].map((i,v)=>[i,j,K[u][v]])), ...[0,1].flatMap(u=>r(21).map(i=>[i,21+u,m(-p[u][i])]))].filter(g=>g[2]);
}
if(JSON.stringify(rref(F.map(z=>ch.map(i=>z[i])))[0])===JSON.stringify(rref(H.map(z=>ch.map(i=>z[i])))[0]))return [];
const opts=[],seen=new Set(),low=Math.min(a,b),U=space(fs(low));
for(let i of [0,1,2])for(let j of [0,1,2]){
let e=s[0],f=s[1],u=aadd(unit(21,e).map(v=>i*v),unit(21,f),j),aa=dot(p[0],u),bb=dot(q[0],u);
if(!aa||!bb)continue;
const row=p[0].map((v,i)=>m(aa*v-bb*q[0][i]));
const k=U.map(x=>gauge(aadd(x.slice(0,21),u,(a<b?1:-1)*dot(row,x))).join("")).join(",");
if(seen.has(k))continue;seen.add(k);
let G=[...r(21).map(t=>[t,23,row[t]]),[23,e,i],[23,f,j],...r(21).map(t=>[t,23,m(-row[t])])].filter(g=>g[2]);
opts.push(G)
}
if(!opts[tag])throw Error("tag");
return opts[tag]
}
const stages=cert.exact_stage_checks;
const masks=stages.map(s=>s.mask), opts=cert.loop.map(v=>Math.floor(v/14));
const G=cert.loop.map((v,i)=>map(masks[i],masks[i+1],star[v%14],opts[i]));
let A=stages[0].active_basis.map(lift);
for(let t of r(G.length)){
 A=A.map(x=>apply(x,G[t]));let target=stages[t+1].active_basis;
 if(A.some((x,i)=>gauge(x).join("")!==target[i].join("")||x.slice(21).some(Boolean)))throw Error("lift witness "+t)
}
const rows=masks.map((mask,t)=>fs(mask).concat(stages[t].guards.map(g=>{let out=r(21).map(()=>0);g.edges.forEach(([i,v])=>out[i]=v);return out})));
const syndrome=(x,t)=>rows[t].map(row=>dot(row,x)).concat(x.slice(21)).join("");
const gaugeKey=x=>gauge(x).concat(x.slice(21)).join("");

const eq=(x,y)=>x.join('')===y.join('');
function classify(T,t,orig=null,N=30){
 let bins=new Map(),silent=0,cases=0, flags=0,bad=[];
 let full=r(N).map(j=>unit(N,j));
 for(let k=T.length-1;k>=0;k--){
  const [i,j,c,k0]=T[k];
  if(!orig || k0!==undefined){
    for(let a of [0,1,2])for(let b of [0,1,2])if(a||b){
      const x=aadd(full[i].map(v=>v*a),full[j],b);
      const s=syndrome(x,t),q=gaugeKey(x),loc=[k+1,i,j,a,b,...(k0===undefined?[]:[k0+1])];
      if(!bins.has(s))bins.set(s,new Map());
      bins.get(s).set(q,loc); cases++;
      if(!/[12]/.test(s)&&/[12]/.test(q))silent++;
      if(x.slice(24).some(Boolean))flags++;
    }
  }
  full[i]=aadd(full[i],full[j],c);
 }
 for(let [s,b] of bins)if(b.size>1)bad.push([s,[...b]]);
 return {cases,silent,flags,amb:bad.length,witness:bad[0]};
}
function flagged(T,arch){
  const n=T.findIndex(g=>g[0]===23), u=T.findIndex((g,i)=>i>n&&g[0]!==23);
  const F=T.slice(0,n),W=T.slice(n,u),V=T.slice(u);
  const C=F.map(([i,j,k],l)=>[i,j,k,l]),D=V.map(([i,j,k],l)=>[i,j,k,l+u]);
  const comb=(a,b,mode)=>mode===0?[...a,...b]:mode===1?[...b,...a]:mode===2?a.flatMap((g,i)=>[g,b[i]]):a.flatMap((g,i)=>[b[i],g]);
  const Cb=F.map(([i,j,k])=>[i,24,k]), Db=V.map(([i,j,k])=>[i,24,k]);
  const [orderC,orderD,timing,rev,bkrev]=arch;
  if(bkrev&1)Cb.reverse(); if(bkrev&2)Db.reverse();
  let out=comb(C,Cb,orderC);
  const comp=(j)=>rev?[[24,j,2],[23,j,1]]:[[23,j,1],[24,j,2]];
  if(timing&1)out.push(...comp(25));
  for(let i=0;i<W.length;i++){
   out.push([...W[i],n+i]); if(i===0&&(timing&2))out.push(...comp(26));
  }
  if(timing&4)out.push(...comp(27));
  return out.concat(comb(D,Db,orderD));
}

function prefixes(T,pattern,rev){
  const n=T.findIndex(g=>g[0]===23), u=T.findIndex((g,i)=>i>n&&g[0]!==23);
  const F=T.slice(0,n),W=T.slice(n,u),V=T.slice(u);
  let out=[], j=25;
  const comp=()=>{out.push([23,j,1],[24,j,2]);j++};
  for(let [L,k0,label] of [[F,0,1],[W,n,2],[V,u,4]]){
    for(let [k,[i,h,c]] of L.entries()){
      if(label===2)out.push([i,h,c,k0+k]);
      else if(rev&label)out.push([i,24,c],[i,h,c,k0+k]);
      else out.push([i,h,c,k0+k],[i,24,c]);
      if(pattern&label)comp();
    }
    if(!(pattern&label)&&pattern&8)comp();
  }
  return [out,j];
}

const out=[];
for(let t of r(G.length)){
 const base=classify(G[t],t+1);
 if(!base.amb){out.push({stage:t+1,base,plain:true});continue}
 const seq=flagged(G[t],[0,0,1,0,0]);
 const simple={all:classify(seq,t+1),old:classify(seq,t+1,true)};
 const N=28;
 // All clean data plus both reservoir inputs, scratch initialized zero.
 for(let j of r(23))if(!eq(apply(unit(N,j),seq),apply(unit(N,j),G[t])))throw Error('flag leaked');
 let prefixMin=Infinity;
 for(let pat=1;pat<16;pat++)for(let rev of [0,1,4,5]){
  const [T,N]=prefixes(G[t],pat,rev);
  for(let j of r(23))if(!eq(apply(unit(N,j),T),apply(unit(N,j),G[t])))throw Error('prefix leaked');
  const p=classify(T,t+1,false,N);
  prefixMin=Math.min(prefixMin,p.amb);
 }
 out.push({stage:t+1,base,simple,prefixMin});
}
const flagTotals={base:0,old:{cases:0,amb:0,silent:0},all:{cases:0,amb:0,silent:0},prefixMin:0};
for(const e of out){
 flagTotals.base+=e.base.amb;
 flagTotals.prefixMin+=e.prefixMin??0;
 for(const scope of ['old','all'])for(const k of ['cases','amb','silent'])
   flagTotals[scope][k]+=(e.simple?.[scope]??e.base)[k];
}
if(JSON.stringify(flagTotals)!==JSON.stringify({base:52,old:{cases:3864,amb:0,silent:0},all:{cases:5384,amb:30,silent:0},prefixMin:30}))
 throw Error(JSON.stringify(flagTotals));

function maj(a,b,c){return [b===c?b:a,m(b-a),m(c-a)];}
const seen=new Set();
for(const a of r(3))for(const b of r(3))for(const c of r(3)){
 const z=maj(a,b,c);seen.add(z.join(''));
 for(const w of r(3))if(!eq(maj(m(a+w),m(b+w),m(c+w)),[m(z[0]+w),z[1],z[2]]))
   throw Error('decoder violates diagonal shift equivariance');
}
if(seen.size!==27)throw Error('decoder not reversible');
const transit=G.flat(),suffix=r(24).map(i=>unit(24,i));
let rail={physicalGates:3*transit.length,cases:0,nontrivialSyndrome:0,logicalMismatches:0,maxAffectedRegisters:0};
for(let k=transit.length-1;k>=0;k--){
 const [i,j,c]=transit[k];
 for(let a of r(3))for(let b of r(3))if(a||b){
  const e=aadd(suffix[i].map(v=>a*v),suffix[j],b);
  rail.maxAffectedRegisters=Math.max(rail.maxAffectedRegisters,e.filter(Boolean).length);
  for(let layer of r(3)){
   let any=false,bad=false;
   // For arbitrary clean register coordinates independently, all three rails
   // carry the same ideal value; suffix e is confined to this one layer.
   for(let delta of e)for(let q of r(3)){
    const triple=[q,q,q];triple[layer]=m(q+delta);
    const d=maj(...triple);bad||=d[0]!==q;any||=!!(d[1]||d[2]);
   }
   rail.cases++;rail.nontrivialSyndrome+=+any;rail.logicalMismatches+=+bad;
  }
 }
 suffix[i]=aadd(suffix[i],suffix[j],c);
}
if(rail.physicalGates!==1449||rail.cases!==11592||rail.logicalMismatches!==0||
   rail.nontrivialSyndrome!==rail.cases)throw Error(JSON.stringify(rail));
return {flagTotals,rail,out};
}

const cert=JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8')).thresholds[0].SUM;
console.log(JSON.stringify(audit(cert),null,2));
