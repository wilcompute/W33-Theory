function coupling(data){
 const O=data.orbits,typ=x=>x===0?0:[1,2,4,7].includes(x)?1:2,delta=i=>(i>>3)^(i&7),T=O.map(o=>typ(delta(o[0]))),ok=(x,s)=>{if(!x)throw Error(s)};
 ok(O.every((o,i)=>o.every(x=>typ(delta(x))===T[i])),"invariant");
 let ranks=[0,1,2].map(t=>T.filter(x=>x===t).length),raw=[],maxLeak=0,dist={};for(let a=0;a<24;a++)for(let b=0;b<24;b++){let p=0;for(let x of O[a])for(let y of O[b])p+=+(delta(x)===delta(y));p/=O[a].length*O[b].length;let leak=p*(1-p);maxLeak=Math.max(maxLeak,leak);let k=String(p);dist[k]=(dist[k]||0)+1;raw.push({a,b,p,leak})}
 let coarse=Array.from({length:24},(_,i)=>Array.from({length:24},(_,j)=>+(T[i]===T[j]))),coarseRank=coarse.flat().reduce((s,x)=>s+x,0);
 let a=T.indexOf(0),b=T.indexOf(1),tests=[0,.1,Math.PI/4,Math.PI/2,Math.PI].map(theta=>({theta,concurrence:Math.abs(Math.sin(theta)),purity:1-.5*Math.sin(theta)**2}));
 return {ranks,coarseRank,rawEqualityDistribution:dist,rawEqualityMaxLeakageCoefficient:maxLeak,logicalOrbits:[a,b],tests,coarse,raw};
}
const fs=require('fs'),path=require('path');console.log(JSON.stringify(coupling(JSON.parse(fs.readFileSync(path.join(__dirname,'../../data/toe_20261206_autonomous_junction_exact.json'),'utf8'))),null,2));
