"use strict";
const T={"parent_X":[2896,1440,2692,1992,1601,3970],"parent_Z":[89,174,314,543,1067,2070]};
function verify(T){
const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n},sym=(a,b)=>pop(((a&3)&(b>>2))^((b&3)&(a>>2)))%2;
let group=[];for(let a=1;a<16;a++)for(let b=1;b<16;b++)if(!sym(a,b)&&a!==b)for(let c=1;c<16;c++)if(sym(a,c)&&!sym(b,c))for(let d=1;d<16;d++)if(!sym(a,d)&&sym(b,d)&&!sym(c,d)){let M=Array.from({length:16},(_,i)=>(i&1?a:0)^(i&2?b:0)^(i&4?c:0)^(i&8?d:0));group.push(M)}ck(group.length===720,"Sp4");
const edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],ports=[0,0,0,0],ed=edges.map(([a,b],e)=>[a,ports[a]++,b,ports[b]++,e]);
const local=[...T.parent_X.map(x=>[x,0]),...T.parent_Z.map(z=>[0,z])];
const generators=[];for(let v=0;v<4;v++)for(let [x,z] of local){let labels=Array.from({length:6},(_,i)=>((x>>(2*i))&3)|(((z>>(2*i))&3)<<2));let bx=(x>>6)<<(6*v),bz=(z>>6)<<(6*v);generators.push({v,labels,bx,bz})}
let cuts=[];for(let m=1;m<2048;m++){let mask=0;for(let i=0;i<12;i++)if(m>>i&1)mask|=3<<(2*i);let leaf=Array.from({length:4},(_,i)=>pop(m>>(3*i)&7)),cut=12;for(let side=0;side<16;side++){let c=leaf.reduce((s,k,i)=>s+(side>>i&1?3-k:k),0)+edges.filter(([a,b])=>(side>>a^side>>b)&1).length;cut=Math.min(cut,c)}cuts.push({m,mask,cut})}cuts.sort((a,b)=>b.cut-a.cut||a.m-b.m);
function boundary(cfg){let p=Array(24).fill(null),rows=[];for(let {v,labels,bx,bz} of generators){let inner=0;for(let [a,i,b,j,e] of ed){if(v===a)inner^=group[cfg[e]][labels[i]]<<(4*e);if(v===b)inner^=labels[j]<<(4*e)}while(inner){let k=31-Math.clz32(inner);if(!p[k]){p[k]=[inner,bx,bz];break}let [a,b,c]=p[k];inner^=a;bx^=b;bz^=c}if(!inner)rows.push([bx,bz])}ck(rows.length===24,"Bell rank");return rows}
function rank(rows,mask){let px=Array(24).fill(0),pz=Array(24).fill(0),zz=Array(24).fill(0),r=0;for(let [a,b] of rows){let x=a&mask,z=b&mask;while(x){let k=31-Math.clz32(x);if(px[k]){x^=px[k];z^=pz[k]}else{px[k]=x;pz[k]=z;r++;break}}if(!x)while(z){let k=31-Math.clz32(z);if(zz[k])z^=zz[k];else{zz[k]=z;r++;break}}}return r}
let seed=12713;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
function test(cfg,limit){let rows=boundary(cfg);ck(rank(rows,0xffffff)===24,"boundary stabilizer");let fail=0,hist={0:1},first=null;for(let {m,mask,cut} of cuts){let s=rank(rows,mask)-2*pop(m),d=2*cut-s;ck(d>=0,"mincut");hist[d]=(hist[d]||0)+1;if(d){fail++;if(!first)first={m,s,cut};if(fail>=limit)return {fail,complete:false}}}return {fail,complete:true,hist,first}}
const F=x=>((x&3)<<2)|(x>>2),Q=x=>x^((x&1)<<3)^((x&2)<<1);
function index(fn){return group.findIndex(M=>M.every((x,i)=>x===fn(i)))}
const options=[0,1,3,5,7].map(k=>index(x=>k===0?x:(k&4?Q(F(k&2?Q(x):x)):F(k&2?Q(x):x))));
let initial=[5,5,1,0,7,7].map(x=>options[[0,1,3,5,7].indexOf(x)]);
function purityData(cfg){let rows=boundary(cfg),hist={},excess=0,fail=0,worst=0,deficits=[];for(let {m,mask,cut} of cuts){let s=rank(rows,mask)-2*pop(m),d=2*cut-s;ck(d>=0,"bound");hist[d]=(hist[d]||0)+1;excess+=2**d-1;worst=Math.max(worst,d);if(d){fail++;deficits.push(m)}}return {hist,excess,fail,worst,deficits}}
const seedData=purityData(initial);ck(seedData.fail===27&&seedData.excess===405,"seed");

const labels=[5,6,12,14,1,3,9,11,4,10,8,7,2,13,15],E=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)E.push([i,j]);
function coeff(cfg,free){
 let C=Array.from({length:16},()=>Array(16).fill(0));
 for(let {m,mask,cut} of cuts){let piv=new Map(),out=[];
  for(let {v,labels:l,bx,bz} of generators){let inner=0n,bond=0;
   for(let [a,i,b,j,e] of ed){if(e===free){if(v===a)bond^=l[i];if(v===b)bond^=l[j]<<4}else{if(v===a)inner^=BigInt(group[cfg[e]][l[i]])<<BigInt(4*e);if(v===b)inner^=BigInt(l[j])<<BigInt(4*e)}}
   inner|=BigInt(bx&~mask)<<24n;inner|=BigInt(bz&~mask)<<48n;
   while(inner){let p=inner.toString(2).length;if(!piv.has(p)){piv.set(p,[inner,bond]);break}let [a,b]=piv.get(p);inner^=a;bond^=b}if(!inner)out.push(bond);
  }
  let support=new Set([0]);for(let b of out)for(let v of [...support])support.add(v^b);
  let rank=Math.log2(support.size),weight=2**(2*cut-2*pop(m)+out.length-rank);
  for(let v of support)C[v>>4][v&15]+=weight;
 }return C;
}
const identity=()=>Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>+(i===j)));
const rotate=(O,i,j,t)=>{let R=O.map(r=>r.slice()),c=Math.cos(t),s=Math.sin(t);for(let k=0;k<6;k++){R[i][k]=c*O[i][k]+s*O[j][k];R[j][k]=-s*O[i][k]+c*O[j][k]}return R};
function objective(C,O){let x=C[0][0]-cuts.length;for(let i=0;i<15;i++)for(let j=0;j<15;j++){let [a,b]=E[i],[c,d]=E[j],z=O[a][c]*O[b][d]-O[a][d]*O[b][c];x+=C[labels[i]][labels[j]]*z*z}return x}
const witness=[[12,6,6,-6,6,6],[10,-4,-10,-2,2,-10],[6,-6,12,6,-6,-6],[-2,-10,2,4,14,2],[2,10,-2,14,4,-2],[6,-6,-6,6,-6,12]].map(r=>r.map(x=>x/18));
function cliffCost(C,g){return C[0][0]+Array.from({length:15},(_,i)=>C[g[i+1]][i+1]).reduce((s,x)=>s+x,0)-cuts.length}

function coeff2(cfg,free){
 let C=new Float64Array(65536);
 for(let {m,mask,cut} of cuts){let piv=new Map(),out=[];
 for(let {v,labels:l,bx,bz} of generators){let inner=0n,bond=0;
 for(let [a,i,b,j,e] of ed){let f=free.indexOf(e);if(f>=0){if(v===a)bond^=l[i]<<(8*f);if(v===b)bond^=l[j]<<(8*f+4)}else{if(v===a)inner^=BigInt(group[cfg[e]][l[i]])<<BigInt(4*e);if(v===b)inner^=BigInt(l[j])<<BigInt(4*e)}}
 inner|=BigInt(bx&~mask)<<24n;inner|=BigInt(bz&~mask)<<48n;
 while(inner){let p=inner.toString(2).length;if(!piv.has(p)){piv.set(p,[inner,bond]);break}let [a,b]=piv.get(p);inner^=a;bond^=b}if(!inner)out.push(bond);
 }
 let support=new Set([0]);for(let b of out)for(let v of [...support])support.add(v^b);
 let weight=2**(2*cut-2*pop(m)+out.length-Math.log2(support.size));for(let v of support)C[v]+=weight;
 }return Array.from(C,(w,i)=>[i&255,i>>8,w]).filter(x=>x[2]);
}
function transfer(O){let R=new Float64Array(256);R[0]=1;for(let i=0;i<15;i++)for(let j=0;j<15;j++){let [a,b]=E[i],[c,d]=E[j],v=O[a][c]*O[b][d]-O[a][d]*O[b][c];R[labels[i]*16+labels[j]]=v*v}return R}
function cliffR(g){let r=new Float64Array(256);for(let i=0;i<16;i++)r[16*g[i]+i]=1;return r}
function cliffO(g){let o=identity().map(r=>r.map(()=>0));for(let i=0;i<6;i++){let sets=E.map(([a,b],j)=>a===i||b===i?E[labels.indexOf(g[labels[j]])]:null).filter(Boolean);let v=sets[0].find(x=>sets.every(e=>e.includes(x)));ck(v!==undefined,"S6");o[v][i]=1}
 let p=o.map(r=>r.indexOf(1)),inv=0;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)inv+=+(p[i]>p[j]);if(inv%2)o[0]=o[0].map(x=>-x);return o}
function cost(C,R,S){return C.reduce((s,[a,b,w])=>s+w*R[a]*S[b],-cuts.length)}
function contract(C,R,axis){let X=Array.from({length:16},()=>Array(16).fill(0));for(let [a,b,w] of C){let x=axis?b:a,y=axis?a:b;X[x>>4][x&15]+=w*R[y]}return X}
function opt(C,O){let cost=objective(C,O);for(let it=0;it<20;it++){let prior=cost;for(let [i,j] of E){let f0=objective(C,O),f1=objective(C,rotate(O,i,j,Math.PI/4)),f2=objective(C,rotate(O,i,j,Math.PI/2)),b=(f0-f2)/2,c=f1-(f0+f2)/2;if(Math.hypot(b,c)>1e-11)O=rotate(O,i,j,Math.atan2(-c,-b)/2);cost=objective(C,O)}if(prior-cost<1e-8)break}return O}

const cfg=[73,164,160,163,50,50],cutWeight=new Float64Array(256),binom=(n,k)=>k<0||k>n?0:n===3&&(k===1||k===2)?3:n===2&&k===1?2:1;
for(let w=0;w<256;w++){let ws=[w&3,w>>2&3,w>>4&3,w>>6&3];for(let m=1;m<255;m++){let ms=[m&3,m>>2&3,m>>4&3,m>>6&3],count=ms.reduce((s,x,i)=>s*binom(3-ws[i],x-ws[i]),1);if(!count)continue;let cut=12;for(let side=0;side<16;side++){let c=ms.reduce((s,k,i)=>s+(side>>i&1?3-k:k),0)+edges.filter(([a,b])=>(side>>a^side>>b)&1).length;cut=Math.min(cut,c)}cutWeight[w]+=.5*count*4**(cut-ms.reduce((s,x)=>s+x,0))}}
let map=new Int8Array(4096).fill(-1);for(let m=0;m<4096;m++){let x=0,z=0;for(let i=0;i<12;i++)if(m>>i&1){x^=local[i][0];z^=local[i][1]}let l=Array.from({length:6},(_,i)=>((x>>(2*i))&3)|(((z>>(2*i))&3)<<2)),ind=l[0]|l[1]<<4|l[2]<<8;ck(map[ind]===-1,"local Choi bijection");map[ind]=l.slice(3).filter(Boolean).length}
function vertex(R,v){let F=new Float64Array(4096*4);for(let i=0;i<4096;i++)F[map[i]*4096+i]=1;
 for(let [a,ia,b,ib,e] of ed)if(b===v){let G=new Float64Array(F.length),shift=4*ib,mask=15<<shift;for(let w=0;w<4;w++)for(let i=0;i<4096;i++){let x=i>>shift&15,base=i&~mask,z=0;for(let y=0;y<16;y++)z+=F[w*4096+(base|y<<shift)]*R[e][y*16+x];G[w*4096+i]=z}F=G}return F}
function global(R){
 let F=Array.from({length:4},(_,v)=>vertex(R,v)),A=new Float64Array(16),B=new Float64Array(16),ans=0;
 // external crossing labels b,c,d,e, contract a between 0,1 and f between 2,3
 for(let b=0;b<16;b++)for(let c=0;c<16;c++)for(let d=0;d<16;d++)for(let e=0;e<16;e++){
 A.fill(0);B.fill(0);
 for(let a=0;a<16;a++)for(let w=0;w<4;w++){let x=F[0][w*4096+a+16*b+256*c];if(x)for(let t=0;t<4;t++)A[w+4*t]+=x*F[1][t*4096+a+16*d+256*e]}
 for(let f=0;f<16;f++)for(let w=0;w<4;w++){let x=F[2][w*4096+b+16*d+256*f];if(x)for(let t=0;t<4;t++)B[w+4*t]+=x*F[3][t*4096+c+16*e+256*f]}
 for(let i=0;i<16;i++)if(A[i])for(let j=0;j<16;j++)ans+=A[i]*B[j]*cutWeight[i+16*j];
 }return ans-cuts.length;
}
const R=cfg.map(i=>cliffR(group[i])),O=cfg.map(i=>cliffO(group[i]));
const baseline=global(R);ck(baseline===195&&purityData(cfg).excess===baseline,"global baseline");
ck(global(initial.map(i=>cliffR(group[i])))===405,"original");
let R2=R.slice();R2[3]=transfer(witness);let val=global(R2);ck(Math.abs(val-objective(coeff(cfg,3),witness))<1e-6,"single noncliff crosscheck");
let tests=[];for(let angle of [.01,.05,.1,.2,.4]){let min=Infinity,avg=0;for(let j=0;j<3;j++){let V=O.map((o,i)=>{let p=o;for(let k=0;k<3;k++){let [a,b]=E[rand()%15];p=rotate(p,a,b,angle*(rand()%2?1:-1))}return p}),cost=global(V.map(transfer));min=Math.min(min,cost);avg+=cost/3}tests.push({angle,min,avg})}
return {baseline,oneWitness:val,tests,cutWeights:Array.from(cutWeight),localMap:Array.from(map)};
}
console.log(JSON.stringify(verify(T),null,2));
