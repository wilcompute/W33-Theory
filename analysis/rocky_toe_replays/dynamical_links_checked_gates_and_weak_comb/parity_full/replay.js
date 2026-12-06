"use strict";
function main(n=8) {
  const ok=(x,s)=>{if(!x)throw Error(s)};
  const bit=i=>1n<<BigInt(i), b=(p,i)=>(p&bit(i))!==0n;
  const mask=(p,i)=>p&bit(i), wt=p=>{let r=0;for(;p;p&=p-1n)r++;return r};
  const q=(j,i)=>j*n+i, anc=3*n, res=bit(anc)-1n;
  const check=[], basis=[], span=new Map;
  let next=anc, ops=[];
  const op=(k,...d)=>ops.push({k,d});
  const prep=(i)=>op("R",i);
  const meas=(t,i)=>op(t,i);
  for(let i=0;i<anc;i++)prep(i);
  op("H",0); op("D",0); op("C",0,n); op("C",0,2*n);
  for(let j=0;j<3;j++){
    op("H",q(j,0));
    for(let i=1;i<n;i++)op("C",q(j,0),q(j,i));
  }
  const catX=j=>Array.from({length:n},(_,i)=>["X",q(j,i)]);
  for(let j=0;j<3;j++)for(let i=1;i<n;i++)check.push([["Z",q(j,i-1)],["Z",q(j,i)]]);
  check.push([...catX(0),...catX(1)],[...catX(1),...catX(2)],
             [["Y",0],...catX(0).slice(1),["Z",n],["Z",2*n]]);
  for(const s of check){
    let x=0n,z=0n;
    for(const [k,i] of s){
      if(k!=="Z")x|=bit(i);
      if(k!=="X")z|=bit(i);
    }
    basis.push(x|(z<<BigInt(anc)));
  }
  function reduce(v,insert=false){
    while(v){
      const a=v&-v;
      if(span.has(a))v^=span.get(a);
      else {if(insert){span.set(a,v);return 0n} return v}
    }
    return 0n;
  }
  for(const v of basis)reduce(v,true);
  ok(span.size===anc,"resource stabilizer rank");
  const local=new Map([[0n,0]]);
  for(let i=0;i<anc;i++)for(let k=1;k<4;k++){
    const v=reduce((k&1?bit(i):0n)|(k&2?bit(anc+i):0n));
    if(!local.has(v)) local.set(v,i+1);
  }
  const firstVerification=ops.length;
  for(const s of check){
    const w=s.length, m=Array.from({length:w},()=>next++);
    for(const i of m)prep(i);
    op("H",m[0]);
    for(let i=1;i<w;i++)op("C",m[0],m[i]);
    for(let i=1;i<w;i++){
      const v=next++;prep(v);op("C",m[i-1],v);op("C",m[i],v);meas("B",v);
    }
    for(let i=0;i<w;i++){
      const [k,j]=s[i];
      if(k==="Y")op("D",j);
      op(k==="Z"?"P":"C",m[i],j);
      if(k==="Y")op("S",j);
    }
    for(let i=0;i<w;i++)meas(i?"X":"A",m[i]);
  }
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
  let nTot=0,nAccepted=0,nRejected=0,prepOK=0,clean=0,atMostOne=0;
  const countBy={};
  for(let f=0;f<ops.length;f++)for(const e of errors(ops[f])){
    nTot++;
    const rk=f<firstVerification?"resourcePrep":"resourceVerification";
    if(!countBy[rk])countBy[rk]={checked:0,rejected:0,clean:0,oneRail:0};
    countBy[rk].checked++;
    let g0=ops[f], x=e[0],z=e[1],bad=false,h=0;
    const start=["X","A","B"].includes(g0.k)?f:f+1;
    for(let k=start;k<ops.length;k++){
      const g=ops[k];
      let a;
      [x,z,a]=update([x,z],g);
      if(g.k==="A"){ok(h===0,"meter phase accumulation");h=a}
      if(g.k==="X")h^=a;
      if(g.k==="B"&&a){bad=true;break;}
      if(g.k==="X"&&k+1<ops.length&&ops[k+1].k==="R" || g.k==="X"&&k+1===ops.length){
        if(h){bad=true;break;}
        h=0;
      }
    }
    if(bad){nRejected++;countBy[rk].rejected++;continue}
    nAccepted++;
    const u=reduce((x&res)|((z&res)<<BigInt(anc)));
    ok(local.has(u),"accepted correlated resource defect");
    if(rk==="resourcePrep"){ok(u===0n,"bad preparation passed");prepOK++}
    if(u){atMostOne++;countBy[rk].oneRail++}else{clean++;countBy[rk].clean++}
  }
  // Decode every single Pauli on the resource, every location-Pauli on a
  // transverse data coupling, and all resource outcome flips.
  let paths=0,maxData=0,maxRead=0;
  const run=(x=0n,z=0n,fault=null,read=-1)=>{
    let flips=0;
    for(let j=0;j<3;j++){
      for(let i=0;i<n;i++){
        const a=q(j,i), t=anc+i;
        [x,z]=update([x,z],{k:"C",d:[a,t]});
        if(fault&&fault[0]===a){x^=fault[1];z^=fault[2]}
      }
      const data=(x|z)>>BigInt(anc);
      maxData=Math.max(maxData,wt(data));
      ok(wt(data)<=1,"bad spread");
      // Documented ideal, phase-independent correction between cat blocks.
      x&=res;z&=res;
      let m=0;
      for(let i=0;i<n;i++)m^=+(b(z,q(j,i))!==(read===q(j,i)));
      flips+=m;
    }
    maxRead=Math.max(maxRead,flips);
    ok(flips<=1,"wrong majority");
    paths++;
  };
  for(let i=0;i<anc;i++)for(const [x,z] of errors({k:"R",d:[i]}))run(x,z);
  for(let j=0;j<3;j++)for(let i=0;i<n;i++){
    const a=q(j,i), t=anc+i;
    for(const [x,z] of errors({k:"C",d:[a,t]}))run(0n,0n,[a,x,z]);
    run(0n,0n,null,a);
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
  for(let j=0;j<3;j++){
    for(let i=0;i<n;i++)op("C",q(j,i),anc+supports[i]);
    for(let i=0;i<n;i++){marks.set(ops.length,["cat",j]);meas("X",q(j,i));}
    if(j<2){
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
  let monTrials=0,monRej=0,monMaxData=0,monMaxParity=0,monAcc=0,noFeedWitness=0;
  const classCount={};
  const mkMask=a=>a.reduce((z,i)=>z|bit(anc+i),0n), pMask=mkMask(supports), sMask=mkMask(monitor);
  const dataMask=(bit(130)-1n)<<BigInt(anc);
  function online(e,f=-1){
    const h=[0,0,0],m=[0,0],end=[0,0,0];
    let x=f<0?e[0]:0n,z=f<0?e[1]:0n,bad=false;
    for(let k=0;k<ops.length;k++){
      const g=ops[k], pre=k===f&&["X","B"].includes(g.k);
      if(pre){x^=e[0];z^=e[1]}
      let a;[x,z,a]=update([x,z],g);
      if(a&&g.k==="B"){bad=true;break}
      if(a&&g.k==="X"){const [t,j]=marks.get(k);(t==="cat"?h:t==="monitor"?m:end)[j]^=a;}
      if(k===f&&!pre){x^=e[0];z^=e[1]}
    }
    monTrials++;
    const key=f<0?"resourceError":ops[f].k;
    if(!classCount[key])classCount[key]={checked:0,rejected:0};
    classCount[key].checked++;
    if(bad){monRej++;classCount[key].rejected++;return}
    monAcc++;
    let dataWeight=Infinity;
    for(let k=0;k<8;k++){
      let u=x;
      for(let r=0;r<3;r++)if(k>>r&1)u^=mkMask(selectors[r]);
      dataWeight=Math.min(dataWeight,wt((u|z)&dataMask));
    }
    monMaxData=Math.max(monMaxData,dataWeight);
    ok(dataWeight<=1,"bad data spread at "+f+" with Pauli "+e.join(","));
    const relevant=end[0]&end[1]&end[2];
    if(h[0]+h[1]+h[2]>1)noFeedWitness++;
    const k=h[0]+(h[1]^(relevant&m[0]))+(h[2]^(relevant&m[1]));
    monMaxParity=Math.max(monMaxParity,k);
    ok(k<=1,"monitor-conditioned majority wrong at "+f+" "+e.join(","));
  }
  for(let i=0;i<anc;i++)for(const e of errors({k:"R",d:[i]}))online(e);
  for(let k=0;k<ops.length;k++)for(const e of errors(ops[k]))online(e,k);
  const monitorSchedule={support:monitor.length,terminalSupports:selectors.map(x=>x.length),locations:ops.length,monTrials,monRej,monAcc,monMaxData,monMaxParity,noFeedWitness,classCount};
  return {monitorSchedule,blockSize:n,resourceRails:anc,checkedStabilizers:check.length,offlineLocations,
    nTot,nAccepted,nRejected,prepOK,clean,atMostOne,countBy,paths,maxData,maxRead,
    allOnlineFaultCount:16*anc};
}
console.log(JSON.stringify(main(),null,2));

