"use strict";
function extended(){
 const ck=(x,m)=>{if(!x)throw Error(m)},ys=[-6,-4,-3,-2,-1,0,1,2,3,4,6],w=y=>y===0?2:ys.includes(y)?1:0,rows=[];
 // Ladder of n square faces, all cycles coherently oriented. Two external horizontal edges per face,
 // one rung between adjacent faces, and the two end rungs.
 let v=ys.map(a=>BigInt(w(a)**3));
 let last=0n;for(let n=1;n<=50;n++){
  let dim=v.reduce((s,x,i)=>s+x*BigInt(w(ys[i])),0n),neutral=2n**BigInt(3*n+1);
  if(n<=12||[20,30,50].includes(n))rows.push({n,edges:3*n+1,dimension:String(dim),neutral:String(neutral),neutralFraction:Number(neutral)/Number(dim),ratio:last?Number(dim)/Number(last):null});
  last=dim;
  v=ys.map(b=>v.reduce((s,x,i)=>s+x*BigInt(w(ys[i]-b)*w(b)**2),0n));
 }
 ck(rows[0].dimension==="26","single square");
 // Check direct edge assignments for two adjacent squares by face cycle coordinates and multiplicity.
 let direct=0,distribution={};for(let a of ys)for(let b of ys){let shared=a-b;if(!w(shared))continue;
  let f=[a,a,a,b,b,b,shared],z=f.filter(x=>x===0).length;direct+=2**z;distribution[z]=(distribution[z]||0)+1;
 }
 ck(direct===Number(rows[1].dimension),"two squares");
 // Neutral gauge configurations: each face wants a cyclic orientation on all its edges. 
 // For dual graph G, every edge has a bit choosing which incident face sees a positive sign.
 function faceTest(name,n,edges){
  const incident=Array.from({length:n},()=>[]);for(let i=0;i<edges.length;i++){let [a,b]=edges[i];incident[a].push([i,0]);incident[b].push([i,1]);}
  let best=-1,ways=0,hist={};for(let s=0;s<2**edges.length;s++){
   let sat=0;for(let list of incident){let signs=list.map(([i,t])=>((s>>i)&1)^t);sat+=Number(signs.every(x=>x===signs[0]));}
   hist[sat]=(hist[sat]||0)+1;if(sat>best){best=sat;ways=0;}if(sat===best)ways++;
  }
  // independent induced-bipartite proof via exhaustive subsets
  let inducedBest=0;for(let S=0;S<1<<n;S++){
   let cols=Array(n).fill(-1),good=true,count=0;for(let i=0;i<n;i++)if(S>>i&1){count++;if(cols[i]!==-1)continue;cols[i]=0;let stack=[i];while(stack.length){let a=stack.pop();for(let [u,v] of edges){let b=u===a?v:v===a?u:-1;if(b<0||!(S>>b&1))continue;if(cols[b]===-1){cols[b]=1-cols[a];stack.push(b);}else if(cols[b]===cols[a])good=false;}}}
   if(good)inducedBest=Math.max(inducedBest,count);
  }
  ck(best===inducedBest,"dual bipartite");
  return {name,faces:n,edges:edges.length,configurations:2**edges.length,best,ways,hist};
 }
 const K4=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)K4.push([i,j]);
 const oct=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if((i>>1)!==(j>>1))oct.push([i,j]);
 const bip=[];for(let i=0;i<4;i++)for(let j=4;j<8;j++)if(j-4!==i)bip.push([i,j]);
 const faces=[faceTest("tetrahedron dual K4",4,K4),faceTest("cube dual octahedron",6,oct),faceTest("octahedron dual cube",8,bip)];
 // For a supplied perturbation -J_C C -J_W W -J_Q Q + h.c., on an initially neutral face:
 const alignCoefficients=[];for(let L of [3,4,5,6])alignCoefficients.push({L,color:3**L/L,weak:2**L/L,combined:6**L/(2*L),unitPenaltyTotal:3**L/L+2**L/L+6**L/(2*L)});
 return {ladder:rows,direct,flowZeroCountHistogram:distribution,faces,alignCoefficients};
}
console.log(JSON.stringify(extended(),null,2));
