// node dec24_k12_hodge_fingerprint_replay.mjs [local-facet-list.txt]
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
const url='https://www3.math.tu-berlin.de/IfM/Nachrufe/Frank_Lutz/stellar/manifolds_lex/manifolds_lex_d2_n12_o1_g6.txt';
const src=process.argv[2] ? await readFile(process.argv[2],'utf8') : await (async()=>{const r=await fetch(url);assert(r.ok);return r.text();})();
const data=[...src.matchAll(/#(\d+)=\s*(\[\[.*?\]\])/gs)].map(m=>[+m[1],JSON.parse(m[2])]);
assert.equal(data.length,59);
function dual(f) {
  const edges=new Map();
  f.forEach((t,i)=>{for(let k=0;k<3;k++){
    const a=t[(k+1)%3],b=t[(k+2)%3],key=[Math.min(a,b),Math.max(a,b)].join(',');
    if(!edges.has(key)) edges.set(key,[]);
    edges.get(key).push([i,a<b?1:-1]);
  }});
  assert.equal(f.length,44); assert.equal(edges.size,66);
  assert.equal(new Set(f.map(t=>t.join(','))).size,44);
  const G=f.map(()=>[]);
  for(const edge of edges.values()){
    assert.equal(edge.length,2);
    const [[a,s],[b,t]]=edge; G[a].push([b,-s*t]); G[b].push([a,-s*t]);
  }
  const signs=[1],q=[0];
  for(const a of q) for(const [b,d] of G[a]){
    if(!signs[b]){signs[b]=signs[a]*d;q.push(b);}
    assert.equal(signs[b],signs[a]*d);
  }
  assert.equal(q.length,44);
  assert(G.every(x=>x.length===3 && new Set(x.map(y=>y[0])).size===3));
  for(let v=1;v<=12;v++){
    const link=Array.from({length:13},()=>[]);
    for(const t of f.filter(t=>t.includes(v))){const [a,b]=t.filter(a=>a!==v);link[a].push(b);link[b].push(a);}
    const q=[v===1?2:1],seen=new Set(q);
    for(const a of q)for(const b of link[a])if(!seen.has(b)){seen.add(b);q.push(b);}
    assert.equal(q.length,11);assert(q.every(a=>link[a].length===2));
  }
  return G.map(x=>x.map(y=>y[0]));
}
function traces(G){
  let M=G.map((_,i)=>G.map((_,j)=>BigInt(i===j)));const t=[];
  for(let k=1;k<=G.length;k++){
    M=M.map(row=>G.map(([a,b,c])=>row[a]+row[b]+row[c]));
    t.push(M.reduce((v,r,i)=>v+r[i],0n));
  }
  return t;
}
function motif(f,size){
  const out={};const masks=f.map(t=>t.reduce((m,v)=>m|1<<(v-1),0));
  for(let b=0;b<4096;b++)if(b.toString(2).replace(/0/g,'').length===size){
    const c=masks.filter(x=>(x&b)===x).length;out[c]=(out[c]??0)+1;
  }
  return out;
}
const graphs=data.map(([id,f])=>{const G=dual(f);return {id,G,t:traces(G),f};});
const groups=new Map(),cycle6={};
for(const {id,t} of graphs){
  const key=t.join(',');if(!groups.has(key))groups.set(key,[]);groups.get(key).push(id);
  assert.deepEqual(t.slice(0,5),[0n,132n,0n,660n,0n]);
  const c=(t[5]-3828n)/12n;assert(c>0n && t[5]===3828n+12n*c);
  cycle6[c]=(cycle6[c]??0)+1;
}
const ties=[...groups.values()].filter(x=>x.length>1);
assert.equal(groups.size,57);assert.deepEqual(ties,[[40,42],[54,59]]);
const certificates=[[40,42,6,1,2,4,[0,1,2,3,4,5,34,7,39,9,42,11,12,13,14,17,18,15,19,16,21,20,22,23,27,24,26,25,28,29,33,32,30,31,38,8,6,36,37,35,41,10,43,40]],[54,59,5,0,12,20,[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,36,37,18,32,27,20,22,23,24,25,28,21,26,29,30,31,33,34,35,19,38,39,40,41,42,43,17]]];
for(const [a,b,k,c,x,y,p] of certificates){
  const A=graphs.find(g=>g.id===a),B=graphs.find(g=>g.id===b);
  assert.equal(new Set(p).size,44);assert(p.every(j=>Number.isInteger(j)&&j>=0&&j<44));
  assert(A.G.every((ne,i)=>ne.every(j=>B.G[p[i]].includes(p[j]))));
  assert.equal(motif(A.f,k)[c],x);assert.equal(motif(B.f,k)[c],y);
}
const prefixCounts=Array.from({length:10},(_,i)=>new Set(graphs.map(({t})=>t.slice(0,i+1).join(','))).size);
assert.deepEqual(prefixCounts,[1,1,1,1,1,10,36,49,56,57]);
console.log({maps:graphs.length,distinctSpectra:groups.size,ties,prefixCounts,cycle6,
  witnesses:certificates.map(([a,b,k,c,x,y])=>({a,b,subsetSize:k,inducedFaceCount:c,multiplicities:[x,y]}))});

