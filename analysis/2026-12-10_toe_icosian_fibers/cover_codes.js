'use strict';
function coverCodes(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mod=(x,n)=>(x%n+n)%n,pc=x=>{let n=0;while(x){x&=x-1n;n++}return n},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let steps=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let s of [1,-1])steps.push(R(3).map(k=>k===i?1:k===j?s:0));
let out=[];
for(let k of [2,3,4])for(let type of ["SC","FCC","BCC"]){let M=type==="SC"?2*k:4*k,shifts=type==="SC"?[[0,0,0]]:type==="FCC"?[[0,0,0],[2*k,2*k,0],[2*k,0,2*k],[0,2*k,2*k]]:[[0,0,0],[2*k,2*k,2*k]],key=a=>shifts.map(s=>a.map((x,i)=>mod(x+s[i],M)).join(",")).sort()[0],V=new Map();
for(let x=0;x<M;x++)for(let y=0;y<M;y++)for(let z=0;z<M;z++)if((x+y+z)%2===0){let v=key([x,y,z]);if(!V.has(v))V.set(v,V.size)}
let sites=[...V.keys()].map(s=>s.split(",").map(Number)),next=(x,s)=>V.get(key(x.map((v,i)=>v+s[i]))),E=sites.flatMap((x,i)=>steps.map((s,j)=>({i,j,t:next(x,s)}))),normals=type==="SC"?[[2,0,0]]:type==="FCC"?[[1,1,1],[2,0,0]]:[[1,1,0],[1,-1,0],[2,0,0]],seams=normals.map(h=>({h2:h,weight:E.filter(({i,j})=>Math.abs(Math.floor(dot(h,sites[i].map((v,l)=>v+steps[j][l]))/(4*k))-Math.floor(dot(h,sites[i])/(4*k)))%2).length}));
let n=sites.length*6,expected=type==="SC"?24*k**3:type==="FCC"?48*k**3:96*k**3;ck(n===expected,"N");
let minZ=type==="BCC"?3*k:2*k,minX=type==="SC"?8*k*k:type==="FCC"?12*k*k:24*k*k;ck(Math.min(...seams.map(x=>x.weight))===minX,"seam");
let cycleStats=[];
for(let h of normals){let dir=steps.map((s,j)=>{let t=0,x=sites[0],i=0;do{i=next(sites[i],s);t++;}while(i!==0);let winding=dot(h,s)*t/(4*k);ck(Number.isInteger(winding),"wind");return {j,length:t,odd:mod(winding,2),cycles:sites.length/t}});cycleStats.push({h2:h,straight:dir,straightLower:dir.reduce((s,x)=>s+x.odd*x.cycles,0)})}
if(type==="BCC"){let h=[2,0,0],patterns=[[1,1,1],[1,1,-1],[1,-1,1],[1,-1,-1]],counts=Array(6).fill(0);for(let sign of patterns){let word=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let s=R(3).map(l=>l===i?sign[i]:l===j?sign[j]:0);let q=steps.findIndex(t=>t.every((x,l)=>x===s[l])||t.every((x,l)=>x===-s[l]));ck(q>=0,"dir");counts[q]+=k;word.push(s)}let cur=0,seen=new Set([cur]);for(let r=0;r<k;r++)for(let s of word){cur=next(sites[cur],s);if(cur!==0)seen.add(cur)}ck(cur===0&&seen.size===3*k,"diag");ck(mod(dot(h,sign)/2,2)===1,"odd")}ck(counts.every(x=>x===2*k),"fractional");cycleStats.push({diagonalFractionalBound:4*sites.length/(2*k),directionMultiplicity:counts});
for(let h of [[1,1,0],[1,-1,0]]){let used=new Set(),cycles=0;for(let sign of [-1,1]){let seen=new Set();for(let i of R(sites.length))if(!seen.has(i)){let cur=i,len=0;do{seen.add(cur);let s=[1,sign*(sites[cur][0]%2?-1:1),0],j=steps.findIndex(t=>t.join()===s.join());ck(!used.has(cur*6+j),"edge overlap");used.add(cur*6+j);cur=next(sites[cur],s);len++}while(cur!==i);ck(len===4*k,"zigzag");cycles++}}ck(cycles===8*k*k,"zigzag count");cycleStats.push({h2:h,extraZigzag:cycles})}}
out.push({type,k,V:sites.length,n,dZ:minZ,dX:minX,seams,cycleStats})
}return out
}
console.log(JSON.stringify(coverCodes(),null,2));
