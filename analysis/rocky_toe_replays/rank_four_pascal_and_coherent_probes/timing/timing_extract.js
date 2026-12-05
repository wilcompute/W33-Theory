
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
// Gate format [target, [[source,coefficient],...], active registers, carrier vertex after].
const mix=process.argv.includes('--mixflags');
const extract=process.argv.includes('--extract');
const temporal=process.argv.includes('--temporal')||mix||extract;
const optimize=process.argv.includes('--optphase3');
const phase3=process.argv.includes('--phase3')||optimize||temporal, N=phase3?29:25, M=23, R=24;
const rail=phase3?[[M,R],[25,26],[27,28]]:[[M,R]];
const phaseWrites=(target,k,root)=>rail.map(([a,b])=>[target,[[a,k],[b,-k]],[target,a,b],root]);
const zero=n=>r(n).map(()=>0), sparse=x=>x.flatMap((v,i)=>v?[[i,v]]:[]);
const at=(e,v)=>edges[e][0]===v?edges[e][1]:edges[e][0];
const direction=(e,v)=>edges[e][0]===v?1:-1;
function cycleRoute(ell,root){
 // Shortest closed walk realizing ell modulo 3. A circulation is
 // determined by its chord coefficients, since a tree has no cycles.
 const pow=r(ch.length).map(i=>3**i), count=3**ch.length*14;
 const target=root+14*ch.reduce((n,e,k)=>n+ell[e]*pow[k],0);
 const prev=new Int32Array(count).fill(-1), moved=new Int16Array(count), queue=[root];
 prev[root]=root;
 for(const q of queue){
  if(q===target)break;
  const v=q%14,digits=Math.floor(q/14);
  for(const e of star[v]){
   const w=at(e,v),d=direction(e,v),i=ch.indexOf(e);
   const n=i<0?digits:digits+(m(Math.floor(digits/pow[i])+d)-m(Math.floor(digits/pow[i])))*pow[i];
   const next=w+14*n;
   if(prev[next]===-1){prev[next]=q;queue.push(next);moved[next]=d*(e+1);}
  }
 }
 if(prev[target]===-1)throw Error('no route');
 const path=[],sum=zero(21);
 for(let q=target;q!==root;q=prev[q]){
  const d=Math.sign(moved[q]),e=Math.abs(moved[q])-1;
  path.push([e,d]);sum[e]=m(sum[e]+d);
 }
 if(sum.join('')!==ell.join(''))throw Error('covector not realized');
 return path.reverse();
}
function compile(T,root){
 const ell=zero(21),u=zero(21);
 let writing=false,done=false;
 for(const [a,b,k] of T){
  if(a===23){if(done)throw Error('late write');writing=true;u[b]=k;}
  else if(!writing)ell[a]=k;
  else {done=true;if(m(ell[a]+k))throw Error('not inverse');}
 }
 if(dot(ell,u))throw Error('carrier reset fails');
 const route=cycleRoute(ell,root), gates=[];
 let v=root;
 function hop([e,d]){
  if(d!==direction(e,v)||!edges[e].includes(v))throw Error('discontinuous route');
  v=at(e,v);gates.push([M,[[e,d]],[e,M],v]);
 }
 for(const p of route)hop(p);
 if(v!==root)throw Error('not closed');
 for(const [e,k] of sparse(u)){
  if(!star[root].includes(e))throw Error('nonlocal write');
  gates.push(...phaseWrites(e,k,v));
 }
 for(const [e,d] of route.slice().reverse())hop([e,-d]);
 return {gates,route,ell,u,writes:sparse(u).length*rail.length};
}
function compileHandle(a,b,root){
 if(fs(a).length<fs(b).length){
  const old=compileHandle(b,a,root);
  let here=root;
  const gates=old.gates.slice().reverse().map(([target,input,support,vertex])=>{
   if(here!==vertex)throw Error('reverse location');
   if(target===M)here=at(input[0][0],here);
   return [target,input.map(([i,k])=>[i,-k]),support,here];
  });
  return {gates,route:old.route.slice().reverse().map(([e,d])=>[e,-d]),writes:old.writes};
 }
 const T=map(a,b,star[root],0),rows=[zero(21),zero(21)],gates=[],route=[];
 let writes=0,v=root;
 for(const [i,j,k] of T){
  if(i>=21){
   if(!star[root].includes(j))throw Error('nonlocal handle write');
   gates.push([j,[[i,k]],[i,j],root]);writes++;
  }else rows[j-21][i]=k;
 }
 const hop=([e,d])=>{
  if(!edges[e].includes(v)||d!==direction(e,v))throw Error('bad handle hop');
  v=at(e,v);gates.push([M,[[e,d]],[e,M],v]);
 };
 for(const [i,row] of rows.entries()){
  const walk=cycleRoute(row,root);route.push(...walk);
  walk.forEach(hop);
  gates.push(...phaseWrites(21+i,1,root));writes+=rail.length;
  walk.slice().reverse().map(([e,d])=>[e,-d]).forEach(hop);
 }
 return {gates,route,writes};
}
function act(x,[target,input],z=false){
 x=x.slice();
 if(z)for(const [i,k] of input)x[i]=m(x[i]-k*x[target]);
 else x[target]=m(x[target]+input.reduce((v,[i,k])=>v+k*x[i],0));
 return x;
}
function gauss(v,w,root){return edges.map(([a,b])=>+(b===v)-+(a===v)).concat(0,0,+(v===w),+(v===root),...zero(N-25)).map(m)}
function rr(rows,n){
 const A=rows.map(x=>x.slice()),piv=[];let i=0;
 for(let j=0;j<n&&i<A.length;j++){
  const k=A.findIndex((x,h)=>h>=i&&x[j]);if(k<0)continue;
  [A[i],A[k]]=[A[k],A[i]];A[i]=A[i].map(v=>m(v*A[i][j]));
  for(let h=0;h<A.length;h++)if(h!==i)A[h]=aadd(A[h],A[i],-A[h][j]);
  piv.push(j);i++;
 }
 return x=>{for(const [j,p] of piv.entries())x=aadd(x,A[j],-x[p]);return x;};
}
const bellZ=rail.reduce((a,[m,r])=>aadd(a,aadd(unit(N,m),unit(N,r),-1)),zero(N));
const bellX=aadd(unit(N,M),unit(N,R));
const carrierX=[bellX,...rail.slice(1).flatMap(([a,b])=>
 [aadd(unit(N,a),unit(N,M),-1),aadd(unit(N,b),unit(N,R),-1)])];
const rrX=rr(r(14).map(v=>gauss(v,-1,-1)).concat(carrierX),N);

// Prepare Fourier cat: |+>^{n-1}|0>, then sum -(first n-1) into last.
// Verify X_i X_last^-1 using fresh |+> control then X ancilla measurement.
function catFaults(n){
 const prep=r(n-1).map(i=>[n-1,[[i,-1]]]);
 const verify=r(n-1).flatMap(i=>[[i,[[n+i,1]]],[n-1,[[n+i,-1]]]]);
 const NN=2*n-1;
 const acceptedPrep=[],acceptedVerify=[];
 let prepCases=0,prepReject=0,verifyCases=0,verifyReject=0,unverifiedMidpointHook=0;
 function run(support,suffix,kind){
  const stride=3**support.length;
  for(let a=0;a<stride;a++)for(let b=0;b<stride;b++)if(a||b){
   let x=zero(NN),z=zero(NN);
   for(const i of support){x[i]=a%3;z[i]=b%3;a=(a-x[i])/3;b=(b-z[i])/3;}
   for(const i of support.slice().reverse()){a=3*a+x[i];b=3*b+z[i];}
   for(const g of suffix){x=act(x,g);z=act(z,g,true);}
   if(kind==='prep')prepCases++;else verifyCases++;
   if(z.slice(n).some(Boolean)){if(kind==='prep')prepReject++;else verifyReject++;continue;}
   const y=m(x.slice(0,n).reduce((a,b)=>a+b,0));
   const catZ=z.slice(0,n);
   if(kind==='prep'){
    if(new Set(catZ).size!==1)throw Error('multi-site prep hook passed');
    acceptedPrep.push([-1,0,0,y]); // common Z is the measured data stabilizer
   } else {
    const support=sparse(catZ);
    if(support.length>1)throw Error('multi-site verification hook');
    acceptedVerify.push([support[0]?.[0]??-1,0,m(-(support[0]?.[1]??0)),y]);
   }
  }
 }
 for(let i=0;i<n;i++)run([i],prep.concat(verify),'prep');
 for(const [j,g] of prep.entries())run([g[0],g[1][0][0]],prep.slice(j+1).concat(verify),'prep');
 for(let i=n;i<NN;i++)run([i],verify,'verify');
 for(const [j,g] of verify.entries())run([g[0],g[1][0][0]],verify.slice(j+1),'verify');
 // No verification: a Z fault on the preparation root after the midpoint SUM
 // fans out to the later controls. Multiply by the measured stabilizer in every
 // power to find its true support cost, rather than just raw support.
 const after=Math.floor(n/2)-1;
 const hook=prep.slice(after+1).reduce((z,g)=>act(z,g,true),unit(NN,n-1));
 unverifiedMidpointHook=Math.min(...r(3).map(k=>hook.slice(0,n).filter(v=>m(v+k)!==0).length));
 if(unverifiedMidpointHook!==Math.floor(n/2))throw Error('unverified root hook benchmark');
 // An X-basis single-digit readout fault rejects an otherwise clean verified cat.
 verifyCases+=2*(n-1);verifyReject+=2*(n-1);
 return {acceptedPrep,acceptedVerify,prepCases,prepReject,verifyCases,verifyReject,unverifiedMidpointHook};
}

function faults(gates,t,root){
 const xCheck=r(14).map(v=>gauss(v,-1,-1)).concat(carrierX);
 const zCheck=fs(masks[t]).concat(stages[t].guards.map(g=>{
  const x=zero(21);for(const [e,k] of g.edges)x[e]=k;return x;
 })).map(x=>x.concat(...zero(N-21))).concat([unit(N,21),unit(N,22),bellZ]);
 const rrZ=rr(zCheck,N);
 const totals=[{cases:0, silent:0, collisions:0},{cases:0,silent:0,collisions:0}];
 const history=new Map(), witnesses=[];
 const bins=[new Map(),new Map()], conflicts=[new Set(),new Set()];
 function bin(h,s,q,w){
  const out=totals[h];out.cases++;
  if(temporal&&h===1){
   witnesses.push([s,w]);
   if(!history.has(s))history.set(s,new Map());
   history.get(s).set(w.step+':'+q,[w.step,q]);
  }
  if(!/[12]/.test(s)&&/[12]/.test(q)){out.silent++;out.silentWitness??=w;}
  if(bins[h].has(s)){
   const [oldQ,oldW]=bins[h].get(s);
   if(oldQ!==q){conflicts[h].add(s);out.collisionWitness??={s,left:oldW,right:w,quotients:[oldQ,q]};}
  } else bins[h].set(s,[q,w]);
 }
 for(const [i,g] of gates.entries()){
  const support=g[2], here=g[3], arity=support.length, size=3**arity;
  const local=r(size).map(j=>{
   let x=zero(N);
   for(const e of support){x[e]=j%3;j=Math.floor(j/3);}return x;
  });
  const info=(z,check,reduce)=>local.map(e=>{
   const q=gates.slice(i+1).reduce((x,f)=>act(x,f,z),e);
   return [check.map(x=>dot(x,q)).join(''),reduce(q).join(''),sparse(q)];
  });
  const epX=info(false,zCheck,rrX),epZ=info(true,xCheck,rrZ);
  const gaugeOK=local.map(e=>r(14).every(v=>!dot(e,gauss(v,here,root))));
  for(let a=0;a<size;a++)for(let b=0;b<size;b++)if(a||b){
   const [sx,qx,x]=epX[a],[sz,qz,z]=epZ[b],s=sx+sz,q=qx+qz;
   const w={step:i+1,support,carrierAt:here,inX:sparse(local[a]),inZ:sparse(local[b]),outX:x,outZ:z};
   bin(0,s,q,w);if(gaugeOK[b])bin(1,s,q,w);
  }
 }
 for(const h of [0,1])totals[h].collisions=conflicts[h].size;
 if(temporal){
  const intervals=[];
  for(const [s,entries] of history){
   const es=[...entries.values()];
   for(let i=0;i<es.length;i++)for(let j=i+1;j<es.length;j++){
    const [a,u]=es[i],[b,v]=es[j];
    if(u===v)continue;
    if(a===b||!/[12]/.test(s))throw Error('indistinguishable with full timing');
    intervals.push([Math.min(a,b),Math.max(a,b)-1,s]);
   }
  }
  intervals.sort((a,b)=>a[1]-b[1]);
  const points=[], dual=[];
  for(const [a,b,s] of intervals)if(!points.length||points.at(-1)<a){points.push(b);dual.push([a,b,s]);}
  const checkCols=[];
  // One end-syndrome coordinate per interval suffices to distinguish its pair.
  for(const p of points){
   const sets=intervals.filter(([a,b])=>a<=p&&p<=b).map(([, ,s])=>new Set([...s].flatMap((c,i)=>c==='0'?[]:[i])));
   // Exact shortest coordinate set hitting all required supports at this point.
   let best=Array(zCheck.length+xCheck.length).fill(0).map((_,i)=>i);
   function search(todo,prefix){
    if(prefix.length>=best.length)return;
    if(!todo.length){best=prefix;return;}
    const branch=todo.reduce((a,b)=>a.size<=b.size?a:b);
    for(const k of branch)search(todo.filter(x=>!x.has(k)),prefix.concat(k));
   }
   search(sets,[]);
   checkCols.push(best.sort((a,b)=>a-b));
  }
  const linearChecks=checkCols.map((cs,h)=>{
   const syndromes=intervals.filter(([a,b])=>a<=points[h]&&points[h]<=b).map(x=>x[2]);
   if(mix&&cs.length>1){
    let found=null;
    const pool=r(zCheck.length).filter(c=>syndromes.some(s=>+s[c]));
    function visit(term,j,d){
     if(found)return;
     if(!d){
      if(syndromes.every(s=>m(term.reduce((v,[c,k])=>v+k*(+s[c]),0))))found=term;
      return;
     }
     for(let i=j;i<=pool.length-d;i++)for(const k of (term.length?[1,2]:[1]))
      visit(term.concat([[pool[i],k]]),i+1,d-1);
    }
    for(let d=1;d<=Math.min(5,pool.length)&&!found;d++)visit([],0,d);
    if(found)return [found];
   }
   return cs.map(c=>[[c,1]]);
  });
  const sample=(s,coeff)=>m(coeff.reduce((v,[c,k])=>v+k*(+s[c]),0));
  const recovered=new Map();
  let tested=0,readoutControls=0,maxWeight=0;
  const checks=points.map((p,h)=>linearChecks[h].map(coeff=>{
   const isZ=coeff[0][0]<zCheck.length;
   if(coeff.some(([c])=>(c<zCheck.length)!==isZ))throw Error('mixed types');
   const row=coeff.reduce((x,[c,k])=>aadd(x,isZ?zCheck[c]:xCheck[c-zCheck.length],k),zero(N));
   const transported=gates.slice(p).reverse().reduce((x,g)=>act(x,[g[0],g[1].map(([i,k])=>[i,-k])],isZ),row);
   if(isZ&&r(14).some(v=>dot(transported,gauss(v,gates[p-1][3],root))))throw Error('nongauge flag');
   maxWeight=Math.max(maxWeight,sparse(transported).length);
   return {coeff,type:isZ?'Z':'X',row:sparse(transported)};
  }));
  for(const [s,entries] of history)for(const [step,q] of entries.values()){
   tested++;
   const rec=points.map((p,h)=>linearChecks[h].map(coeff=>step<=p?sample(s,coeff):0).join('')).join('');
   const key=s+'|'+rec;
   if(recovered.has(key)&&recovered.get(key)!==q)throw Error('decoder conflict');
   recovered.set(key,q);
  }
  // Independent partial propagation: verify the actual Pauli row on every fault.
  for(const [s,w] of witnesses)for(const [h,p] of points.entries())for(const obs of checks[h]){
   const state=zero(N);
   for(const [i,k] of (obs.type==='Z'?w.inX:w.inZ))state[i]=k;
   const q=w.step<=p?gates.slice(w.step,p).reduce((x,g)=>act(x,g,obs.type==='X'),state):zero(N);
   const digit=m(obs.row.reduce((sum,[i,k])=>sum+k*q[i],0));
   if(digit!==(w.step<=p?sample(s,obs.coeff):0))throw Error('checkpoint row replay disagreement');
  }
  // Explicit classical corruption replay; a zero final syndrome dominates all flag values.
  const flagCount=checks.flat().length;
  const blank='0'.repeat(zCheck.length+xCheck.length), zeroQuot='0'.repeat(2*N);
  const decode=(s,rec)=>s===blank?zeroQuot:recovered.get(s+'|'+rec);
  for(let i=0;i<flagCount;i++)for(const wrong of [1,2]){
   const flags='0'.repeat(i)+wrong+'0'.repeat(flagCount-i-1);
   if(decode(blank,flags)!==zeroQuot)throw Error('readout control fails');
   readoutControls++;
  }
  if([...recovered].some(([key,q])=>key.split('|')[0]===blank&&q!==zeroQuot))throw Error('silent fault');
  if(extract){
   const flat=checks.flatMap((part,h)=>part.map((obs,j)=>({...obs,p:points[h],j})));
   if(flat.some(o=>o.type!=='Z'))throw Error('Z-only cat extraction');
   const num=+(process.env.REPEAT||1);
   const slots=flat.flatMap(o=>r(num).map(rep=>({...o,rep})));
   const all=new Map(), collisions=new Map();
   let prepCases=0, prepReject=0, verifyCases=0, verifyReject=0, touchCases=0, accepted=0, measurementCases=0;
   const catCache=new Map();
   function record(s,digits,q,w){
    const key=s+'|'+digits.join('');
    const old=all.get(key);
    if(old&&old.q!==q&&!collisions.has(key))collisions.set(key,{key,left:old.w,right:w});
    if(!old)all.set(key,{q,w});
   }
   for(const [s,w] of witnesses){
    const q=rrX(w.outX.reduce((x,[i,k])=>{x[i]=k;return x},zero(N))).join('')+
     rrZ(w.outZ.reduce((x,[i,k])=>{x[i]=k;return x},zero(N))).join('');
    record(s,slots.map(o=>w.step<=o.p?sample(s,o.coeff):0),q,{kind:'transport',step:w.step,inX:w.inX,inZ:w.inZ});
   }
   if(flat.length)record(blank,slots.map(()=>0),zeroQuot,{kind:'clean'});
   for(const [j,o] of slots.entries()){
    const n=o.row.length;
    if(!catCache.has(n))catCache.set(n,catFaults(n));
    const c=catCache.get(n);
    prepCases+=c.prepCases;prepReject+=c.prepReject;verifyCases+=c.verifyCases;verifyReject+=c.verifyReject;
    function inject([i,x,z,y],kind){
     const px=zero(N),pz=zero(N);
     if(i>=0){const [edge,k]=o.row[i];px[edge]=x;pz[edge]=m(z*k);}
     if(!process.env.ALL_EXTRACT&&r(14).some(v=>dot(pz,gauss(v,gates[o.p-1][3],root))))return;
     accepted++;
     const qx=gates.slice(o.p).reduce((x,f)=>act(x,f,false),px);
     const qz=gates.slice(o.p).reduce((x,f)=>act(x,f,true),pz);
     const s=zCheck.map(x=>dot(x,qx)).join('')+xCheck.map(x=>dot(x,qz)).join('');
     const q=rrX(qx).join('')+rrZ(qz).join('');
     const digits=slots.map((b,k)=>k<j?0:k===j?y:sample(s,b.coeff));
     record(s,digits,q,{kind,slot:j,reg:i>=0?o.row[i][0]:-1,x,z,y});
    }
    // Passed prep faults have no data below the stabilizer quotient.
    for(const f of c.acceptedPrep)inject(f,'prep');
    for(const f of c.acceptedVerify)inject(f,'verify');
    // Every nonidentity two-qutrit Pauli immediately after each transversal contact.
    for(const [i,[edge,k]] of o.row.entries())for(const x of r(3))for(const z of r(3))
     for(const a of r(3))for(const b of r(3))if(x||z||a||b){
      touchCases++;
      // Data Z gets normalized here; cat Z acts too late to back-propagate.
      inject([i,x,m(z*k),a],'contact');
     }
    for(const i of r(n))for(const a of [1,2]){measurementCases++;inject([-1,0,0,a],'measurement');}
   }
   totals[1].cat={num,prepCases,prepReject,verifyCases,verifyReject,touchCases,measurementCases,accepted,bins:all.size,collisions:collisions.size,
    unverifiedMidpointHooks:[...catCache].map(([weight,c])=>[weight,c.unverifiedMidpointHook]),
    collisionWitnesses:[...collisions.values()].slice(0,8)};
  }
  totals[1].timing={points,checks,dual,distinctCases:tested,bins:recovered.size,readoutControls,maxWeight};
 }
 return totals;
}
const results=[];
for(const [t,T] of G.entries()){
 const isHandle=fs(masks[t]).length!==fs(masks[t+1]).length;
 const root=cert.loop[t]%14;
 const impl=isHandle?compileHandle(masks[t],masks[t+1],root):compile(T,root);
 const {gates,route}=impl;
 let here=root;
 for(const g of gates){
  for(const v of r(14))if(act(gauss(v,here,root),g).join('')!==gauss(v,g[3],root).join(''))
   throw Error('intertwining failure');
  here=g[3];
 }
 // Basis equality on the entire physical data input, not just active logical basis,
 // and identity on the common carrier digit + two reservoir digits.
 for(const input of r(23).map(j=>unit(N,j)).concat(carrierX)){
  const out=gates.reduce((x,g)=>act(x,g),input);
  const ideal=apply(input.slice(0,23).concat(0),T).slice(0,23).concat(input.slice(23));
  if(out.join('')!==ideal.join(''))throw Error('native/abstract mismatch');
 }
 const scanCharge=impl.ell?stages[t+1].active_basis.map(x=>dot(impl.ell,lift(x))):null;
 let measured=faults(gates,t+1,root), chosen=null;
 const writeCount=impl.writes??sparse(impl.u).length;
 if(optimize&&!isHandle&&measured[1].collisions>0){
  const order=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
  const z=gates.slice(route.length,route.length+writeCount);
  let best=measured[1].collisions;
  for(const targetOrder of writeCount===6?[[0,1],[1,0]]:[[0]])for(const railOrder of order){
   const permutation=targetOrder.flatMap(j=>railOrder.map(k=>3*j+k));
   const candidate=gates.slice(0,route.length).concat(permutation.map(j=>z[j]),gates.slice(route.length+writeCount));
   const stats=faults(candidate,t+1,root);
   if(!stats[0].silent&&stats[1].collisions<best){
    best=stats[1].collisions;measured=stats;chosen=permutation;
   }
  }
 }
 if(!phase3 && !isHandle && measured[1].silent!==(scanCharge.some(Boolean)?6*writeCount:0))
  throw Error('phase obstruction prediction failed');
 results.push({stage:t+1,root,isHandle,scanCharge,routeHops:route.length,
  controlledWrites:writeCount,ell:impl.ell?sparse(impl.ell):null,
  forwardWalk:[...route],...(chosen?{chosen}:{}),faults:measured});
}
const summarize=results=>[0,1].map(h=>({
 cases:results.reduce((s,x)=>s+x.faults[h].cases,0),
 silent:results.reduce((s,x)=>s+x.faults[h].silent,0),
 collisionStages:results.filter(x=>x.faults[h].collisions).map(x=>x.stage),
 collisionBins:results.reduce((s,x)=>s+x.faults[h].collisions,0),
}));
const summary=summarize(results),middle=summarize(results.filter(x=>!x.isHandle));
if(!phase3&&(summary[0].cases!==74776||summary[1].cases!==8500||summary[0].silent!==180||middle[1].silent!==180||summary[0].collisionBins!==6421||summary[1].collisionBins!==289))
 throw Error('census drift '+JSON.stringify({summary,middle}));
if(phase3&&!optimize&&(summary[0].cases!==128648||summary[1].cases!==30296||
 summary[0].silent!==0||summary[1].silent!==0||summary[0].collisionBins!==5338||summary[1].collisionBins!==52))
 throw Error('phase3 census drift '+JSON.stringify(summary));
if(extract){
 const mode=process.env.ALL_EXTRACT?'all':'gauge';
 const accepted=results.reduce((a,b)=>a+b.faults[1].cat.accepted,0);
 const collisions=results.reduce((a,b)=>a+b.faults[1].cat.collisions,0);
 const expect={gauge:[5408,5022],all:[12392,11502]}[mode][+mix];
 if(!process.env.REPEAT&&expect!==null&&(expect!==accepted||collisions))throw Error('extraction census drift '+JSON.stringify({accepted,collisions}));
}
console.log(JSON.stringify({summary,middle,results},null,2));
}
const cert=JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8')).thresholds[0].SUM;
audit(cert);
