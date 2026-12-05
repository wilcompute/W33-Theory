function ternaryBridge(){
 const mod=x=>(x%3+3)%3,assert=(v,m)=>{if(!v)throw Error(m)};
 const coords=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3);
 const enc=v=>v.reduce((s,x,i)=>s+mod(x)*3**i,0);
 const scale=(x,a)=>enc(coords(x).map(t=>a*t));
 const sum=(x,y)=>enc(coords(x).map((t,i)=>t+coords(y)[i]));
 const canon=x=>{let v=coords(x),c=v.find(Boolean);return scale(x,c)};
 const P=[...new Set(Array.from({length:80},(_,i)=>canon(i+1)))].sort((a,b)=>a-b);
 const lines=new Map();for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let u=[P[i],P[j],canon(sum(P[i],P[j])),canon(sum(P[i],scale(P[j],2)))].sort((a,b)=>a-b);lines.set(u.join(","),u)}
 const L=[...lines.values()].sort((a,b)=>{for(let i=0;i<4;i++)if(a[i]!==b[i])return a[i]-b[i];return 0});
 const dot=(x,y)=>mod(coords(x).reduce((s,t,i)=>s+t*coords(y)[i],0));
 const A=P.map(p=>L.map(u=>+u.includes(p))),G=P.map(p=>L.map(u=>+u.every(x=>dot(p,x)===0)));
 function rank(A){let a=A.map(v=>v.reduce((s,x,i)=>s|(BigInt(x)<<BigInt(i)),0n)),basis=new Map();for(let v of a)while(v){let p=v.toString(2).length-1;if(basis.has(p))v^=basis.get(p);else{basis.set(p,v);break}}return basis.size}
 assert(P.length===40&&L.length===130&&A.every(a=>G.every(g=>a.reduce((s,x,i)=>s+x*g[i],0)%2===0)),"CSS");
 const step=x=>{let t=Math.floor(x/27),y=x%27;return enc([ -2*t, y%3-t, Math.floor(y/3)%3,Math.floor(y/9)%3])};
 let U=[1,3,canon(sum(1,3)),canon(sum(1,scale(3,2)))].sort((a,b)=>a-b),T=[];
 for(let i=0;i<40;i++){let j=L.findIndex(v=>v.join(",")===U.join(","));assert(j>=0&&!T.includes(j),"orbit");T.push(j);U=U.map(x=>canon(step(x))).sort((a,b)=>a-b)}
 let R=Array.from({length:130},(_,i)=>i).filter(x=>!T.includes(x));
 const r=rank(A),s=rank(G),sub=(H,T)=>H.map(u=>T.map(i=>u[i]));
 function logical(H,J,T,R){return T.length-rank(sub(H,T))-rank(J)+rank(sub(J,R))}
 const supports=[logical(A,G,T,R),logical(G,A,T,R)],complement=[logical(A,G,R,T),logical(G,A,R,T)];
 const degrees=T.map(i=>T.filter(j=>j!==i&&L[i].some(x=>L[j].includes(x))).length);
 assert(degrees.every(d=>d===12),"degree");
 // Explicit SRG falsifier: W(3,3) requires 2 common neighbors on every adjacent pair.
 let common={};for(let i of T)for(let j of T)if(i<j&&L[i].some(x=>L[j].includes(x))){let k=T.filter(k=>k!==i&&k!==j&&L[i].some(x=>L[k].includes(x))&&L[j].some(x=>L[k].includes(x))).length;common[k]=(common[k]||0)+1}
 return {N:L.length,K:L.length-r-s,ranks:[r,s],orbitSize:T.length,orbitSupportLogical:supports,complementSupportLogical:complement,orbitCheckRanks:[rank(sub(A,T)),rank(sub(G,T))],orbitCoordinates:T,adjacentCommonNeighborHistogram:common};
}
console.log(JSON.stringify(ternaryBridge(),null,2));
