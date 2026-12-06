"use strict";
function main(n=8) {
  const ok=(x,s)=>{if(!x)throw Error(s)};
  const bit=i=>1n<<BigInt(i), b=(p,i)=>(p&bit(i))!==0n;
  const mask=(p,i)=>p&bit(i), wt=p=>{let r=0;for(;p;p&=p-1n)r++;return r};
  const q=(j,i)=>j*n+i, anc=5*n, res=bit(anc)-1n;
  const check=[], basis=[], span=new Map;
  let next=anc, ops=[];
  const op=(k,...d)=>ops.push({k,d});
  const prep=(i)=>op("R",i);
  const meas=(t,i)=>op(t,i);
  for(let i=0;i<anc;i++)prep(i);
  op("H",0); op("D",0); for(let j=1;j<5;j++)op("C",0,j*n);
  for(let j=0;j<5;j++){
    op("H",q(j,0));
    for(let i=1;i<n;i++)op("C",q(j,0),q(j,i));
  }
  const catX=j=>Array.from({length:n},(_,i)=>["X",q(j,i)]);
  for(let j=0;j<5;j++)for(let i=1;i<n;i++)check.push([["Z",q(j,i-1)],["Z",q(j,i)]]);
  for(let j=0;j<4;j++)check.push([...catX(j),...catX(j+1)]);
  check.push([["Y",0],...catX(0).slice(1),...Array.from({length:4},(_,j)=>["Z",(j+1)*n])]);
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
console.log(JSON.stringify({resourceRails:anc,checks:check.length,locations:ops.length,nTot,nAccepted,nRejected,prepOK,clean,atMostOne,countBy},null,2)); } main();

