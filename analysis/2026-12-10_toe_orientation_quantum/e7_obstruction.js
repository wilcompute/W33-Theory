'use strict';
function e7(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},E=R(8).flatMap(i=>R(i).map(j=>[j,i])),idx=new Map(E.map((x,i)=>[x.join(),i])),n=56,triples=R(n).flatMap(k=>R(k).flatMap(j=>R(j).map(i=>[i,j,k]))),key=a=>a.slice().sort((a,b)=>a-b).join(),ix=new Map(triples.map((a,i)=>[key(a),i])),perms=R(7).map(t=>R(n).map(i=>{let a=E[i%28].map(x=>x===t?t+1:x===t+1?t:x).sort((a,b)=>a-b);return idx.get(a.join())+28*Math.floor(i/28)})),orb=Array(triples.length).fill(-1),sizes=[];
for(let i of R(triples.length))if(orb[i]<0){let Q=[i];orb[i]=sizes.length;for(let j of Q)for(let p of perms){let k=ix.get(key(triples[j].map(x=>p[x])));if(orb[k]<0){orb[k]=orb[i];Q.push(k)}}sizes.push(Q.length)}
let t=R(n).map(i=>{let a=E[i%28],side=Math.floor(i/28),src=side?0:1,dst=side?1:0;return a.includes(src)&&!a.includes(dst)?[i,idx.get(a.map(x=>x===src?dst:x).sort((a,b)=>a-b).join())+28*side]:[i]});
let piv=new Map();for(let [i,j,k] of triples){let w=1n<<BigInt(orb[ix.get(key([i,j,k]))]);for(let a of t[i])for(let b of t[j])for(let c of t[k])if(new Set([a,b,c]).size===3)w^=1n<<BigInt(orb[ix.get(key([a,b,c]))]);while(w){let h=w.toString(2).length-1;if(piv.has(h))w^=piv.get(h);else{piv.set(h,w);break}}}
return {dimension:n,alternatingTensorCoordinates:triples.length,permutationOrbitCount:sizes.length,orbitSizes:sizes,transvectionConstraintRank:piv.size,invariantAlternatingTrilinearDimension:sizes.length-piv.size}
}
console.log(JSON.stringify(e7(),null,2));
