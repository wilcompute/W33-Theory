"use strict";
const T=[[0,0,0,0,0,0],[0,0,1,1,3,2],[0,0,2,2,1,1],[0,0,3,3,2,3],[0,1,0,2,2,2],[0,1,1,3,1,0],[0,1,2,0,3,3],[0,1,3,1,0,1],[0,2,0,3,3,1],[0,2,1,2,0,3],[0,2,2,1,2,0],[0,2,3,0,1,2],[0,3,0,1,1,3],[0,3,1,0,2,1],[0,3,2,3,0,2],[0,3,3,2,3,0],[1,0,0,1,2,1],[1,0,1,0,1,3],[1,0,2,3,3,0],[1,0,3,2,0,2],[1,1,0,3,0,3],[1,1,1,2,3,1],[1,1,2,1,1,2],[1,1,3,0,2,0],[1,2,0,2,1,0],[1,2,1,3,2,2],[1,2,2,0,0,1],[1,2,3,1,3,3],[1,3,0,0,3,2],[1,3,1,1,0,0],[1,3,2,2,2,3],[1,3,3,3,1,1],[2,0,0,2,3,3],[2,0,1,3,0,1],[2,0,2,0,2,2],[2,0,3,1,1,0],[2,1,0,0,1,1],[2,1,1,1,2,3],[2,1,2,2,0,0],[2,1,3,3,3,2],[2,2,0,1,0,2],[2,2,1,0,3,0],[2,2,2,3,1,3],[2,2,3,2,2,1],[2,3,0,3,2,0],[2,3,1,2,1,2],[2,3,2,1,3,1],[2,3,3,0,0,3],[3,0,0,3,1,2],[3,0,1,2,2,0],[3,0,2,1,0,3],[3,0,3,0,3,1],[3,1,0,1,3,0],[3,1,1,0,0,2],[3,1,2,3,2,1],[3,1,3,2,1,3],[3,2,0,0,2,3],[3,2,1,1,1,1],[3,2,2,2,3,2],[3,2,3,3,0,0],[3,3,0,2,0,1],[3,3,1,3,3,3],[3,3,2,0,1,0],[3,3,3,1,2,2]];
function verify(T){
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 const gen=[1,2,4,8,16,32].map(x=>T.find(r=>r[0]+4*r[1]+16*r[2]===x));
 const graphs=[["doubletriangle",3,[[0,1],[1,2],[2,0],[0,1]]],["squareDiagonal",4,[[0,1],[1,2],[2,3],[3,0],[0,2]]],["K4",4,[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]]];
 function rank(arr){let p=Array(32).fill(0),n=0;for(let x of arr)while(x){let k=31-Math.clz32(x);if(p[k])x^=p[k];else{p[k]=x;n++;break}}return n}
 let out=[],seed=991;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
 for(const [name,n,E] of graphs){
  let ports=Array(n).fill(0),ed=E.map(([u,v],e)=>[u,ports[u]++,v,ports[v]++,e]),bd=ports.map(x=>6-x),N=bd.reduce((a,b)=>a+b,0),offset=bd.map((_,i)=>bd.slice(0,i).reduce((a,b)=>a+b,0)),full=(1<<(2*N))-1;
  let cuts=[];for(let m=1;m<(1<<(N-1));m++){let a=0;for(let i=0;i<N;i++)if(m>>i&1)a|=3<<(2*i);let leaf=bd.map((x,i)=>pop((m>>offset[i])&((1<<x)-1))),cut=N;for(let side=0;side<1<<n;side++){let c=leaf.reduce((s,l,i)=>s+(side>>i&1?bd[i]-l:l),0)+E.filter(([u,v])=>((side>>u^side>>v)&1)).length;cut=Math.min(cut,c)}cuts.push({m,a,cut})}
  cuts.sort((a,b)=>b.cut-a.cut||a.m-b.m);
  function test(cfg,limit){
   let P=Array(32).fill(null),rows=[];
   for(let v=0;v<n;v++)for(let r of gen){let inner=0,outer=0,bond=0;for(let [a,i,b,j,e] of ed){if(cfg[e]){if(v===a)bond^=r[i]<<(4*e);if(v===b)bond^=r[j]<<(4*e+2)}else {if(v===a)inner^=r[i]<<(2*e);if(v===b)inner^=r[j]<<(2*e)}}
    for(let j=0;j<bd[v];j++)outer|=r[ports[v]+j]<<(2*(offset[v]+j));
    while(inner){let k=31-Math.clz32(inner);if(!P[k]){P[k]=[inner,outer,bond];break}let [a,b,c]=P[k];inner^=a;outer^=b;bond^=c}if(!inner)rows.push([outer,bond])}
   const k=rows.length;if(rank(rows.map(x=>x[0]))!==k)throw Error("injectivity");
   function proj(mask){let P=Array(32).fill(null),ker=[],r=0;for(let [o,b] of rows){let x=o&mask;while(x){let k=31-Math.clz32(x);if(!P[k]){P[k]=[x,b];r++;break}let [y,c]=P[k];x^=y;b^=c}if(!x)ker.push(b)}return {r,ker}}
   function q(b){let z=0;for(let e=0;e<cfg.length;e++)if(cfg[e]){let x=b>>>(4*e)&15,u=x&3,v=x>>2;z^=(pop(u&v)+(cfg[e]&2?(u&1)*(u>>1):0)+(cfg[e]&4?(v&1)*(v>>1):0))%2}return z}
   let fail=0,first=null,hist={};for(let {m,a,cut} of cuts){let A=proj(a),B=proj(full^a),s=A.r+B.r-k+rank(A.ker.map(x=>B.ker.reduce((r,y,j)=>r|((q(x^y)^q(x)^q(y))<<j),0)));if(s>2*cut)throw Error("bound");let d=2*cut-s;hist[d]=(hist[d]||0)+1;if(d){fail++;if(!first)first={m,cut,s};if(fail>=limit)return {fail,first,complete:false}}}
   hist[0]=(hist[0]||0)+1;return {fail,first,complete:true,hist};
  }
  let best={fail:Infinity},tried=0;let configs=new Set();
  const opts=[0,1,3,5,7];for(let i=0;i<200;i++){let cfg=Array.from({length:E.length},()=>opts[rand()%5]);if(i===0)cfg.fill(3);if(i===1)cfg.fill(1);let key=cfg.join(",");if(configs.has(key))continue;configs.add(key);tried++;let r=test(cfg,best.fail);if(r.complete&&r.fail<best.fail){best={...r,cfg};if(!best.fail)break}}
  out.push({name,edges:E,boundary:N,tried,uniqueCuts:cuts.length+1,best:{...best,allCutsFail:2*best.fail}});
 }
 return out;
}
console.log(JSON.stringify(verify(T),null,2));
