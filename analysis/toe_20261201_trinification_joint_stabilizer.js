const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((v,i)=>v*b[i])),key=x=>x.join(","),sub=(a,b)=>a.map((v,i)=>v-b[i]),add=(a,b)=>a.map((v,i)=>v+b[i]),ok=(x,m)=>{if(!x)throw Error(m)};
const W=C.weights,R=new Map;for(let a of W)for(let b of W){let r=sub(a,b);if(dot(r,r)===8)R.set(key(r),r)}let roots=[...R.values()];ok(roots.length===72,"E6 roots");let ix=new Set(W.map(key)),A=[];
for(let k=0;k<3;k++){let pool=roots.filter(r=>A.every(a=>a.every(s=>dot(r,s)===0))),pair=null;for(let a of pool){let b=pool.find(b=>dot(a,b)===-4);if(b){pair=[a,b];break}}ok(pair,"A2 pair");A.push(pair)}
let labels=W.map(w=>A.map(a=>a.map(r=>dot(w,r)/4))),blocks={};for(let i=0;i<W.length;i++){let k=labels[i].map(a=>a.every(x=>x===0)?0:1).join("");(blocks[k]??=[]).push(i)}ok(Object.values(blocks).length===3&&Object.values(blocks).every(a=>a.length===9),"trinification");
let T={};for(let {t,sign} of C.triples){let k=t.map(i=>Object.keys(blocks).find(k=>blocks[k].includes(i))).sort().join("|");T[k]=(T[k]||0)+1}
let factorCharges=A.map((a,j)=>{let q=W.map(w=>dot(w,a[0].map((v,i)=>2*v+a[1][i]))/4);return {trace:sum(q),cubic:sum(q.map(x=>x**3)),quadratic:sum(q.map(x=>x*x)),distribution:Object.fromEntries([...new Set(q)].sort((a,b)=>a-b).map(x=>[x,q.filter(y=>y===x).length]))}});ok(factorCharges.every(q=>q.trace===0&&q.cubic===0),"anomaly");
const Y=[2,2,2,-3,-3,0,0,0],sm=roots.filter(r=>r.slice(5).every(x=>x===0)&&dot(r,Y)===0&&sum(r.slice(0,5))===0),singlets=I(27).filter(i=>dot(W[i],Y)===0&&sm.every(r=>dot(W[i],r)===0));ok(sm.length===8&&singlets.length===2,"SM");
let rankCart=vs=>{let a=vs.map(v=>[...v.slice(0,5),sum(v.slice(5))]),n=0;for(let j=0;j<6;j++){let p=a.findIndex((r,i)=>i>=n&&Math.abs(r[j])>1e-9);if(p<0)continue;[a[n],a[p]]=[a[p],a[n]];let d=a[n][j];a[n]=a[n].map(x=>x/d);for(let i=n+1;i<a.length;i++){let d=a[i][j];a[i]=a[i].map((v,k)=>v-d*a[n][k])}n++}return n};
function stabilizer(ids,adj){let r=roots.filter(r=>(!adj||dot(r,Y)===0)&&ids.every(i=>!ix.has(key(add(W[i],r)))&&!ix.has(key(sub(W[i],r)))));let cartan=6-rankCart(ids.map(i=>W[i]));return {ids,adjoint_Y:adj,root_count:r.length,cartan,dimension:r.length+cartan,roots:r}}
let st=[stabilizer([singlets[0]],false),stabilizer(singlets,false),stabilizer([singlets[0]],true),stabilizer(singlets,true)];ok(st[3].dimension===12&&st[3].roots.every(r=>sm.some(s=>key(r)===key(s))),"exact SM");
return {trinification:{simple_roots:A,blocks,labels,cubic_supports:T,cartan_anomaly:factorCharges},SM:{hypercharge_direction:Y,singlets:singlets.map(i=>({i,weight:W[i]})),stabilizers:st}}}
console.log(JSON.stringify(run(C),null,2));
