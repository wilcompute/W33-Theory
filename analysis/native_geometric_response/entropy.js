function entropyDeform(){
 const m=x=>(x%3+3)%3,c=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),e=v=>v.reduce((s,x,i)=>s+m(x)*3**i,0),sc=(x,a)=>e(c(x).map(v=>v*a)),su=(x,y)=>e(c(x).map((v,i)=>v+c(y)[i])),ca=x=>sc(x,c(x).find(Boolean)),dot=(x,y)=>m(c(x).reduce((s,v,i)=>s+v*c(y)[i],0)),ok=(x,s)=>{if(!x)throw Error(s)};
 let P=[...new Set(Array.from({length:80},(_,i)=>ca(i+1)))].sort((a,b)=>a-b),lm=new Map();for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=P[i],b=P[j],u=[a,b,ca(su(a,b)),ca(su(a,sc(b,2)))].sort((a,b)=>a-b);lm.set(u.join(","),u)}
 let L=[...lm.values()],all=L.map((_,i)=>i),mask=v=>v.reduce((s,i)=>s|(1n<<BigInt(i)),0n),A=P.map(p=>mask(all.filter(i=>L[i].includes(p)))),G=P.map(p=>mask(all.filter(i=>L[i].every(x=>dot(p,x)===0)))),full=mask(all),E=all.filter(i=>L[i].every(x=>x%9!==0)),C=all.filter(i=>!E.includes(i));
 function rank(v){let B=new Map();for(let x of v)while(x){let j=x.toString(2).length-1;if(B.has(j))x^=B.get(j);else{B.set(j,x);break}}return B.size}
 const pop=v=>{let k=0;while(v){v&=v-1n;k++}return k},edges=L.map((a,i)=>mask(all.filter(j=>j!==i&&a.some(x=>L[j].includes(x))))),ra=rank(A),rg=rank(G);ok(ra===39&&rg===39,"ranks");
 function info(r){let s=full^r,n=pop(r),sx=ra-rank(A.map(v=>v&s)),sz=rg-rank(G.map(v=>v&s)),tx=ra-rank(A.map(v=>v&r)),tz=rg-rank(G.map(v=>v&r)),cross=A.concat(G).filter(v=>(v&r)&&(v&s)).length,cut=all.reduce((v,i)=>v+((r>>BigInt(i))&1n?pop(edges[i]&s):0),0),crossRank=rank(A.map(a=>mask(G.flatMap((g,i)=>pop(a&g&r)%2?[i]:[])))),mutual=ra+rg-sx-sz-tx-tz;
 return {n,cross,cut,bell:crossRank,classical:mutual-2*crossRank,mixed:n-sx-sz,pureZ:ra-tx-sx};}
 let r=mask(E),base=info(r),h={};function tally(name,v){let d=Object.fromEntries(Object.keys(v).map(k=>[k,v[k]-base[k]])),key=JSON.stringify(d);h[name]??={};h[name][key]=(h[name][key]||0)+1}
 for(let i of E)tally("remove",info(r^(1n<<BigInt(i))));for(let i of C)tally("add",info(r^(1n<<BigInt(i))));
 for(let i of E.slice(0,12))for(let j of C)tally("swap",info(r^(1n<<BigInt(i))^(1n<<BigInt(j))));
 // Check global parity is unique relation, thermal marginal for point star.
 let star=mask(all.filter(i=>L[i].includes(P[0]))),starInfo=info(star),thermal=[];
 for(let b of [.25,.5,1,2,4]){let t=Math.tanh(b/2),u=(t+t**39)/(1+t**40),p=(1+u)/2,S=12-p*Math.log2(p)-(1-p)*Math.log2(1-p),D=u*Math.log((1+u)/(1-u));thermal.push({betaDelta:b,localCheckMean:u,entropyBits:S,flippedRelativeEntropyNats:D,localModularEnergyDifference:D,physicalSingleZEnergyZeroTemperature:4})}
 ok(starInfo.mixed===12,"star");return {base,deformations:h,swapSamples:12*C.length,starInfo,thermal};
}
console.log(JSON.stringify(entropyDeform(),null,2));
