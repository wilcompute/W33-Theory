"use strict";
function main(){
const ok=(x,s)=>{if(!x)throw Error(s)}; const bit=i=>1n<<BigInt(i);
  const norm=a=>{let k=a.find(x=>x!==0);return a.map(x=>(x*k)%3);};
  const idx=a=>a.reduce((v,x,i)=>v+x*3**i,0);
  const points=Array.from({length:80},(_,i)=>i+1).map(k=>Array.from({length:4},(_,j)=>Math.floor(k/3**j)%3)).filter(x=>x.find(y=>y)!==2);
  const lines=new Map();
  for(let i=0;i<40;i++)for(let j=0;j<i;j++){
    const a=points[i],b=points[j], row=[a,b,...[1,2].map(k=>norm(a.map((x,w)=>(x+k*b[w])%3)))];
    lines.set(row.map(idx).sort((x,y)=>x-y).join(","),row);
  }
  ok(lines.size===130,"PG line count");
  const rankOne=x=>(x[0]*x[3]-x[1]*x[2])%3===0;
  const matching=new Set([[1,0],[0,1],[1,1],[1,2]].map(([u,v])=>idx(norm([u*u,u*v,u*v,v*v].map(k=>k%3)))));
  const supports=[], monitor=[];
  let i0=0;
  for(const L of lines.values()){
    const qL=L.every(rankOne), sat=L.filter(x=>matching.has(idx(x))).length;
    if(qL){supports.push(i0);ok(sat===1,"perfect matching on transversal quadric");}
    if(sat%2)monitor.push(i0);
    i0++;
  }
  ok(supports.length===8,"quadric weight");
  const us=[[1,0],[0,1],[1,1],[1,2]];
  const Pmask=A=>A.reduce((v,i)=>v|bit(i),0n);
  const A=Pmask(supports), pList=[[0,1,2,3],[0,1,3,2],[1,0,2,3]];
  const selectors=pList.map(p=>{
    const M=new Set(us.map(([u,v],j)=>{const [c,d]=us[p[j]];return idx(norm([u*c,u*d,v*c,v*d].map(k=>k%3)));}));
    return [...lines.values()].map((L,i)=>L.filter(x=>M.has(idx(x))).length%2?i:-1).filter(i=>i>=0);
  });
  const cand=selectors.map(Pmask);
  ok((cand[0]&cand[1]&cand[2])===A,"three monitors must isolate P");
  ok(cand[0]===Pmask(monitor),"first monitor equals S");

const makePerm=a=>a.length===0?[[]]:a.flatMap((x,i)=>makePerm(a.filter((_,j)=>j!==i)).map(r=>[x,...r]));const perms=makePerm([0,1,2,3]);
const allMasks=perms.map(p=>{
    const M=new Set(us.map(([u,v],j)=>{const [c,d]=us[p[j]];return idx(norm([u*c,u*d,v*c,v*d].map(k=>k%3)));}));
    return Pmask([...lines.values()].map((L,i)=>L.filter(x=>M.has(idx(x))).length%2?i:-1).filter(i=>i>=0));
});
const signatures=Array.from({length:130},(_,i)=>allMasks.reduce((s,v,j)=>s+Number((v>>BigInt(i))&1n)*2**j,0));
const cls=[new Set([0]),new Set()];
for(let i=0;i<130;i++){
 cls[+supports.includes(i)].add(signatures[i]);
 for(let j=0;j<i;j++)cls[+(supports.includes(i)!==supports.includes(j))].add(signatures[i]^signatures[j]);
}
const deltas=[...new Set([...cls[0]].flatMap(x=>[...cls[1]].map(y=>x^y)))];
if(deltas.includes(0)) return {collisions:1,cls:cls.map(x=>x.size)};
const which=v=>Array.from({length:24},(_,i)=>i).filter(i=>(v>>i)&1);
for(let w=1;w<=10;w++){
 let count=0,best=0;
 function go(j,left,k){if(best)return;if(!left){count++;if(deltas.every(d=>d&k))best=k;return;}for(let i=j;i<=24-left;i++)go(i+1,left-1,k|(1<<i));}
 go(0,w,0);if(best)return{cls:cls.map(x=>x.size),diffs:deltas.length,w,count,rows:which(best).map(i=>perms[i])};
}
return {none:true,cls:cls.map(x=>x.size)};

}
const out=main(); if(out.w!==10)throw Error("minimum selector"); console.log(JSON.stringify(out,null,2));

