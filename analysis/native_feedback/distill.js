function distill(data,control){
 const Q=data.quadricSupports.map(a=>a.reduce((s,i)=>s|(1n<<BigInt(i)),0n)),pop=x=>{let n=0;while(x){x&=x-1n;n++}return n},par=x=>pop(x)%2,ok=(x,s)=>{if(!x)throw Error(s)},B=new Map(),basis=[];
 function ins(M,x){while(x){let k=x.toString(2).length;if(M.has(k))x^=M.get(k);else{M.set(k,x);return true}}return false}
 for(let x of Q)if(ins(B,x))basis.push(x);let L=Q.map(x=>basis.reduce((s,b,i)=>s|(BigInt(par(x&b))<<BigInt(i)),0n));
 let seed=control.seed.concat(control.extension).filter(x=>x.pol==="X").map(x=>x.i),rank=new Map(),ids=[];for(let i of seed)if(ins(rank,L[i]))ids.push(i);ok(ids.length===52,"rank");
 let list=ids.slice(0,15),xor=(a,fn)=>a.reduce((s,i,j)=>fn(j+1)?s^Q[i]:s,0n),weights=a=>[0,1,2,3].map(b=>pop(xor(a,j=>j>>b&1))).concat(pop(xor(a,()=>true))),score=a=>weights(a).reduce((s,x)=>s+x,0),initial=weights(list),best=list.slice(),v=score(best),s=1234567,rand=n=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return Math.floor(s/2**32*n)};
 for(let step=0;step<50000;step++){let a=list.slice(),i=rand(15),j=rand(52),x=ids[j],k=a.indexOf(x);if(k>=0)[a[i],a[k]]=[a[k],a[i]];else a[i]=x;let d=score(a)-score(list),T=2.5*(1-step/50000)+.05;if(d<=0||rand(1000000)/1000000<Math.exp(-d/T))list=a;if(score(list)<v){best=list.slice();v=score(best)}}
 let gram=best.map(i=>best.map(j=>par(Q[i]&Q[j]))),dual=[]; // solve against 15 X axes by elimination of their pairing columns on quadric basis
 let M=new Map();for(let i=0;i<basis.length;i++){let x=best.reduce((s,j,k)=>s|(par(Q[j]&basis[i])<<k),0),y=basis[i];while(x){let k=31-Math.clz32(x);if(M.has(k)){let [a,b]=M.get(k);x^=a;y^=b}else{M.set(k,[x,y]);break}}}for(let i=0;i<15;i++){let x=1<<i,y=0n;while(x){let [a,b]=M.get(31-Math.clz32(x));x^=a;y^=b}ok(best.every((j,k)=>par(y&Q[j])===+(i===k)),"dual");dual.push(y)}
 let even=Array(16).fill(0),odd=Array(16).fill(0),minBad=16;for(let e=0;e<32768;e++){let sy=0,w=0;for(let j=0;j<15;j++)if(e>>j&1){sy^=j+1;w++}if(!sy){(w%2?odd:even)[w]++;if(w%2)minBad=Math.min(minBad,w)}}ok(odd[3]===35&&minBad===3,"RM");
 const f=p=>{let A=0,B=0;for(let w=0;w<=15;w++){let v=p**w*(1-p)**(15-w);A+=(even[w]+odd[w])*v;B+=odd[w]*v}return {accept:A,error:B/A,expectedInputs:15/A}};
 let p=.1,lo=.1,hi=.2;for(let i=0;i<70;i++){let x=(lo+hi)/2;if(f(x).error<x)lo=x;else hi=x}
 let rates=[.001,.01,.03,.05,.1,.14].map(p=>({p,...f(p),round2:f(f(p).error).error}));
 const support=x=>Array.from({length:130},(_,i)=>i).filter(i=>x>>BigInt(i)&1n);
 return {initialWeights:initial,optimizedWeights:weights(best),initialTotal:initial.reduce((s,x)=>s+x),optimizedTotal:v,axes:best,dualSupports:dual.map(support),dualWeights:dual.map(pop),outerXSupports:[0,1,2,3].map(b=>support(xor(best,j=>j>>b&1))),outerLogicalX:support(xor(best,()=>true)),even,odd,minBad,threshold:(lo+hi)/2,rates,note:"15 independent inner X directions, duals solved over quotient pairing. Ideal 15-to-1 Reed-Muller distillation with independent raw Z faults and perfect encoded Clifford operations. Optimized X-check/outer X representative support, not minimum proof or physical noise threshold."};
}
const fs=require('fs'),path=require('path');const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,'../../data',n),'utf8'));console.log(JSON.stringify(distill(read('toe_20261206_collective_quadric.json'),read('toe_20261206_control_minimal_seed.json')),null,2));
