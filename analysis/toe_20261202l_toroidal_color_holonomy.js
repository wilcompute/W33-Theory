"use strict";
const calc=function calc(){
 const rows=[];
 for(let L=3;L<=9;L++)for(let M=3;M<=9;M++){
  const id=(i,j)=>((i%L+L)%L)*M+(j%M+M)%M,faces=[],adj=Array.from({length:L*M},()=>new Set),edge=new Map;
  for(let i=0;i<L;i++)for(let j=0;j<M;j++)for(let f of [[id(i,j),id(i+1,j),id(i+1,j+1)],[id(i,j),id(i,j+1),id(i+1,j+1)]]){
   let a=faces.length;faces.push(f);for(let b=0;b<3;b++){let u=f[b],v=f[(b+1)%3];adj[u].add(v);adj[v].add(u);let k=[u,v].sort((a,b)=>a-b).join(",");if(!edge.has(k))edge.set(k,[]);edge.get(k).push(a)}
  }
  if([...edge.values()].some(e=>e.length!==2)||adj.some(e=>e.size!==6)||L*M-edge.size+faces.length!==0)throw Error("torus");
  let colors=Array(L*M).fill(-1);faces[0].forEach((v,i)=>colors[v]=i);let changed=true,bad=false;
  while(changed&&!bad){changed=false;for(let f of faces){let c=f.map(v=>colors[v]),set=new Set(c.filter(x=>x>=0));if(set.size!==c.filter(x=>x>=0).length){bad=true;break}if(set.size===2){let j=c.indexOf(-1);colors[f[j]]=3-[...set].reduce((a,b)=>a+b,0);changed=true}}}
  let good=!bad&&colors.every(c=>c>=0),pred=L%3===0&&M%3===0;if(good!==pred)throw Error("holonomy");
  let four=(L%2===0&&M%2===0)?adj.every((a,i)=>[...a].every(j=>((Math.floor(i/M)%2)*2+i%M%2)!==((Math.floor(j/M)%2)*2+j%M%2))):null;
  rows.push({L,M,V:L*M,E:edge.size,F:faces.length,allDegree6:true,deficitZero:true,colorHolonomy:[L%3,M%3],threeColorable:good,parityFourColor:four})
 }
 return {rows,threeColorable:rows.filter(x=>x.threeColorable).length,cases:rows.length,scope:"Triangular toroidal quotient, zero local deficits and even degrees insufficient for global 3-coloring. Planar/sphere Heawood equivalence not contradicted. Color holonomy independent of supplied geometric curvature; not a gravity derivation."}
};
console.log(JSON.stringify(calc(),null,2));
