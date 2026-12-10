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
let endpoints=[],best={cfg:initial,...seedData};
for(let e=0;e<6;e++)for(let P=1;P<16;P++){let cfg=initial.slice();cfg[e]=index(x=>{let y=group[initial[e]][x];return y^(sym(y,P)?P:0)});let r=purityData(cfg);endpoints.push({edge:e,Pauli:P,excess:r.excess,fail:r.fail,worst:r.worst});if(r.excess<best.excess)best={cfg,...r}}
return {baseline:seedData,endpointCount:endpoints.length,best,endpointHistogram:endpoints.reduce((a,r)=>(a[r.excess]=(a[r.excess]||0)+1,a),{}),endpoints,proof:"purity affine in sin^2(2 theta) for single Pauli rotation; positive sum of products of squared Pauli transfer entries for all bonds"};
}
console.log(JSON.stringify(verify(T),null,2));
