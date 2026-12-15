// Every elementary ideal Clifford gate location and native fermionic gauge loop.
const m=x=>(x%3+3)%3, assert=(b,s)=>{if(!b)throw Error(s)},V=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3)),key=a=>a.join(''),dot=(a,b)=>m(a.reduce((s,x,i)=>s+x*b[i],0));
function faults(compiler,emitter){
 let ops=[],mem=[],next=0;
 for(const s of compiler.steps){
  function add(g){let u=g.type==='SUM'?[mem[g.control],mem[g.target]]:g.type==='CZ'?[mem[g.i],mem[g.j]]:g.type==='SWAP'?[mem[g.i],mem[g.j]]:[mem[g.i]];ops.push({...g,u})}
  s.pre.forEach(add);
  if(s.case==='Fourier-fresh'){mem.push(next++);ops.push({type:'PREP',u:[mem.at(-1)]})}
  add({type:'F',i:mem.length-1});
  s.phaseControls.forEach(g=>add({type:'CZ',i:g.i,j:mem.length-1,power:g.power}));
  for(let k=0;k<s.extraZero;k++){mem.push(next++);ops.push({type:'PREP',u:[mem.at(-1)]})}
  s.post.forEach(add);assert(mem.length===s.s+1,'width');ops.push({type:'EMIT',u:[mem.pop()],vertex:s.vertex});
 }
 assert(next===20&&!mem.length,'registers');const A=emitter.adjacency,out=Array(20);for(let g of ops)if(g.type==='EMIT')out[g.vertex]=g.u[0];
 function prop(x,z,g){let [a,b]=g.u;if(g.type==='F'){let q=x[a];x[a]=m(-z[a]);z[a]=q}else if(g.type==='NEG'){x[a]=m(-x[a]);z[a]=m(-z[a])}else if(g.type==='SUM'){x[b]=m(x[b]+g.power*x[a]);z[a]=m(z[a]-g.power*z[b])}else if(g.type==='CZ'){z[a]=m(z[a]+g.power*x[b]);z[b]=m(z[b]+g.power*x[a])}else if(g.type==='SWAP'){[x[a],x[b]]=[x[b],x[a]];[z[a],z[b]]=[z[b],z[a]]}}
 // Verify propagated initial Z stabilizers agree with desired graph.
 for(let j=0;j<20;j++){let x=Array(20).fill(0),z=x.slice();z[j]=1;let start=ops.findIndex(g=>g.type==='PREP'&&g.u[0]===j);for(let g of ops.slice(start+1))prop(x,z,g);let X=out.map(q=>x[q]),Z=out.map(q=>z[q]);assert(Z.every((v,k)=>m(v-dot(A[k],X))===0),'graph stabilizer')}
 let counts={},patterns=new Map(),locationTypes={};
 for(let i=0;i<ops.length;i++){let g=ops[i];if(g.type==='EMIT')continue;locationTypes[g.type]=(locationTypes[g.type]||0)+1;
  for(let p of V(2*g.u.length).filter(p=>p.some(Boolean))){
   let x=Array(20).fill(0),z=x.slice();g.u.forEach((q,j)=>{x[q]=p[2*j];z[q]=p[2*j+1]});for(let h of ops.slice(i+1))prop(x,z,h);
   let X=out.map(q=>x[q]),Z=out.map(q=>z[q]),e=Z.map((q,j)=>m(q-dot(A[j],X))),tag;
   if(!e.some(Boolean))tag='harmless';else if(Array.from({length:4},(_,b)=>e.slice(5*b,5*b+5)).every(a=>a.every(q=>q===a[0]))){tag='localUndetected';let a=[0,5,10,15].map(j=>e[j]);patterns.set(key(a),a)}else tag='localDetected';
   counts[tag]=(counts[tag]||0)+1
  }
 }
 const pats=[...patterns.values()],tests=V(4).filter(a=>a.some(Boolean)&&a.find(Boolean)===1),cover=tests.map(a=>pats.map(p=>dot(a,p)!==0));
 const old=pats.filter(p=>p[0]===0&&p[3]===0);
 let best=null;
 function choose(start,selected,missing,d){if(!missing.length){best=selected;return true}if(!d)return false;for(let i=start;i<tests.length;i++)if(choose(i+1,[...selected,i],missing.filter(j=>!cover[i][j]),d-1))return true;return false}
 for(let d=1;d<=4;d++)if(choose(0,[],pats.map((_,i)=>i),d))break;
 return{locationTypes,counts,patterns:pats,oldChecksMissedPatterns:old,minimumChecks:best.length,checks:best.map(i=>tests[i]),scope:'all nonidentity Pauli faults after each ideal prep or elementary gate, one location at a time; no measurement or loss faults'}
}
function fermion(gauge){
 const adj=Array.from({length:80},()=>[]);for(let[a,b]of gauge.nativeEdges){adj[a].push(b);adj[b].push(a)}
 let cycle=null;function dfs(p){if(cycle)return;if(p.length===8){if(adj[p.at(-1)].includes(p[0]))cycle=p;return}for(let b of adj[p.at(-1)])if(!p.includes(b))dfs([...p,b])}
 dfs([0]);assert(cycle,'octagon');let rows=[];
 for(let N of [3,5,9])for(let cyclic of [true,false]){
  let half=(N-1)/2,basis=[],wrap=x=>cyclic?((x+half)%N+N)%N-half:x;
  for(let mask=0;mask<256;mask++){let occ=Array.from({length:8},(_,i)=>mask>>i&1);if(occ.reduce((s,x)=>s+x,0)!==4)continue;
   for(let f=-half;f<=half;f++){let e=[],v=f;for(let i=0;i<8;i++){v=wrap(v-occ[i]+ +(i%2===0));e.push(v)}if(v===f&&e.every(x=>Math.abs(x)<=half))basis.push({mask,e})}
  }
  const ix=new Map(basis.map((s,i)=>[s.mask+':'+s.e.join(','),i])),T=basis.map(()=>[]);let checks=0;
  function push(i,mask,e,sg){let j=ix.get(mask+':'+e.join(','));if(j===undefined)return;T[i].push([j,sg]);checks++}
  for(let i=0;i<basis.length;i++){let s=basis[i];for(let a=0;a<8;a++){let b=(a+1)%8,u=s.mask>>a&1,v=s.mask>>b&1;if(u===v)continue;let e=s.e.slice();e[a]=wrap(e[a]+u-v);push(i,s.mask^(1<<a)^(1<<b),e,a===7?-1:1)}
   for(let t of [-1,1])push(i,s.mask,s.e.map(x=>wrap(x+t)),1)
  }
  assert(T.every((r,i)=>r.every(([j,s])=>T[j].some(([k,t])=>k===i&&s===t))),'Hermitian');
  let i=ix.get('85:'+Array(8).fill(0).join(',')),start=i,sign=1;
  for(let a of [0,2,4,6,1,3,5,7]){let s=basis[i],b=(a+1)%8,e=s.e.slice();e[a]=wrap(e[a]+1);let j=ix.get((s.mask^(1<<a)^(1<<b))+':'+e.join(','));assert(j!==undefined,'exchange');let t=T[i].find(([q])=>q===j);assert(t,'hop');sign*=t[1];i=j}
  assert(T[i].some(([j,s])=>j===start&&s===1)&&sign===-1,'fermion holonomy');
  let moments=[];if(N===3){for(let boson of [true,false]){let trace=Array(10).fill(0);for(let i=0;i<basis.length;i++){let v=Array(basis.length).fill(0);v[i]=1;for(let k=1;k<=9;k++){let w=Array(basis.length).fill(0);for(let j=0;j<v.length;j++)if(v[j])for(let [l,s]of T[j])w[l]+=v[j]*(boson?1:s);v=w;trace[k]+=v[i]}}moments.push({boson,trace})}}
  rows.push({N,cyclic,dimension:basis.length,transitions:checks,fermionicExchangeSign:sign,moments})
 }
 return{cycle,rows,scope:'native octagon spinless staggered fermions and dynamical Abelian flux; not full 80-site many-body evolution'}
}
function memory(){
 let rows=[];for(let n of [2,3,4,5,8,16,32,64]){let t=2/n,eta=t*t*(1-t)**(n-2);rows.push({intervals:n,optimalTransfer:t,maximumNegativity:eta})}
 let checks=0;for(let n=2;n<=12;n++)for(let j=1;j<100;j++){let t=j/100,amp=Math.sqrt(t);for(let k=0;k<n-2;k++)amp*=Math.sqrt(1-t);amp*=Math.sqrt(t);assert(Math.abs(amp*amp-t*t*(1-t)**(n-2))<1e-12,'transfer');checks++}
 return{rows,checks,operatorSchmidtRank:9,scope:'single retained qutrit, identical partial swaps, deterministic reset after each nonfinal interval; operator Schmidt bound derived separately'}
}
function main(c,d){return{faults:faults(c,d.emitter),fermion:fermion(d.gauge),memory:memory()}}
const fs=require('fs');let c=JSON.parse(fs.readFileSync(__dirname+'/toe_20261215_emitter_compiler_results.json')).compiler,d=JSON.parse(fs.readFileSync(__dirname+'/toe_20261215_coherent_stream_gauge_results.json'));console.log(JSON.stringify(main(c,d),null,2));
