'use strict';
function witting(){
let R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},M=[[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]],rays=R(4).map(i=>R(4).map(j=>i===j?[1,0]:[0,0]));
for(let i of R(4))for(let a of R(3))for(let b of R(3)){let k=0,e=[0,a,b];rays.push(M[i].map(v=>v?[v,e[k++]]:[0,0]))}
let dot=(a,b)=>{let c=[0,0,0];for(let i of R(4))c[(b[i][1]-a[i][1]+3)%3]+=a[i][0]*b[i][0];return [c[0]-c[2],c[1]-c[2]]},A=rays.map((a,i)=>rays.flatMap((b,j)=>i!==j&&dot(a,b).every(x=>x===0)?[j]:[]));
ck(A.every(a=>a.length===12),"degree");
let pts=R(81).map(i=>R(4).map(j=>Math.floor(i/3**(3-j))%3)).filter(a=>a.find(x=>x)===1),B=pts.map((a,i)=>pts.flatMap((b,j)=>i!==j&&(a[0]*b[2]-a[2]*b[0]+a[1]*b[3]-a[3]*b[1])%3===0?[j]:[]));
let map=Array(40).fill(-1),used=new Set(),calls=0;map[0]=0;used.add(0);function rec(){calls++;if(used.size===40)return true;let i=-1,S=null;for(let j of R(40))if(map[j]<0){let a=R(40).filter(k=>!used.has(k)&&map.every((v,l)=>v<0||A[j].includes(l)===B[k].includes(v)));if(!a.length)return false;if(!S||a.length<S.length){i=j;S=a;if(a.length===1)break}}for(let j of S){map[i]=j;used.add(j);if(rec())return true;used.delete(j);map[i]=-1}return false}ck(rec(),"W33 isomorphism");
let frame=R(4).map(i=>R(4).map(j=>{let c=[0,0,0];for(let [k,v] of rays.entries())c[(v[i][1]-v[j][1]+3)%3]+=(k<4?3:1)*v[i][0]*v[j][0];return [c[0]-c[2],c[1]-c[2]]}));ck(frame.every((a,i)=>a.every((v,j)=>v[0]===30*(i===j)&&v[1]===0)),"10I");
let p=103,mod=x=>(x%p+p)%p,omega=R(p).find(x=>mod(x*x+x+1)===0),pow=[1,omega,mod(omega*omega)],iv=x=>R(p).find(y=>mod(x*y)===1),P=rays.map((v,k)=>R(16).map(t=>{let i=Math.floor(t/4),j=t%4;return mod(v[i][0]*v[j][0]*pow[(v[i][1]-v[j][1]+3)%3]*iv(k<4?1:3))}));
function rank(a){let B=new Map();for(let v of a){v=v.map(mod);for(let [i,b] of B){let c=v[i];v=v.map((x,j)=>mod(x-c*b[j]))}let i=v.findIndex(x=>x);if(i>=0){let f=iv(v[i]);B.set(i,v.map(x=>mod(x*f)))}}return B.size}
let product=(a,b)=>R(16).map(t=>{let i=Math.floor(t/4),j=t%4;return mod(R(4).reduce((s,k)=>s+a[4*i+k]*b[4*k+j],0))}),tr=a=>mod(R(4).reduce((s,i)=>s+a[5*i],0));
let PP=R(40).flatMap(i=>R(40).map(j=>product(P[i],P[j]))),S=[],K=[];for(let h of R(16)){S.push(R(1600).map(t=>mod(PP[t][h]+PP[(t%40)*40+Math.floor(t/40)][h])));K.push(R(1600).map(t=>mod(PP[t][h]-PP[(t%40)*40+Math.floor(t/40)][h])))}
ck(rank(P)===16&&rank(S)===16&&rank(K)===15&&rank(S.concat(K))===31,"optimal face dimension");
let zeroChecks=0;for(let i of R(40))for(let j of A[i]){ck(PP[i*40+j].every(x=>x===0),"orthogonality product");zeroChecks++}
return {field:p,omega,projectorSpan:rank(P),symmetricSpan:rank(S),antisymmetricSpan:rank(K),combinedSpan:rank(S.concat(K)),zeroChecks,rays,graphMap:map,isoCalls:calls,frameNumerator:frame,minimumUnitRayDimension:4,witness:10,orthogonalityChecks:780}
}
console.log(JSON.stringify(witting(),null,2));
