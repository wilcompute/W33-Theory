const M=x=>(x%3+3)%3,A=x=>{if(!x)throw Error('assert')};
function catalog(n,rounds){
 let N=n+rounds*(n-1),g=[];
 for(let i=0;i<n;i++)g.push(['I',i]);g.push(['F',0]);
 for(let i=1;i<n;i++)g.push(['S',0,i,1]);
 for(let r=0;r<rounds;r++)for(let i=0;i<n-1;i++){let t=n+r*(n-1)+i;g.push(['I',t],['S',i,t,1],['S',i+1,t,-1],['R',t]);}
 let out=[];
 for(let loc=0;loc<g.length;loc++)for(let f=1;f<(g[loc][0]==='S'?81:9);f++){
  let x=Array(N).fill(0),z=Array(N).fill(0),r=[];
  for(let j=0;j<g.length;j++){
   let [op,a,b,s]=g[j];if(op==='F')[x[a],z[a]]=[M(-z[a]),x[a]];
   if(op==='S'){x[b]=M(x[b]+s*x[a]);z[a]=M(z[a]-s*z[b]);}
   if(j===loc){let h=f;for(let i of op==='S'?[a,b]:[a]){x[i]=M(x[i]+h%3);h=Math.floor(h/3);z[i]=M(z[i]+h%3);h=Math.floor(h/3);}}
   if(op==='R')r.push(x[a]);
  }
  out.push({loc,f,x:x.slice(0,n),z:M(z.slice(0,n).reduce((a,b)=>a+b,0)),r});
 }
 return out;
}
const spread=x=>Math.min(...[0,1,2].map(r=>x.filter(t=>t!==r).length));
let cat=[];
for(let rounds of [1,2])for(let n of [3,6]){
 let C=catalog(n,rounds),count=0,accept=0,hist=Array(n+1).fill(0),witness=null;
 for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++)if(C[i].loc!==C[j].loc){
  count++;let a=C[i],b=C[j];if(!a.r.every((x,k)=>M(x+b.r[k])===0))continue;
  accept++;let x=a.x.map((v,k)=>M(v+b.x[k])),s=spread(x);hist[s]++;
  if(s>2&&!witness)witness={a,b,x,s};
 }
 if(rounds===2)A(!witness);
 cat.push({n,rounds,locations:C.at(-1).loc+1,faults:C.length,count,accept,hist,witness});
}
// full outer syndrome: stabilizer rows.
let v=[1,2,0],S=[v.concat(v,v),...Array.from({length:3},(_,i)=>Array.from({length:9},(_,j)=>+(Math.floor(j/3)===i)))];
let L=v.flatMap(a=>v.map(b=>M(a*b))),dot=(a,b)=>M(a.reduce((s,x,i)=>s+x*b[i],0));
let syn=(x,z)=>S.map(s=>dot(s,x)).concat(S.map(s=>dot(s,z))).join('');
const zero=()=>Array(9).fill(0),weight=(x,z)=>x.filter((a,i)=>a||z[i]).length;
let E=[{x:zero(),z:zero()}];
for(let i=0;i<9;i++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a||b){let x=zero(),z=zero();x[i]=a;z[i]=b;E.push({x,z});}
let decoder=new Map(E.map(e=>[syn(e.x,e.z),e]));A(decoder.size===73);
const plus=(a,b)=>({x:a.x.map((v,i)=>M(v+b.x[i])),z:a.z.map((v,i)=>M(v+b.z[i]))});
let weight2=0,flag=0,amb=0,witness=null,seen=new Map();
for(let i=1;i<E.length;i++)for(let j=i+1;j<E.length;j++){
 let a=plus(E[i],E[j]);if(weight(a.x,a.z)!==2)continue;weight2++;let s=syn(a.x,a.z);
 if(!decoder.has(s))flag++;
 if(seen.has(s)){let b=seen.get(s),diff={x:a.x.map((v,i)=>M(v-b.x[i])),z:a.z.map((v,i)=>M(v-b.z[i]))};
  if(dot(diff.x,L)||dot(diff.z,L)){amb++;if(!witness)witness={a,b,s,logical:[dot(diff.x,L),dot(diff.z,L)]};}
 }else seen.set(s,a);
}
// Round protocol for input clean and one fault in each stabilizer position.
// Faulty check receives arbitrary syndrome offset plus one data-site Pauli.
let roundChecks=0,maxRounds=0,naiveWitness=null;
for(let rbad=0;rbad<4;rbad++)for(let kbad=0;kbad<8;kbad++)for(let e of E)for(let off of [0,1,2]){
 let data=E[0],last=null,run=0,records=[];
 for(let r=0;r<5;r++){
  let s='';for(let k=0;k<8;k++){let a=+syn(data.x,data.z)[k];if(r===rbad&&k===kbad){a=M(a+off);data=plus(data,e);}s+=a;}
  records.push(s);run=s===last?run+1:1;last=s;
  if(run===2){let c=decoder.get(s);A(c);let residual={x:data.x.map((a,i)=>M(a-c.x[i])),z:data.z.map((a,i)=>M(a-c.z[i]))};A(weight(residual.x,residual.z)<=1);maxRounds=Math.max(maxRounds,r+1);break;}
 }
 roundChecks++;
}

// Two-fault adaptive full-syndrome protocol (three consecutive equal rounds).
// Conservative reduced fault model: arbitrary one-site Pauli + measurement
// trit offset at any affected check; combined same-check errors allowed.
let two={cases:0,flag:0,pass:0,maxRounds:0,maxResidual:0};
function runTwo(events){
 let data=E[0],last=null,run=0;
 for(let r=0;r<9;r++){
  let s='';for(let k=0;k<8;k++){let a=+syn(data.x,data.z)[k];
   for(let ev of events)if(ev.r===r&&ev.k===k){a=M(a+ev.off);data=plus(data,ev.e);}
   s+=a;
  }
  run=s===last?run+1:1;last=s;
  if(run===3){
   two.cases++;two.maxRounds=Math.max(two.maxRounds,r+1);
   let c=decoder.get(s);if(!c){two.flag++;return;}
   two.pass++;
   let res={x:data.x.map((a,i)=>M(a-c.x[i])),z:data.z.map((a,i)=>M(a-c.z[i]))};
   // Reduce modulo stabilizers; exact enumerate degeneracy if weight>2.
   let min=weight(res.x,res.z);
   if(min>2){for(let a=0;a<81;a++)for(let b=0;b<81;b++){
    let x=[...res.x],z=[...res.z],u=a,v=b;
    for(let q=0;q<4;q++){x=x.map((t,i)=>M(t+(u%3)*S[q][i]));z=z.map((t,i)=>M(t+(v%3)*S[q][i]));u=Math.floor(u/3);v=Math.floor(v/3);}
    min=Math.min(min,weight(x,z));if(min<=2)break;
   }}
   A(min<=2);two.maxResidual=Math.max(two.maxResidual,min);return;
  }
 }
 throw Error('did not stop');
}
// Exhaust all pairs of nontrivial disjoint-site data Paulis inserted in
// same check at first round; then random separated events and offsets.
for(let k=0;k<8;k++)for(let i=1;i<E.length;i++)for(let j=i+1;j<E.length;j++)if(weight(plus(E[i],E[j]).x,plus(E[i],E[j]).z)===2)
 runTwo([{r:0,k,e:E[i],off:0},{r:0,k,e:E[j],off:0}]);
let seed=7919;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n);}
for(let z=0;z<20000;z++)runTwo(Array.from({length:2},()=>({r:rng(8),k:rng(8),e:E[rng(E.length)],off:rng(3)})));
console.log(JSON.stringify({cat,weight2,flag,amb,witness,roundChecks,maxRounds,two},null,2));
