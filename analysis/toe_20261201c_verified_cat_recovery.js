const D=require('../data/toe_20261201b_outer_css_block_fault.json');
function run(D){
const I=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),zero=n=>I(n).map(()=>0),add=(a,b,k=1)=>a.map((v,i)=>mod(v+k*b[i])),key=a=>a.join(""),ok=(v,m)=>{if(!v)throw Error(m)};
const n=7,checks=[...D.X.map(r=>({kind:"X",r})),...D.Z.map(r=>({kind:"Z",r}))];
function span(A){let R=[zero(n)];for(let a of A)R=R.flatMap(r=>I(3).map(k=>add(r,a,k)));return new Set(R.map(key))}
const SX=span(D.X),SZ=span(D.Z),synd=e=>checks.map(c=>c.kind==="X"?mod(-dot(c.r,e.z)):dot(c.r,e.x)),skey=e=>key(synd(e)),decoder=new Map();
decoder.set("000000",{x:zero(n),z:zero(n)});
for(let i=0;i<n;i++)for(let x of I(3))for(let z of I(3)){if(!x&&!z)continue;let e={x:zero(n),z:zero(n)};e.x[i]=x;e.z[i]=z;ok(!decoder.has(skey(e)),"decoder");decoder.set(skey(e),e)}
function equivalent(a,b){return SX.has(key(add(a.x,b.x,-1)))&&SZ.has(key(add(a.z,b.z,-1)))}
function circuit(c){let supp=I(n).filter(i=>c.r[i]),w=supp.length,cat=I(w).map(i=>n+i),v=n+w,ops=[];
for(let i of cat)ops.push({t:"idle",sites:[i],label:"cat_prepare"});for(let j=1;j<w;j++)ops.push({t:"SUM",a:cat[0],b:cat[j],r:1,sites:[cat[0],cat[j]],label:"fanout"});
for(let j=0;j<w-1;j++){ops.push({t:"reset",a:v,sites:[v],label:"verify_prepare"},{t:"SUM",a:cat[j],b:v,r:1,sites:[cat[j],v],label:"verify_SUM"},{t:"SUM",a:cat[j+1],b:v,r:2,sites:[cat[j+1],v],label:"verify_SUM"},{t:"idle",sites:[v],label:"verify_measure"},{t:"verify",a:v,sites:[],label:"verify"})}
for(let j=0;j<w;j++)ops.push({t:c.kind==="X"?"SUM":"CZ",a:cat[j],b:supp[j],r:c.r[supp[j]],sites:[cat[j],supp[j]],label:"data_couple"});
for(let i of cat)ops.push({t:"idle",sites:[i],label:"cat_measure"});
return {ops,cat,N:v+1}}
function simulate(C,step,vals){let x=zero(C.N),z=zero(C.N);for(let k=0;k<C.ops.length;k++){let o=C.ops[k],{a,b,r}=o;if(o.t==="SUM"){x[b]=mod(x[b]+r*x[a]);z[a]=mod(z[a]-r*z[b])}if(o.t==="CZ"){z[b]=mod(z[b]+r*x[a]);z[a]=mod(z[a]+r*x[b])}if(o.t==="reset"){x[a]=z[a]=0}if(o.t==="verify"&&x[a])return null;if(k===step)o.sites.forEach((i,j)=>{x[i]=mod(x[i]+vals[j]%3);z[i]=mod(z[i]+Math.floor(vals[j]/3))})}
return {e:{x:x.slice(0,n),z:z.slice(0,n)},measurement:mod(C.cat.reduce((s,i)=>s+z[i],0))}}
let counts=[],events=[];for(let i=0;i<checks.length;i++){let C=circuit(checks[i]),stat={kind:checks[i].kind,weight:C.cat.length,total:0,rejected:0,accepted:0,nontrivialData:0,wrongReadout:0};for(let k=0;k<C.ops.length;k++){let o=C.ops[k],num=o.sites.length;for(let p=1;p<9**num;p++){stat.total++;let a=simulate(C,k,I(num).map(j=>Math.floor(p/9**j)%9));if(!a){stat.rejected++;continue}stat.accepted++;let dec=decoder.get(skey(a.e));ok(dec&&equivalent(a.e,dec),"uncontained "+i+" "+k+" "+p);if(skey(a.e)!=="000000")stat.nontrivialData++;if(a.measurement!==synd(a.e)[i])stat.wrongReadout++;events.push({i,...a})}}
counts.push(stat)}
function repeat(event,round){let e={x:zero(n),z:zero(n)},last=null,seen=0;for(let r=0;r<5;r++){let s=[];for(let i=0;i<6;i++){if(r===round&&i===event.i){e=event.e;s.push(event.measurement)}else s.push(synd(e)[i])}let k=key(s);if(k===last){let d=decoder.get(k);ok(d,"invalid repeated syndrome");let rem={x:add(e.x,d.x,-1),z:add(e.z,d.z,-1)},single=decoder.get(skey(rem));ok(single&&equivalent(rem,single),"FT correction");return r+1}last=k}throw Error("no stop")}
let repeatCount=0,maxRounds=0;for(let event of events)for(let r of [0,1]){maxRounds=Math.max(maxRounds,repeat(event,r));repeatCount++}
return {checks:counts,acceptedFaults:events.length,repeatCount,maxRounds,idealSingleErrorRecovery:decoder.size-1,scope:"Abstract seven-block qutrit Clifford circuit Pauli fault audit, one fault and no input error OR one input error and fault-free correction. Verified cat preparation, adjacent parity verification, controlled Pauli transversal one cat per data block, individual X readouts, two consecutive equal full syndromes. All nonidentity Pauli faults after each one-/two-qutrit location enumerated, rejected cat discarded. No leakage, coherent multi-location errors, physical exchange control synthesis, correlated faults or threshold theorem. Idle data single-site faults are trivially one error and fit same repeated-syndrome argument."}}
console.log(JSON.stringify(run(D),null,2));
