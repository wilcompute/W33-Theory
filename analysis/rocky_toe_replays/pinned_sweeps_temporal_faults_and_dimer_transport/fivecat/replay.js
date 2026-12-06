"use strict";
function main(n=8) {
  const ok=(x,s)=>{if(!x)throw Error(s)};
  const bit=i=>1n<<BigInt(i), b=(p,i)=>(p&bit(i))!==0n;
  const mask=(p,i)=>p&bit(i), wt=p=>{let r=0;for(;p;p&=p-1n)r++;return r};
  const q=(j,i)=>j*n+i, anc=5*n, res=bit(anc)-1n;
let ops=[]; const op=(k,...d)=>ops.push({k,d}); const prep=i=>op("R",i); const meas=(t,i)=>op(t,i);
  function update(e,g){
    let [x,z]=e;
    const [i,j]=g.d, k=g.k;
    let f=0;
    if(k==="H"){
      if(b(x,i)!==b(z,i)){x^=bit(i);z^=bit(i)}
    } else if(k==="S"||k==="D"){
      if(b(x,i))z^=bit(i);
    } else if(k==="C"){
      if(b(x,i))x^=bit(j);
      if(b(z,j))z^=bit(i);
    } else if(k==="P"){
      if(b(x,i))z^=bit(j);
      if(b(x,j))z^=bit(i);
    } else if(k==="R"){
      x&=~bit(i);z&=~bit(i);
    } else if(k==="X"||k==="A"||k==="B"){
      f=+(k==="B"?b(x,i):b(z,i));
      x&=~bit(i);z&=~bit(i);
    } else throw Error(k);
    return [x,z,f];
  }
  function errors(g){
    const ds=g.d, out=[];
    for(let bits=1;bits<4**ds.length;bits++) {
      // For X/Z-basis readout faults use a single classical outcome flip.
      if(["X","A","B"].includes(g.k)&&bits!==(g.k==="B"?1:2))continue;
      let x=0n,z=0n,b0=bits;
      for(const i of ds){if(b0&1)x^=bit(i);if(b0&2)z^=bit(i);b0>>=2}
      out.push([x,z]);
    }
    return out;
  }
  const norm=a=>{let k=a.find(x=>x!==0);return a.map(x=>(x*k)%3);};
  const idx=a=>a.reduce((v,x,i)=>v+x*3**i,0);
  const points=Array.from({length:80},(_,i)=>i+1).map(k=>Array.from({length:4},(_,j)=>Math.floor(k/3**j)%3)).filter(x=>x.find(y=>y)!==2);
  const lines=new Map();
  for(let i=0;i<40;i++)for(let j=0;j<i;j++){
    const a=points[i],b=points[j], row=[a,b,...[1,2].map(k=>norm(a.map((x,w)=>(x+k*b[w])%3)))];
    lines.set(row.map(idx).sort((x,y)=>x-y).join(","),row);
  }
  ok(lines.size===130,"PG line count");
  const rankOne=x=>(x[0]*x[3]-x[1]*x[2])%3===0;
  const matching=new Set([[1,0],[0,1],[1,1],[1,2]].map(([u,v])=>idx(norm([u*u,u*v,u*v,v*v].map(k=>k%3)))));
  const supports=[], monitor=[];
  let i0=0;
  for(const L of lines.values()){
    const qL=L.every(rankOne), sat=L.filter(x=>matching.has(idx(x))).length;
    if(qL){supports.push(i0);ok(sat===1,"perfect matching on transversal quadric");}
    if(sat%2)monitor.push(i0);
    i0++;
  }
  ok(supports.length===8,"quadric weight");
  const us=[[1,0],[0,1],[1,1],[1,2]];
  const Pmask=A=>A.reduce((v,i)=>v|bit(i),0n);
  const A=Pmask(supports), pList=[[0,1,2,3],[0,1,3,2],[1,0,2,3]];
  const selectors=pList.map(p=>{
    const M=new Set(us.map(([u,v],j)=>{const [c,d]=us[p[j]];return idx(norm([u*c,u*d,v*c,v*d].map(k=>k%3)));}));
    return [...lines.values()].map((L,i)=>L.filter(x=>M.has(idx(x))).length%2?i:-1).filter(i=>i>=0);
  });
  const cand=selectors.map(Pmask);
  ok((cand[0]&cand[1]&cand[2])===A,"three monitors must isolate P");
  ok(cand[0]===Pmask(monitor),"first monitor equals S");
  const offlineLocations=ops.length; ops=[]; let nextWire=anc+130, marks=new Map();
  for(let j=0;j<5;j++){
    for(let i=0;i<n;i++)op("C",q(j,i),anc+supports[i]);
    for(let i=0;i<n;i++){marks.set(ops.length,["cat",j]);meas("X",q(j,i));}
    if(j<4){
      const m=monitor.map(()=>nextWire++);
      for(const i of m)prep(i);
      op("H",m[0]);for(let i=1;i<m.length;i++)op("C",m[0],m[i]);
      for(let i=1;i<m.length;i++){
        const w=nextWire++; prep(w); op("C",m[i-1],w);op("C",m[i],w);meas("B",w);
      }
      for(let i=0;i<m.length;i++)op("C",m[i],anc+monitor[i]);
      for(const i of m){marks.set(ops.length,["monitor",j]);meas("X",i);}
    }
  }
  for(let j=0;j<3;j++){
    const support=selectors[j],m=support.map(()=>nextWire++);
    for(const i of m)prep(i);
    op("H",m[0]);for(let i=1;i<m.length;i++)op("C",m[0],m[i]);
    for(let i=1;i<m.length;i++){
      const w=nextWire++; prep(w); op("C",m[i-1],w);op("C",m[i],w);meas("B",w);
    }
    for(let i=0;i<m.length;i++)op("C",m[i],anc+support[i]);
    for(const i of m){marks.set(ops.length,["final",j]);meas("X",i);}
  }
  const dataMask=(bit(130)-1n)<<BigInt(anc);
  const sm=selectors.map(a=>a.reduce((z,i)=>z|bit(anc+i),0n));
  // A Pauli propagated through a Clifford measurement circuit adds its
  // outcome flips and output Pauli linearly. Do not stop at a reject:
  // another fault can cancel that very flag.
  function profile(e,f=-1){
    let x=f<0?e[0]:0n,z=f<0?e[1]:0n, flags=0n,h=0,m=0,end=0;
    for(let k=Math.max(0,f);k<ops.length;k++){
      const g=ops[k],pre=k===f&&["X","B"].includes(g.k);
      if(pre){x^=e[0];z^=e[1]}
      let a;[x,z,a]=update([x,z],g);
      if(a&&g.k==="B")flags^=bit(k);
      if(a&&g.k==="X"){const [t,j]=marks.get(k);if(t==="cat")h^=1<<j;else if(t==="monitor")m^=1<<j;else end^=1<<j;}
      if(k===f&&!pre){x^=e[0];z^=e[1]}
    }
    x=(x&dataMask)>>BigInt(anc);z=(z&dataMask)>>BigInt(anc);
    // Canonicalize modulo the known X monitor stabilizers, preserving
    // only the remaining relative-branch Pauli and full classical signature.
    let best=x;
    for(let j=1;j<8;j++){
      let y=x;for(let k=0;k<3;k++)if(j>>k&1)y^=sm[k]>>BigInt(anc);
      if(y<best)best=y;
    }
    return {x:best,z,flags,h,m,end,f,e:e.map(x=>x.toString(16))};
  }
  const incoming=[];
  for(let i=0;i<130;i++)for(const e of errors({k:"R",d:[anc+i]}))
    incoming.push({...profile(e),site:i});
  const loc=[];
  for(let k=0;k<ops.length;k++)for(const e of errors(ops[k]))loc.push(profile(e,k));
  const zero=profile([0n,0n]);
  const possible=[0n, ...Array.from({length:130},(_,i)=>bit(i))];
  const mon=sm.map(x=>x>>BigInt(anc));
  const reduceX=x=>{
    let best=x;for(let k=1;k<8;k++){
      let y=x;for(let j=0;j<3;j++)if(k>>j&1)y^=mon[j];
      if(y<best)best=y;
    }return best;
  };
  // Enumerate exact atMostWeightOne output Pauli pairs modulo monitor stabilizers for O(1) classification.
  const atMostWeightOne=new Map;
  for(let j=0;j<131;j++){
    const x=possible[j],u=reduceX(x);
    if(j)atMostWeightOne.set(x,new Set([0n,u]));
    else atMostWeightOne.set(0n,new Set(possible.map(reduceX)));
  }
  const badFrame=(h,m,end)=> +(wt(BigInt(h^((end===7)?m<<1:0)))>2);
  const serialize=p=>({...p,x:p.x.toString(16),z:p.z.toString(16),flags:p.flags.toString(16),gate:p.f<0?null:ops[p.f]});
  function census(A,B,same=false){
    const counts={pairs:0,rejected:0,accepted:0,atMostWeightOneRightFrame:0,atMostWeightOneWrongFrame:0,aboveWeightOneRightFrame:0,aboveWeightOneWrongFrame:0},witness={};
    for(let i=0;i<A.length;i++)for(let j=same?i+1:0;j<B.length;j++){
      const a=A[i],b=B[j];
      if(same&&a.f===b.f)continue;
      counts.pairs++;
      if(a.flags!==b.flags){counts.rejected++;continue;}
      counts.accepted++;
      const z=a.z^b.z,x=a.x^b.x;
      const correct=atMostWeightOne.get(z)?.has(reduceX(x))??false;
      const wrong=badFrame(a.h^b.h,a.m^b.m,a.end^b.end);
      const key=(correct?"atMostWeightOne":"aboveWeightOne")+(wrong?"WrongFrame":"RightFrame");
      counts[key]++;
      if(!witness[key])witness[key]=[serialize(a),serialize(b)];
    }
    return {counts,witness};
  }
  const incomingOnly=census(incoming,[zero]), oneFault=census(loc,[zero]), incomingPlusFault=census(incoming,loc);
  
// An exact accepted-pair census: group first by equal flag word, then by
// parity/data signature. Different physical events with the same profile add
// multiplicity; subtract same-location pairs before reporting.
const grouped=new Map();
for(const p of loc){
  const f=p.flags.toString(16);
  if(!grouped.has(f))grouped.set(f,new Map());
  const k=[p.x,p.z,p.h,p.m,p.end].join("/");
  const group=grouped.get(f);
  if(!group.has(k))group.set(k,{p,n:0,locs:new Map()});
  const g=group.get(k);g.n++;g.locs.set(p.f,1+(g.locs.get(p.f)||0));
}
const pairs={pairs:loc.length*(loc.length-1)/2,accepted:0,wrong:0,wrongWithWeightAtMostOne:0,aboveWeightOneRightFrame:0,signatureClasses:[...grouped.values()].reduce((a,b)=>a+b.size,0)};
const localCounts=new Map();for(const p of loc)localCounts.set(p.f,1+(localCounts.get(p.f)||0));
for(const n of localCounts.values())pairs.pairs-=n*(n-1)/2;
for(const group of grouped.values()){
  const gs=[...group.values()];
  for(let i=0;i<gs.length;i++)for(let j=i;j<gs.length;j++){
    const a=gs[i],b=gs[j],p=a.p,q=b.p;
    let w=(i===j)?a.n*(a.n-1)/2:a.n*b.n;
    for(const [f,n] of a.locs)w-=i===j?n*(n-1)/2:n*(b.locs.get(f)||0);
    if(!w)continue;
    pairs.accepted+=w;
    const x=p.x^q.x,z=p.z^q.z;
    const good=atMostWeightOne.get(z)?.has(reduceX(x))??false;
    if(badFrame(p.h^q.h,p.m^q.m,p.end^q.end)){pairs.wrong+=w;if(good)pairs.wrongWithWeightAtMostOne+=w;}
    else if(!good)pairs.aboveWeightOneRightFrame+=w;
  }
}
pairs.rejected=pairs.pairs-pairs.accepted;
const pa=loc.find(p=>p.f===0&&p.x===0n&&p.z===1n&&p.h===30);
const pb=loc.find(p=>p.f===996&&p.x===0n&&p.z===1n&&p.h===16);
ok(pa&&pb&&pa.flags===0n&&pb.flags===0n&&pa.end===pb.end&&badFrame(pa.h^pb.h,pa.m^pb.m,0),"clean-output same-rail witness");
const witness=[serialize(pa),serialize(pb)];
// Indistinguishable two-fault worlds: same flags, inter-monitor and final
// signatures, zero residual data, but all five cat parity bits complementary.
function findWorld(onTarget, targetH){
  for(let i=0;i<loc.length;i++){
    const p=loc[i];
    if(p.x||wt(p.z)!==1||Boolean(p.z&A)!==onTarget||p.flags)continue;
    for(let j=i+1;j<loc.length;j++){
      const q=loc[j];
      if(p.f===q.f||q.x||p.z!==q.z||q.flags)continue;
      if((p.h^q.h)===targetH&&(p.m^q.m)===15&&p.end===q.end)
        return [serialize(p),serialize(q)];
    }
  }
}
const ambiguity={target:findWorld(true,31),spectator:findWorld(false,0)};
ok(ambiguity.target&&ambiguity.spectator,"two identical records with opposite branches");
const readouts=loc.filter(p=>p.f>=0&&marks.get(p.f)?.[0]==="cat"&&ops[p.f].k==="X");
let readoutPairs=0;
for(let i=0;i<readouts.length;i++)for(let j=i+1;j<readouts.length;j++){
 const a=readouts[i],b=readouts[j];ok(!badFrame(a.h^b.h,a.m^b.m,a.end^b.end),"two readouts");readoutPairs++;
}
const rails=[];
for(let i=0;i<anc;i++)for(const e of errors({k:"R",d:[i]}))rails.push(profile(e));
const resourceRail=census(rails,[zero]); 
ok(resourceRail.counts.atMostWeightOneRightFrame===120,"all resource carriers");

  ok(!incomingOnly.counts.atMostWeightOneWrongFrame&&!oneFault.counts.atMostWeightOneWrongFrame&&!oneFault.counts.aboveWeightOneWrongFrame,'single frame'); return {locations:ops.length, faults:loc.length,incomingOnly,oneFault,incomingPlusFault,pairs,witness,ambiguity,readoutPairs,resourceRail};
}
console.log(JSON.stringify(main(),null,2));
