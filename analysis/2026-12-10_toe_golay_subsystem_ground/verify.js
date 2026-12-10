"use strict";
const A=[11415553,14442498,1503236,3006472,6012944,10072096,11755584,15122560,6533376,15290880,8164352,14096384,7973,8559,17118,34236,68472,133589,265359,525883,1051766,2099145,4198290,8391395];
function verify(A){
const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n},sum=a=>a.reduce((s,x)=>s+x,0);
let cols=Array.from({length:24},(_,i)=>A.reduce((s,x,j)=>s|((x>>i&1)<<j),0)),C=[];for(let m=0;m<4096;m++){let x=0;for(let i=0;i<12;i++)if(m>>i&1)x^=A[i];C.push(x)}
ck(new Set(C).size===4096&&Math.min(...C.slice(1).map(pop))===8,"code");
ck(A.every((x,i)=>x===cols[i]&&pop(x)===8),"sym octads");
let orth=0;for(let x of A)for(let y of A){ck(pop(x&y)%2===0,"A squared");orth++}
let qubits=[],r=Array.from({length:24},()=>[]),c=Array.from({length:24},()=>[]);for(let i=0;i<24;i++)for(let j=0;j<24;j++)if(A[i]>>j&1){let k=qubits.length;qubits.push([i,j]);r[i].push(k);c[j].push(k)}
let mask=l=>l.reduce((a,k)=>a|1n<<BigInt(k),0n),gx=r.flatMap(l=>l.slice(1).map((k,i)=>mask([l[i],k]))),gz=c.flatMap(l=>l.slice(1).map((k,i)=>mask([l[i],k]))),sym=(a,b)=>{let x=a&b,n=0;while(x){x&=x-1n;n^=1}return n};
function rank(rows){let p=new Map();for(let x of rows)while(x){let k=x.toString(2).length;if(p.has(k))x^=p.get(k);else{p.set(k,x);break}}return p.size}
let sx=C.slice(1).map(v=>mask(qubits.map(([i,j],k)=>v>>j&1?k:-1).filter(k=>k>=0))),sz=C.slice(1).map(v=>mask(qubits.map(([i,j],k)=>v>>i&1?k:-1).filter(k=>k>=0)));
let stChecks=0;for(let x of sx.slice(0,64))for(let z of gz){ck(!sym(x,z),"X stab");stChecks++}for(let z of sz.slice(0,64))for(let x of gx){ck(!sym(x,z),"Z stab");stChecks++}
ck(rank(sx)===12&&rank(sz)===12&&rank([...gx,...sx])===168&&rank([...gz,...sz])===168,"center");
let commRows=gx.map(x=>gz.reduce((s,z,i)=>s|(BigInt(sym(x,z))<<BigInt(i)),0n));ck(rank(commRows)===156,"gauge rank");
let h={},examples=[],minPair=Infinity,maxPair=0;
for(let v of C.filter(x=>pop(x)===8)){
 let ints=A.map(x=>pop(x&v)),pattern=[0,2,4,6,8].map(k=>ints.filter(x=>x===k).length).join(",");
 h[pattern]=(h[pattern]||0)+1;ck(ints.every(x=>x%2===0)&&sum(ints)===64,"even intersections");
 // construct disjoint row pairs among 64 occupied cells
 let pairs=[];for(let i=0;i<24;i++){let l=r[i].filter(k=>v>>qubits[k][1]&1);for(let j=0;j<l.length;j+=2)pairs.push([l[j],l[j+1]])}
 ck(pairs.length===32&&new Set(pairs.flat()).size===64,"32 terms");
 // chain-only cost by unique parity solution along row path
 let count=0;for(let i=0;i<24;i++){let p=0;for(let j=0;j<7;j++){p^=v>>qubits[r[i][j]][1]&1;count+=p}}
 minPair=Math.min(minPair,count);maxPair=Math.max(maxPair,count);
 if(examples.length<3)examples.push({octad:v,pairs,chainCost:count})
}
return {n:qubits.length,gx:gx.length,gz:gz.length,rankX:rank(gx),rankZ:rank(gz),centerX:rank(sx),centerZ:rank(sz),gaugePairs:rank(commRows),logical:192-24-156,orth,stChecks,octads:759,intersectionHistogram:h,chainMinOrder:minPair,chainMaxOrder:maxPair,completeRowFirstOrder:32,examples};
}
console.log(JSON.stringify(verify(A),null,2));
