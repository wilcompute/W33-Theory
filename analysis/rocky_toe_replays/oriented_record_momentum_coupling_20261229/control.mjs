const M=x=>(x%3+3)%3,A=x=>{if(!x)throw Error('assert')};
const v=[1,2,0],S=[v.concat(v,v),...Array.from({length:3},(_,i)=>Array.from({length:9},(_,j)=>+(Math.floor(j/3)===i)))],L=v.flatMap(a=>v.map(b=>M(a*b)));
const dot=(a,b)=>M(a.reduce((s,x,i)=>s+x*b[i],0)),syn=(x,z)=>S.map(s=>dot(s,x)).concat(S.map(s=>dot(s,z))).join('');
const zero=()=>Array(9).fill(0);
let decoder=new Map();for(let i=-1;i<9;i++)for(let x=0;x<3;x++)for(let z=0;z<3;z++){if(i<0?(x||z):(!x&&!z))continue;let a=zero(),b=zero();if(i>=0){a[i]=x;b[i]=z;}decoder.set(syn(a,b),[dot(a,L),dot(b,L)]);}
const w=(a,j)=>[M(a+j),M(a-j),a],words=[];
for(let j=0;j<3;j++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){let J=w(a,j);words.push({j,x:[...w(b,J[0]),...w(c,J[1]),...w(d,J[2])]});}
const dec=new Map();for(let {j,x} of words){let ins=a=>{let k=a.join('');A(!dec.has(k)||dec.get(k)===j);dec.set(k,j);};ins(x);for(let i=0;i<9;i++)for(let e=1;e<3;e++){let a=[...x];a[i]=M(a[i]+e);ins(a);}}
const readCache=new Map();
function read(x){let k=x.join('');if(readCache.has(k))return readCache.get(k);let n=0;for(let {j,x:a} of words){let q=dec.get(a.map((v,i)=>M(v+x[i])).join(''));if(q!==undefined){A(q===j);n++;}}readCache.set(k,n);return n;}
// Collision: negate B; SUM A→B; negate A; inverse SUM B→A.
let gates=[['N',1],['S',0,1,1],['N',0],['S',1,0,-1]];
for(let x=0;x<3;x++)for(let j=0;j<3;j++){let b=M(-j+x),a=M(-x-b);A(a===M(x-2*j)&&b===M(x-j));}
let faults=[];
for(let i=0;i<9;i++)for(let l=0;l<4;l++)for(let f=1;f<(gates[l][0]==='N'?9:81);f++){
 let x=[0,0],z=[0,0],g=gates[l],q=f;
 for(let k of g[0]==='N'?[g[1]]:[0,1]){x[k]=q%3;q=Math.floor(q/3);z[k]=q%3;q=Math.floor(q/3);}
 for(let k=l+1;k<4;k++){let [op,a,b,s]=gates[k];if(op==='N'){x[a]=M(-x[a]);z[a]=M(-z[a]);}else{x[b]=M(x[b]+s*x[a]);z[a]=M(z[a]-s*z[b]);}}
 faults.push({i,l,f,x,z});
}
// readout shift after circuit, and data idle Pauli after circuit.
for(let i=0;i<9;i++){for(let e=1;e<3;e++)faults.push({i,l:4,f:e,x:[0,e],z:[0,0]});for(let f=1;f<9;f++)faults.push({i,l:5,f,x:[f%3,0],z:[Math.floor(f/3),0]});}
function assess(fs){
 let x=zero(),z=zero(),b=zero();
 for(let f of fs){x[f.i]=M(x[f.i]+f.x[0]);z[f.i]=M(z[f.i]+f.z[0]);b[f.i]=M(b[f.i]+f.x[1]);}
 let c=decoder.get(syn(x,z));if(c===undefined)return 0;
 A(c[0]===dot(x,L)&&c[1]===dot(z,L));return read(b);
}
let singles={total:0,success:0,flag:0,mixed:0},pairs={total:0,success:0,flag:0,mixed:0,acceptedRecordWords:0};
function tally(o,n){o.total++;o[n===243?'success':n===0?'flag':'mixed']++;if('acceptedRecordWords'in o)o.acceptedRecordWords+=n;}
for(let a of faults)tally(singles,assess([a]));
for(let i=0;i<faults.length;i++)for(let j=i+1;j<faults.length;j++)if(faults[i].i!==faults[j].i||faults[i].l!==faults[j].l)tally(pairs,assess([faults[i],faults[j]]));
// Exact T collision injection branch correction from known e.
// After affine correction, phase is zeta9^(x-e mod3); correction diagonal cube phase.
let phaseChecks=0,corrections=[];
for(let e=0;e<3;e++){let f=[];for(let x=0;x<3;x++){let c=(x-e+3)%3;let q=(x-e-c)/3;A(M(c+3*q+e-x)===0); // integer exponent identity below
 A(c+3*q+e===x);f.push(M(q));phaseChecks++;}corrections.push({e,f});}
// Wrong label: residual shift 2(delta), nonzero for any wrong delta.
let wrong=0;for(let e=0;e<3;e++)for(let f=0;f<3;f++)if(e!==f)for(let x=0;x<3;x++){A(M(2*f-M(2*e-x))!==x);wrong++;}

// Replace receiver syndrome oracle by destructive teleportation into a clean encoded Bell output.
// Measured blocks A=receiver, B=program record, C=input half of Bell pair.
// Gates N_B,SUM A→B,N_A,-SUM B→A,-SUM A→C,F_A.
const tg=[...gates,['S',0,2,-1],['F',0]];
let tf=[];
for(let i=0;i<9;i++)for(let l=0;l<tg.length;l++)for(let f=1;f<(tg[l][0]==='S'?81:9);f++){
 let x=[0,0,0],z=[0,0,0],g=tg[l],q=f;
 for(let k of g[0]==='S'?[g[1],g[2]]:[g[1]]){x[k]=q%3;q=Math.floor(q/3);z[k]=q%3;q=Math.floor(q/3);}
 for(let k=l+1;k<tg.length;k++){let [op,a,b,s]=tg[k];if(op==='N'){x[a]=M(-x[a]);z[a]=M(-z[a]);}else if(op==='F'){[x[a],z[a]]=[M(-z[a]),x[a]];}else{x[b]=M(x[b]+s*x[a]);z[a]=M(z[a]-s*z[b]);}}
 tf.push({i,l,f,x});
}
for(let i=0;i<9;i++)for(let b=0;b<3;b++)for(let f=1;f<3;f++){let x=[0,0,0];x[b]=f;tf.push({i,l:6+b,f,x});}
function teleAssess(fs){let ar=[zero(),zero(),zero()];for(let f of fs)for(let j=0;j<3;j++)ar[j][f.i]=M(ar[j][f.i]+f.x[j]);
 let y=ar.map(read);return y.every(n=>n===243)?243:y.some(n=>n===0)?0:1;}
let teleSingles={total:0,success:0,flag:0,mixed:0},telePairs={total:0,success:0,flag:0,mixed:0};
for(let a of tf)tally(teleSingles,teleAssess([a]));
for(let i=0;i<tf.length;i++)for(let j=i+1;j<tf.length;j++)if(tf[i].i!==tf[j].i||tf[i].l!==tf[j].l)tally(telePairs,teleAssess([tf[i],tf[j]]));
A(teleSingles.flag===0&&telePairs.mixed===0);
let teleportBasis=0;for(let x=0;x<3;x++)for(let y=0;y<3;y++)for(let a=0;a<3;a++){A(M(M(x+y)-y)===x);A(M(a*x-a*M(M(x+y)-y))===0);teleportBasis++;}

// Explicit three-lane record miscorrection: omit one of the four logical-X positions.
let support=L.map((x,i)=>x?i:-1).filter(i=>i>=0),bad=zero();for(let i of support.slice(0,3))bad[i]=L[i];
let malignant=0;for(let {j,x} of words){A(dec.get(x.map((a,i)=>M(a+bad[i])).join(''))===M(j+1));malignant++;}
// Parent receiver erasure rank and environment/Bell record punctured readout.
function rank(rows){let a=rows.map(r=>[...r]),r=0;for(let k=0;k<(a[0]?.length||0);k++){let i=a.findIndex((v,i)=>i>=r&&v[k]);if(i<0)continue;[a[r],a[i]]=[a[i],a[r]];let u=a[r][k];a[r]=a[r].map(x=>M(u*x));for(let j=0;j<a.length;j++)if(j!==r){let q=a[j][k];a[j]=a[j].map((x,k)=>M(x-q*a[r][k]));}r++;}return r;}
let parentMasks=0,parentRecords=0;
for(let mask=0;mask<512;mask++){let E=Array.from({length:9},(_,i)=>i).filter(i=>mask>>i&1),C=Array.from({length:9},(_,i)=>i).filter(i=>!(mask>>i&1));let R=S.map(s=>E.map(i=>s[i]));if(rank(R)!==rank([...R,E.map(i=>L[i])]))continue;
 parentMasks++;let D=new Map();for(let {j,x} of words){let k=C.map(i=>x[i]).join('');A(!D.has(k)||D.get(k)===j);D.set(k,j);parentRecords++;}
}

// Detection-only record decoder: valid support words only, no radius-one correction.
const exact=new Map(words.map(({j,x})=>[x.join(''),j])), strictCache=new Map();
function strictRead(x){let k=x.join('');if(strictCache.has(k))return strictCache.get(k);let n=0;for(let {j,x:a} of words){let q=exact.get(a.map((v,i)=>M(v+x[i])).join(''));if(q!==undefined){A(q===j);n++;}}strictCache.set(k,n);return n;}
function strictAssess(fs){let ar=[zero(),zero(),zero()];for(let f of fs)for(let j=0;j<3;j++)ar[j][f.i]=M(ar[j][f.i]+f.x[j]);let y=ar.map(strictRead);return y.every(n=>n===243)?243:y.some(n=>n===0)?0:1;}
let strictSingles={total:0,success:0,flag:0,mixed:0},strictPairs={total:0,success:0,flag:0,mixed:0},strictTriples={total:0,success:0,flag:0,mixed:0};
for(let a of tf)tally(strictSingles,strictAssess([a]));
for(let i=0;i<tf.length;i++)for(let j=i+1;j<tf.length;j++)if(tf[i].i!==tf[j].i||tf[i].l!==tf[j].l)tally(strictPairs,strictAssess([tf[i],tf[j]]));
let seed=73019;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed*n/2**32);}
for(let k=0;k<100000;k++){let a=tf[rng(tf.length)],b=tf[rng(tf.length)],c=tf[rng(tf.length)];if(new Set([a,b,c].map(f=>f.i+','+f.l)).size!==3)continue;tally(strictTriples,strictAssess([a,b,c]));}
console.log(JSON.stringify({faultLocations:faults.length,singles,pairs,readPatterns:readCache.size,phaseChecks,corrections,wrong,teleFaultAssignments:tf.length,teleSingles,telePairs,teleportBasis,support,bad,malignant,parentMasks,parentRecords,strictSingles,strictPairs,strictTriples},null,2));
