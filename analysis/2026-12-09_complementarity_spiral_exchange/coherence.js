"use strict";
function coherence(){
 const ck=(v,m)=>{if(!v)throw Error(m)},phi=(1+Math.sqrt(5))/2;
 // local reversible carry implementation
 const L=x=>x^((x&4)?3:0),T=x=>x^((x&3)===3?4:0),gate=Array.from({length:8},(_,x)=>L(T(L(x))));
 ck(gate.join(",")==="0,1,2,4,3,5,6,7","carry gate");
 const graph=(name,n,edges,expected)=>({name,n,edges,expected}),path=n=>Array.from({length:n-1},(_,i)=>[i,i+1]),fork=(arms)=>{let e=[],n=1;for(let a of arms){let p=0;for(let i=0;i<a;i++){e.push([p,n]);p=n++;}}return [n,e]};
 let graphs=[...Array.from({length:8},(_,i)=>graph("A"+(i+2),i+2,path(i+2),2*Math.cos(Math.PI/(i+3)))),graph("Fib",2,[[0,1],[1,1]],phi)];
 for(let [name,arms,h] of [["D4",[1,1,1],6],["E6",[1,2,2],12],["E7",[1,2,3],18],["E8",[1,2,4],30]]){let [n,e]=fork(arms);graphs.push(graph(name,n,e,2*Math.cos(Math.PI/h)));}
 const rows=[];
 for(let {name,n,edges,expected} of graphs){
  let adj=Array.from({length:n},()=>[]);for(let [a,b] of edges){adj[a].push(b);if(a!==b)adj[b].push(a);}
  let v=Array(n).fill(1);for(let t=0;t<3000;t++){let w=v.map((x,i)=>x+adj[i].reduce((s,j)=>s+v[j],0)),norm=Math.max(...w);v=w.map(x=>x/norm);}
  let d=adj[0].reduce((s,j)=>s+v[j],0)/v[0];ck(Math.abs(d-expected)<1e-10,"PF");
  let paths=Array.from({length:n},(_,i)=>[i]);for(let i=0;i<4;i++)paths=paths.flatMap(p=>adj[p.at(-1)].map(a=>[...p,a]));
  const op=(p,i)=>{if(p[i-1]!==p[i+1])return [];let a=p[i-1],b=p[i];return adj[a].map(c=>{let q=p.slice();q[i]=c;return [q.join(","),Math.sqrt(v[b]*v[c])/(d*v[a])];});};
  const apply=(m,i)=>{let z=new Map();for(let [p,w] of m)for(let [q,x] of op(p.split(",").map(Number),i))z.set(q,(z.get(q)||0)+w*x);return z};
  const err=(a,b,c=1)=>Math.max(0,...Array.from(new Set([...a.keys(),...b.keys()])).map(k=>Math.abs((a.get(k)||0)-c*(b.get(k)||0))));
  let residual=0;for(let p of paths){let x=new Map([[p.join(","),1]]);for(let i=1;i<=3;i++){let a=apply(x,i);residual=Math.max(residual,err(apply(a,i),a));if(i<3)residual=Math.max(residual,err(apply(apply(a,i+1),i),a,1/d**2));}residual=Math.max(residual,err(apply(apply(x,1),3),apply(apply(x,3),1)));}
  ck(residual<1e-10,"TL");
  rows.push({name,n,paths:paths.length,d,kappa:1/d**2,sharpSumMax:1+1/d,conditionalYes:1/d**2,TLResidual:residual});
 }
 // Fusion path size ratios (not a QCA index calculation on physical blockade).
 let a=1n,b=1n,ratio=[];for(let n=1;n<=40;n++){if(n<=8||[12,20,40].includes(n))ratio.push({n,dim:String(a),next:String(b),ratio:Number(b)/Number(a)});[a,b]=[b,a+b];}
 return {carryTruthTable:gate,gateCount:{CNOT:4,Toffoli:1},coherence:rows,fusionGrowth:ratio};
}
console.log(JSON.stringify(coherence(),null,2));
