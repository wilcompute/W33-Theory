function repairedOuter(dist,repair){
 const Z=repair.newDualSupports.map(a=>a.reduce((s,i)=>s|(1n<<BigInt(i)),0n)),X=dist.outerXSupports.map(a=>a.reduce((s,i)=>s|(1n<<BigInt(i)),0n)),LX=dist.outerLogicalX.reduce((s,i)=>s|(1n<<BigInt(i)),0n),pop=x=>{let n=0;while(x){x&=x-1n;n++}return n},supp=x=>Array.from({length:130},(_,i)=>i).filter(i=>x>>BigInt(i)&1n),even=[],odd=[];
 for(let m=1;m<32768;m++){let z=0n,sy=0,w=0;for(let j=0;j<15;j++)if(m>>j&1){z^=Z[j];sy^=j+1;w++}if(!sy)(w%2?odd:even).push({m,z,w:pop(z)})}even.sort((a,b)=>a.w-b.w);odd.sort((a,b)=>a.w-b.w);
 let M=new Map(),checks=[];for(let a of even){let m=a.m;while(m){let k=31-Math.clz32(m);if(M.has(k))m^=M.get(k);else{M.set(k,m);checks.push({mask:a.m,weight:a.w,support:supp(a.z)});break}}}
 let S=repair.chosen.map(c=>c.support.reduce((s,i)=>s|(1n<<BigInt(i)),0n));if(checks.length!==10||checks.some(c=>{let z=c.support.reduce((s,i)=>s|(1n<<BigInt(i)),0n);return [...X,LX,...S].some(x=>pop(x&z)%2)}))throw Error("check");
 return {checks,totalZWeight:checks.reduce((s,c)=>s+c.weight,0),logicalZ:{weight:odd[0].w,support:supp(odd[0].z)},spectatorWeight:repair.totalSpectatorWeight,totalCheckWeight:1014+dist.optimizedWeights.slice(0,4).reduce((s,x)=>s+x,0)+checks.reduce((s,c)=>s+c.weight,0)+repair.totalSpectatorWeight};
}
const fs=require('fs'),path=require('path');const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,'../../data',n),'utf8'));console.log(JSON.stringify(repairedOuter(read('toe_20261206_feedback_distill.json'),read('toe_20261206_locality_repair.json')),null,2));
