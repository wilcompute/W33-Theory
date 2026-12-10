'use strict';
function witting(){
let R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},M=[[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]],rays=R(4).map(i=>R(4).map(j=>i===j?[1,0]:[0,0]));
for(let i of R(4))for(let a of R(3))for(let b of R(3)){let k=0,e=[0,a,b];rays.push(M[i].map(v=>v?[v,e[k++]]:[0,0]))}
let dot=(a,b)=>{let c=[0,0,0];for(let i of R(4))c[(b[i][1]-a[i][1]+3)%3]+=a[i][0]*b[i][0];return [c[0]-c[2],c[1]-c[2]]},A=rays.map((a,i)=>rays.flatMap((b,j)=>i!==j&&dot(a,b).every(x=>x===0)?[j]:[]));
ck(A.every(a=>a.length===12),"degree");
let pts=R(81).map(i=>R(4).map(j=>Math.floor(i/3**(3-j))%3)).filter(a=>a.find(x=>x)===1),B=pts.map((a,i)=>pts.flatMap((b,j)=>i!==j&&(a[0]*b[2]-a[2]*b[0]+a[1]*b[3]-a[3]*b[1])%3===0?[j]:[]));
let map=Array(40).fill(-1),used=new Set(),calls=0;map[0]=0;used.add(0);function rec(){calls++;if(used.size===40)return true;let i=-1,S=null;for(let j of R(40))if(map[j]<0){let a=R(40).filter(k=>!used.has(k)&&map.every((v,l)=>v<0||A[j].includes(l)===B[k].includes(v)));if(!a.length)return false;if(!S||a.length<S.length){i=j;S=a;if(a.length===1)break}}for(let j of S){map[i]=j;used.add(j);if(rec())return true;used.delete(j);map[i]=-1}return false}ck(rec(),"W33 isomorphism");
let frame=R(4).map(i=>R(4).map(j=>{let c=[0,0,0];for(let [k,v] of rays.entries())c[(v[i][1]-v[j][1]+3)%3]+=(k<4?3:1)*v[i][0]*v[j][0];return [c[0]-c[2],c[1]-c[2]]}));ck(frame.every((a,i)=>a.every((v,j)=>v[0]===30*(i===j)&&v[1]===0)),"10I");
return {rays,graphMap:map,isoCalls:calls,frameNumerator:frame,minimumUnitRayDimension:4,witness:10,orthogonalityChecks:780}
}
console.log(JSON.stringify(witting(),null,2));
