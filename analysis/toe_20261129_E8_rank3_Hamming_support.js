"use strict";
function run(){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),sum=x=>x.reduce((s,v)=>s+v,0),dot=(x,y)=>sum(x.map((v,i)=>v*y[i])),m=(x,p=2)=>(x%p+p)%p,key=x=>x.join(","),A=(x,s)=>{if(!x)throw Error(s)};
let roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let s of [-2,2])for(let t of [-2,2])roots.push(a(8,k=>k===i?s:k===j?t:0));for(let i=0;i<256;i++){let v=a(8,j=>i>>j&1?-1:1);if(v.filter(x=>x<0).length%2===0)roots.push(v)}
const basis=[[1,-1,-1,-1,-1,-1,-1,1],[2,2,0,0,0,0,0,0],[-2,2,0,0,0,0,0,0],[0,-2,2,0,0,0,0,0],[0,0,-2,2,0,0,0,0],[0,0,0,-2,2,0,0,0],[0,0,0,0,-2,2,0,0],[0,0,0,0,0,-2,2,0]],V=a(256,i=>a(8,j=>sum(basis.map((v,k)=>(i>>k&1)*v[j])))),q=V.map(v=>m(dot(v,v)/8)),phase=roots.map(r=>V.map(v=>m(dot(r,v)/4))),pop=x=>{let k=0;for(;x;x&=x-1)k++;return k};
let spaces=new Map([["0",{U:[0],gen:[]}]]);for(let d=0;d<3;d++){let nxt=new Map();for(let {U,gen} of spaces.values())for(let x=1;x<256;x++)if(!U.includes(x)&&U.every(u=>q[u^x]===0)){let W=U.concat(U.map(u=>u^x)).sort((a,b)=>a-b);nxt.set(key(W),{U:W,gen:gen.concat(x)})}spaces=nxt}A(spaces.size===2025,"rank3");
let checks=0,example=null;
for(let {gen} of spaces.values()){let sectors=a(8,()=>[]);roots.forEach((r,j)=>sectors[sum(gen.map((v,i)=>phase[j][v]*2**i))].push(r));A(sectors[0].length===16&&sectors.slice(1).every(r=>r.length===32),"sectors");let b=[];for(let r of sectors[0])if(!b.some(v=>Math.abs(dot(v,r))===8))b.push(r);A(b.length===8&&b.every((r,i)=>b.every((v,j)=>dot(r,v)===8*(i===j))),"A1");let words=[0,255],pairs=[];for(let r of sectors.slice(1)){let counts=new Map(),signs=new Map();for(let v of r){let d=b.map(x=>dot(x,v)/4);A(d.every(x=>[-1,0,1].includes(x)),"pairing");let w=sum(d.map((x,i)=>x?2**i:0)),s=sum(d.map((x,i)=>x<0?2**i:0));A(pop(w)===4,"weight4");counts.set(w,(counts.get(w)||0)+1);if(!signs.has(w))signs.set(w,new Set());signs.get(w).add(s)}
let ws=[...counts.keys()];A(ws.length===2&&(ws[0]^ws[1])===255&&ws.every(w=>counts.get(w)===16&&signs.get(w).size===16),"complements");words.push(...ws);pairs.push(ws);checks++}
let set=new Set(words);A(set.size===16&&words.every(x=>words.every(y=>set.has(x^y))),"binary code");A(words.every(x=>words.every(y=>pop(x&y)%2===0)),"self dual");if(!example)example={gen,words:words.sort((x,y)=>x-y),character_support_pairs:pairs};
}
return {status:"PASS",rank3_spaces:spaces.size,character_sector_checks:checks,code:{length:8,dimension:4,distance:4,weight_enumerator:{0:1,4:14,8:1},self_dual:true},example}
}
console.log(JSON.stringify(run(),null,2));
