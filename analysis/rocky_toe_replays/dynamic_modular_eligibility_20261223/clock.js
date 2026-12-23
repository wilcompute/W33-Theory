
"use strict";
const assert=require("node:assert/strict");
const n=7,edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);const E=edges.length,FULL=(1<<E)-1;
const idx=(i,j)=>edges.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j));
const native=Array.from({length:7},(_,i)=>[1,3,2,6,4,5].map(a=>(i+a)%7));
const orders=mask=>native.map((row,i)=>(mask>>i)&1?[row[0],...row.slice(1).reverse()]:row);
function allowedSubsets(mask){
 let O=orders(mask).map((r,i)=>r.map(j=>idx(i,j))),inc=O.map(row=>row.reduce((m,e)=>m|(1<<e),0));
 // Precompute successor gate given incident local subset, non-wrapping
 let maps=O.map((row)=>{let a=new Map([[0,row.reduce((m,e)=>m|(1<<e),0)]]);for(let f=0;f<6;f++){let S=0;for(let l=1;l<6;l++){S|=1<<row[(f+l-1)%6];a.set(S,1<<row[(f+l)%6]);}}a.set(row.reduce((m,e)=>m|(1<<e),0),0);return a});
 let visited=new Map(),maxArity=0,transitions=0;
 function rec(S){
  if(S===FULL)return 1n;
  if(visited.has(S))return visited.get(S);
  // both endpoints agree candidate next edge. If bad subset, no successors.
  let cand=maps.map((a,i)=>a.get(S&inc[i]));assert(cand.every(x=>x!==undefined));let cnt=0n,arity=0;
  for(let e=0;e<E;e++){let bit=1<<e;if(S&bit)continue;let [i,j]=edges[e];if((cand[i]&bit)&&(cand[j]&bit)){cnt+=rec(S|bit);arity++;transitions++;}}
  maxArity=Math.max(maxArity,arity);visited.set(S,cnt);return cnt;
 }
 
 let count=rec(0),ptr=Array(7).fill(-1),histo=new Map(),chambers=new Map();
 const enc=p=>p.reduce((a,x,i)=>a+x*6**i,0);
 const dec=q=>Array.from({length:7},(_,i)=>Math.floor(q/6**i)%6);
 let enumLeaves=0;
 function enumerate(S){
  if(S===FULL){let c=enc(ptr);chambers.set(c,(chambers.get(c)||0)+1);enumLeaves++;return;}
  let cand=maps.map((a,i)=>a.get(S&inc[i]));
  for(let e=0;e<E;e++){let bit=1<<e;if(S&bit)continue;let [i,j]=edges[e];if(!(cand[i]&bit)||!(cand[j]&bit))continue;
   let Z=S|bit;if(Z!==FULL&&(visited.get(Z)||0n)===0n)continue;
   let p=ptr[i],q=ptr[j];if(p===-1)ptr[i]=O[i].indexOf(e);if(q===-1)ptr[j]=O[j].indexOf(e);enumerate(Z);ptr[i]=p;ptr[j]=q;
  }
 }
 if(count>0n)enumerate(0);
 assert(BigInt(enumLeaves)===count);
 const histoHol={},histCount={},histHeight={},heightHol={},flow=new Map(),inFlow=new Map(),qs=[15,16,17,18,19,20,21,24,30,48,100],finiteCounts=Object.fromEntries(qs.map(q=>[q,0n]));function chooseB(n,k){if(n<k)return 0n;let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z;}
 // Count linear extensions chamber by chamber, and identify first-edge counts via recursion.
 let sumCh=0;
 for(let [code,total] of chambers){
  let p=dec(code),prec=Array(E).fill(0),per=Array.from({length:7},(_,i)=>i);
  for(let i=0;i<7;i++){let w=Array.from({length:6},(_,k)=>O[i][(p[i]+k)%6]);for(let j=1;j<6;j++)prec[w[j]]|=1<<w[j-1];}
  let cache=new Map();function f(S){if(S===FULL)return 1;if(cache.has(S))return cache.get(S);let r=0;for(let e=0;e<E;e++)if(!(S&(1<<e))&&(prec[e]&S)===prec[e])r+=f(S|(1<<e));cache.set(S,r);return r;}
  assert(f(0)===total);sumCh+=total;histCount[total]=(histCount[total]||0)+1;
  // Greedy 21-exchange SWAP holonomy.
  let S=0,heights=Array(E).fill(0),natural=Array(E).fill(0),cursor=0;while(S!==FULL){let e=edges.findIndex((_,e)=>!(S&(1<<e))&&(prec[e]&S)===prec[e]);assert(e>=0);let [i,j]=edges[e];[per[i],per[j]]=[per[j],per[i]];natural[e]=cursor++;heights[e]=1+Math.max(0,...heights.filter((_,j)=>prec[e]&(1<<j)));S|=1<<e;}let height=Math.max(...heights);const asc=Array(E).fill(0);function descRec(T,prev,a){if(T===FULL){asc[a]++;return;}for(let e=0;e<E;e++)if(!(T&(1<<e))&&(prec[e]&T)===prec[e])descRec(T|(1<<e),natural[e],a+(prev>=0&&natural[e]>prev?1:0));}descRec(0,-1,0);assert(asc.reduce((a,b)=>a+b,0)===total);function rankCount(q){return asc.reduce((z,c,a)=>z+BigInt(c)*chooseB(q-a+E-1,E),0n);}assert(rankCount(height)>0n&&rankCount(height-1)===0n);for(let q of qs)finiteCounts[q]+=rankCount(q);if(!histHeight[height])histHeight[height]=[0,0];histHeight[height][0]++;histHeight[height][1]+=total;
  let lengths=[],seen=new Set();for(let i=0;i<7;i++)if(!seen.has(i)){let j=i,l=0;while(!seen.has(j)){seen.add(j);j=per[j];l++;}lengths.push(l);}let key=lengths.sort((a,b)=>a-b).join(",");
  if(!histoHol[key])histoHol[key]=[0,0];histoHol[key][0]++;histoHol[key][1]+=total;if(!heightHol[key])heightHol[key]={};heightHol[key][height]=(heightHol[key][height]||0)+1;
  let outgoing=0;for(let e=0;e<E;e++)if(prec[e]===0){let [i,j]=edges[e],v=p.slice();v[i]=(v[i]+1)%6;v[j]=(v[j]+1)%6;let target=enc(v),r=f(1<<e);assert(chambers.has(target));inFlow.set(target,(inFlow.get(target)||0)+r);outgoing+=r;}
  assert(outgoing===total);
 }
 assert(sumCh===enumLeaves);for(let [code,v] of chambers)assert(inFlow.get(code)===v);
 return {mask,count:count.toString(),subsets:visited.size,maxArity,transitions,livePointers:chambers.size,histCount,histoHol,histHeight,heightHol,finiteCounts:Object.fromEntries(qs.map(q=>[q,String(finiteCounts[q])])),flowCheck:chambers.size};

}
const results=[0,1,3,11,7].map(allowedSubsets);
assert(results.map(x=>x.count).join(",")==="0,0,0,218484,339360");
const A=28n*BigInt(results[3].count),B=42n*BigInt(results[4].count),D=Array.from({length:21},(_,i)=>BigInt(i+1)).reduce((a,b)=>a*b,1n)*12n**7n,p0=Number(A+B)/Number(D);
let finite=Object.keys(results[3].finiteCounts).map(q=>{let F=28n*BigInt(results[3].finiteCounts[q]),M=42n*BigInt(results[4].finiteCounts[q]);return {q,faceGround:String(F),missingGround:String(M),missingProbability:Number(M)/Number(F+M)};});
console.log(JSON.stringify({results,continuous:{faceCount:String(A),missingCount:String(B),missingProbability:Number(B)/Number(A+B),groundFraction:p0,beta99:Math.log(99*(1-p0)/p0)},finite},null,2));
