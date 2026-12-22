const assert=require('node:assert/strict');
const n=7, v=x=>(x%n+n)%n, R=[0,1,2,3,4,5,6], F=R.flatMap(i=>[[i,v(i+1),v(i+3)],[i,v(i+2),v(i+3)]]);
const back=(a,b)=>[a,b].sort((x,y)=>x-y).join(',');
const modWalk=s=>{const a=[];for(const x of s){if(a.length>=2&&a[a.length-2]===x)a.pop();else a.push(x);}return a;};
const global={cases:0,detourLengths:{},simple:0};
const per=[];
for(const m of R)for(let d=1;d<=3;d++){
 const x=[v(m-d),m,v(m+d)], E=new Set(x.map((a,i)=>back(a,x[(i+1)%3])));
 assert.ok(!F.some(f=>x.every(a=>f.includes(a))));
 const cand=x.map((a,i)=>F.filter(f=>f.includes(a)&&f.includes(x[(i+1)%3])).map(f=>f.find(z=>!x.includes(z))));
 assert.ok(cand.every(y=>y.length===2&&y.every(z=>z!==undefined)));
 const lens=[], supports=[];
 for(const p of cand[0])for(const q of cand[1])for(const r of cand[2]){
  global.cases++;
  const w=modWalk([x[0],p,x[1],q,x[2],r,x[0]]);
  for(let i=1;i<w.length;i++)assert.ok(!E.has(back(w[i-1],w[i])));
  supports.push(new Set(w.slice(1).map((b,j)=>back(w[j],b))));const l=w.length-1;lens.push(l);global.detourLengths[l]=(global.detourLengths[l]||0)+1;
  if(new Set(w.slice(0,-1)).size===l)global.simple++;
 }
 const U=[...new Set(supports.flatMap(s=>[...s]))]; let hit=U.length;for(let b=0;b<(1<<U.length);b++){const chosen=U.filter((_,i)=>(b>>i)&1);if(chosen.length<hit&&supports.every(s=>chosen.some(e=>s.has(e))))hit=chosen.length;}
 const disjoint=supports.some((a,i)=>supports.slice(i+1).some(b=>[...a].every(e=>!b.has(e))));
 assert.equal(hit,2); assert.ok(disjoint); per.push(Math.min(...lens));
}
assert.equal(global.cases,168);
console.log(JSON.stringify({global,shortest:[...new Set(per)]}));
