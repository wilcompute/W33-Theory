// Exact low-weight flagged decoder for [[9,1,4]]_3.
const M=x=>(x%3+3)%3,A=x=>{if(!x)throw Error('assert')};
const v=[1,2,0],S=[v.concat(v,v),...Array.from({length:3},(_,i)=>Array.from({length:9},(_,j)=>+(Math.floor(j/3)===i)))],L=v.flatMap(a=>v.map(b=>M(a*b)));
const powers=Array.from({length:10},(_,i)=>3**i),SZ=3**8;
const sig=(i,x,z)=>[...S.map(s=>M(s[i]*x)),...S.map(s=>M(s[i]*z)),M(L[i]*x),M(L[i]*z)].reduce((a,b,k)=>a+b*powers[k],0);
const add=(a,b)=>{let c=0;for(let k=0;k<10;k++){c+=((a%3+b%3)%3)*powers[k];a=Math.floor(a/3);b=Math.floor(b/3);}return c;};
const p=Array.from({length:9},(_,i)=>Array.from({length:9},(_,e)=>sig(i,e%3,Math.floor(e/3))));
const pop=x=>x.toString(2).replace(/0/g,'').length;
let counts=Array.from({length:5},()=>Array.from({length:5},()=>[0,0,0])); // correct, flag, logical error
let decChecks=0,maskCount=0;
for(let mask=0;mask<512;mask++){
 const s=pop(mask);if(s>4)continue;maskCount++;
 let decoder=new Map();
 const erased=[],remain=[];for(let i=0;i<9;i++)(mask>>i&1?erased:remain).push(i);
 function erasure(k,a,fn){if(k===erased.length){fn(a);return;}for(let e=0;e<9;e++)erasure(k+1,add(a,p[erased[k]][e]),fn);}
 function unknown(k,t,a,fn){if(t===0){fn(a);return;}for(let i=k;i<=remain.length-t;i++)for(let e=1;e<9;e++)unknown(i+1,t-1,add(a,p[remain[i]][e]),fn);}
 if(s<=3){
  for(let t=0;2*t+s<=3;t++)erasure(0,0,a=>unknown(0,t,a,b=>{let syn=b%SZ,logical=Math.floor(b/SZ);A(!decoder.has(syn)||decoder.get(syn)===logical);decoder.set(syn,logical);decChecks++;}));
 }
 for(let t=0;s+t<=4;t++){
  if(s===4){counts[s][t][1]+=9**4;continue;}
  erasure(0,0,a=>unknown(0,t,a,b=>{let syn=b%SZ,logical=Math.floor(b/SZ),c=decoder.get(syn);counts[s][t][c===undefined?1:c===logical?0:2]++;}));
 }
}
function choose(n,k){let a=1;for(let i=1;i<=k;i++)a=a*(n-i+1)/i;return a;}
let rows=[];
for(let s=0;s<=4;s++)for(let t=0;s+t<=4;t++){let total=choose(9,s)*choose(9-s,t)*9**s*8**t;A(counts[s][t].reduce((a,b)=>a+b,0)===total);rows.push({s,t,correct:counts[s][t][0]/total,flag:counts[s][t][1]/total,logical:counts[s][t][2]/total,total});}
function step(e,u){
 let C=0,F=0,U=0,known=0,FB=0,UB=0;
 for(let r of rows){let q=choose(9,r.s)*choose(9-r.s,r.t)*e**r.s*u**r.t*(1-e-u)**(9-r.s-r.t);known+=q;C+=q*r.correct;F+=q*r.flag;U+=q*r.logical;let upper=choose(9,r.s)*choose(9-r.s,r.t)*e**r.s*u**r.t;FB+=upper*r.flag;UB+=upper*r.logical;}
 // high event count bound by direct positive binomial sum
 let tail=0;for(let k=5;k<=9;k++)tail+=choose(9,k)*(e+u)**k*(1-e-u)**(9-k);
 let tailBound=choose(9,5)*(e+u)**5;return {C,F,U,tail,FB:FB+tailBound,UB:UB+tailBound};
}
const scenarios=[];
for(let p0 of [.001,.003,.01,.03]){
 let e=0,u=p0,levels=[];
 for(let ell=1;ell<=4;ell++){
  let r=step(e,u);
  // Conservative recursion: unknown omitted paths may be either flag/error.
  // Use joint error upper bounds separately; both maxima may be simultaneous overestimate.
  let eNext=r.FB,uNext=r.UB;
  levels.push({ell,e,u,...r,eNext,uNext,gate133UnionBound:Math.min(1,133*(eNext+uNext))});e=eNext;u=uNext;
 }
 scenarios.push({p0,levels});
}

// Exact logical readout with mixed located erasures and one unknown shift.
const w=(a,j)=>[M(a+j),M(a-j),a];
let words=Array.from({length:3},(_,j)=>{let o=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){let J=w(a,j);o.push([...w(b,J[0]),...w(c,J[1]),...w(d,J[2])]);}return o;});
let readoutCases=0,readoutMasks=0;
for(let mask=0;mask<512;mask++){
 let s=pop(mask);if(s>3)continue;readoutMasks++;
 const kept=Array.from({length:9},(_,i)=>i).filter(i=>!(mask>>i&1)),D=new Map();
 for(let j=0;j<3;j++)for(let a of words[j]){
  let q=kept.map(i=>a[i]);let ins=(z)=>{let k=z.join('');A(!D.has(k)||D.get(k)===j);D.set(k,j);readoutCases++;};
  ins(q);
  if(s<=1)for(let i=0;i<q.length;i++)for(let e=1;e<3;e++){let b=[...q];b[i]=M(b[i]+e);ins(b);}
 }
}
// Ideal phase-only RM8 distillation recurrence and expected raw count.
const en=[[1,0,0],[0,0,0],[0,4,4],[16,24,24],[60,30,30],[48,64,64],[64,84,84],[48,24,24],[6,13,13]];
function magic(p){let a=0,b=0;for(let w=0;w<=8;w++){let z=(p/2)**w*(1-p)**(8-w);a+=en[w][0]*z;b+=(en[w][1]+en[w][2])*z;}return {accept:a+b,p:b/(a+b)};}
let magicTrade=[];
for(let p0 of [.001,.01,.03]){let p=p0,cost=1,levels=[];for(let ell=1;ell<=3;ell++){let r=magic(p);cost*=8/r.accept;p=r.p;levels.push({ell,p,accept:r.accept,rawPerMagic:cost,rawFor133:133*cost,magic133Union:Math.min(1,133*p)});}magicTrade.push({p0,levels});}
// Worst common control: a fixed four-site logical X support has zero syndrome.
let lx=L.map((a,i)=>sig(i,a,0)).reduce(add,0);A(lx%SZ===0&&Math.floor(lx/SZ)!==0);
// Correlated erasure lane propagation across aligned gates: union and then
// any <=3 located lanes per block are correctable; no assumption of independence.
let laneChecks=0,failWitness=null;
for(let a=0;a<512;a++)for(let b=0;b<512;b++)if(pop(a)<=3&&pop(b)<=3){
 let joined=a|b;laneChecks++;if([0,1,2].filter(i=>pop((joined>>(3*i))&7)<=1).length<2&&!failWitness)failWitness={a,b,joined};
}

// Complete split compilation resource envelope (not circuit-level threshold).
// 133 T, at most 6 linear-form SUMs per T, 128 other Clifford slots,
// up to 5 online injection Clifford/readout slots per T, total <2048.
const onlineSlots=2048,blockOpportunities=2*onlineSlots,liveBlocks=11;
A(133*6+128+133*5<=onlineSlots);
let complete=[];
for(let scenario of scenarios){let magic=magicTrade.find(x=>x.p0===scenario.p0);
 if(!magic)continue;
 for(let d of scenario.levels.slice(0,3))for(let r of magic.levels){
  complete.push({p0:scenario.p0,dataLevels:d.ell,magicLevels:r.ell,onlineSlots,blockOpportunities,liveBlocks,livePhysical:liveBlocks*9**d.ell,rawMagicExpected:r.rawFor133,
   flaggedOrWrongUnion:Math.min(1,blockOpportunities*(d.eNext+d.uNext)+r.magic133Union)});
 }}

// Shape-aware exact erasure recovery via restricted CSS rank on every mask.
function rank(A0){let a=A0.map(x=>[...x]),r=0;for(let k=0;k<(a[0]?.length||0);k++){let i=a.findIndex((v,i)=>i>=r&&v[k]);if(i<0)continue;[a[r],a[i]]=[a[i],a[r]];let u=a[r][k];a[r]=a[r].map(x=>M(u*x));for(let j=0;j<a.length;j++)if(j!==r){let q=a[j][k];a[j]=a[j].map((x,k)=>M(x-q*a[r][k]));}r++;}return r;}
let erasureShape=Array.from({length:10},()=>({yes:0,no:0}));
for(let mask=0;mask<512;mask++){let ids=Array.from({length:9},(_,i)=>i).filter(i=>mask>>i&1),a=S.map(v=>ids.map(i=>v[i])),b=[...a,ids.map(i=>L[i])];let good=rank(a)===rank(b);let rec=[0,1,2].filter(i=>ids.filter(j=>Math.floor(j/3)===i).length<=1).length>=2;A(good===rec);erasureShape[ids.length][good?'yes':'no']++;}
let shapeOnly=[];
for(let e of [.01,.03,.1]){let fail=0,hard=0;for(let s=0;s<=9;s++){fail+=erasureShape[s].no*e**s*(1-e)**(9-s);if(s>=4)hard+=choose(9,s)*e**s*(1-e)**(9-s);}shapeOnly.push({e,fail,hard,improvement:hard/fail});}
console.log(JSON.stringify({maskCount,decChecks,rows,scenarios,readoutCases,readoutMasks,magicTrade,lx,laneChecks,failWitness,complete,erasureShape,shapeOnly},null,2));
