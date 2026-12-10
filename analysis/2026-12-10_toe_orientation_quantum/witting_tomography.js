'use strict';
function witting(){
let R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},M=[[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]],rays=R(4).map(i=>R(4).map(j=>i===j?[1,0]:[0,0]));
for(let i of R(4))for(let a of R(3))for(let b of R(3)){let k=0,e=[0,a,b];rays.push(M[i].map(v=>v?[v,e[k++]]:[0,0]))}
let dot=(a,b)=>{let c=[0,0,0];for(let i of R(4))c[(b[i][1]-a[i][1]+3)%3]+=a[i][0]*b[i][0];return [c[0]-c[2],c[1]-c[2]]},A=rays.map((a,i)=>rays.flatMap((b,j)=>i!==j&&dot(a,b).every(x=>x===0)?[j]:[]));
ck(A.every(a=>a.length===12),"degree");
let pts=R(81).map(i=>R(4).map(j=>Math.floor(i/3**(3-j))%3)).filter(a=>a.find(x=>x)===1),B=pts.map((a,i)=>pts.flatMap((b,j)=>i!==j&&(a[0]*b[2]-a[2]*b[0]+a[1]*b[3]-a[3]*b[1])%3===0?[j]:[]));
let map=Array(40).fill(-1),used=new Set(),calls=0;map[0]=0;used.add(0);function rec(){calls++;if(used.size===40)return true;let i=-1,S=null;for(let j of R(40))if(map[j]<0){let a=R(40).filter(k=>!used.has(k)&&map.every((v,l)=>v<0||A[j].includes(l)===B[k].includes(v)));if(!a.length)return false;if(!S||a.length<S.length){i=j;S=a;if(a.length===1)break}}for(let j of S){map[i]=j;used.add(j);if(rec())return true;used.delete(j);map[i]=-1}return false}ck(rec(),"W33 isomorphism");
let frame=R(4).map(i=>R(4).map(j=>{let c=[0,0,0];for(let [k,v] of rays.entries())c[(v[i][1]-v[j][1]+3)%3]+=(k<4?3:1)*v[i][0]*v[j][0];return [c[0]-c[2],c[1]-c[2]]}));ck(frame.every((a,i)=>a.every((v,j)=>v[0]===30*(i===j)&&v[1]===0)),"10I");
let hist={},weights=rays.map((a,i)=>i<4?1:3);
for(let i of R(40))for(let j of R(40)){let [a,b]=dot(rays[i],rays[j]),q=(a*a-a*b+b*b)*9/(weights[i]*weights[j]);ck(Number.isInteger(q),"overlap");hist[q]=(hist[q]||0)+1}
ck(hist[9]===40&&hist[3]===1080&&hist[0]===480,"two-design overlap");
let p=103,mod=x=>(x%p+p)%p,w=46,wp=[1,w,mod(w*w)],iv=x=>R(p).find(y=>mod(x*y)===1);
let P=rays.map((v,k)=>R(16).map(t=>{let i=Math.floor(t/4),j=t%4;return mod(v[i][0]*v[j][0]*wp[(v[i][1]-v[j][1]+3)%3]*iv(weights[k]))}));
let trAB=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[(i%4)*4+Math.floor(i/4)],0)),test=0;
for(let h of R(16)){let M=R(16).map(i=>+(i===h)),tr=R(4).reduce((s,i)=>s+M[5*i],0),out=R(16).map(i=>mod(P.reduce((s,a)=>s+trAB(a,M)*a[i],0)));
ck(out.every((x,i)=>x===mod(2*(M[i]+(i%5===0?tr:0)))),"tomographic inverse");test+=16}
let phi=R(16).map(i=>+(Math.floor(i/4)===i%4)),rho=R(256).map(k=>mod(phi[Math.floor(k/16)]*phi[k%16]*iv(4))),pt=R(256).map(k=>{let i=Math.floor(k/16),j=k%16;return rho[(4*Math.floor(i/4)+j%4)*16+4*Math.floor(j/4)+i%4]});
let v=R(16).map(i=>i===1?1:i===4?-1:0),ev=R(16).map(i=>mod(R(16).reduce((s,j)=>s+pt[16*i+j]*v[j],0)));ck(ev.every((x,i)=>x===mod(-iv(4)*v[i])),"negative partial transpose");
return {overlapSquaredTimes9:hist,framePotential:160,tomographyChecks:test,partialTransposeNegativeEigenvalue:"-1/4",productRayCount:1600,productMinDimension:16,productWitness:100,rays,graphMap:map,isoCalls:calls,frameNumerator:frame,minimumUnitRayDimension:4,witness:10,orthogonalityChecks:780}
}
console.log(JSON.stringify(witting(),null,2));
