'use strict';
const assert=require('node:assert/strict');
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const mod=(a,d)=>(a%d+d)%d;
function factors(n){let f=[];for(let p=2;p*p<=n;p++)if(n%p===0){let q=1;while(n%p===0){n/=p;q*=p}f.push(q)}if(n>1)f.push(n);return f}
function inv(a,m){for(let t=0;t<m;t++)if(a*t%m===1)return t;throw Error('not invertible')}
function crtE(d){return Array.from({length:d},(_,p)=>factors(d).reduce((s,q)=>s+(d/q)*mod(inv(d/q,q)*p,q),0))}
const trim=a=>{while(a.length>1&&a.at(-1)===0n)a.pop();return a};
function divide(a,b){a=a.slice();let q=Array(Math.max(1,a.length-b.length+1)).fill(0n);while(a.length>=b.length&&a.some(v=>v!==0n)){let j=a.length-b.length;let t=a.at(-1)/b.at(-1);q[j]=t;for(let i=0;i<b.length;i++)a[i+j]-=t*b[i];trim(a)}return [trim(q),trim(a)]}
let cyclo={1:[-1n,1n]};
function phi(n){if(cyclo[n])return cyclo[n];let a=Array(n+1).fill(0n);a[0]=-1n;a[n]=1n;for(let m=1;m<n;m++)if(n%m===0){let [q,r]=divide(a,phi(m));assert(r.every(x=>x===0n));a=q}return cyclo[n]=a}
function support(E){let d=E.length;let v=E.map(BigInt),set=[];for(let k=1;k<d;k++){let m=d/gcd(d,k);if(divide(v,phi(m))[1].some(x=>x!==0n))set.push(k)}return set}
function expectedSupport(d){return Array.from({length:d-1},(_,i)=>i+1).filter(k=>factors(d/gcd(d,k)).length===1)}
function metrics(E){let d=E.length,S=new Map;for(let a of E)for(let b of E)S.set(a+b,(S.get(a+b)||0)+1);let n=[...S.values()];return {P:n.reduce((s,x)=>s+x*x,0)/d**3,Fe:(n.reduce((s,x)=>s+x**1.5,0)/d**2.5)**2,herald:n.includes(d)?1/d:0,shells:n.length}}
function carryP(q){let v=[1];for(let x of q){let a=(2+1/x**2)/3,b=(1-1/x**2)/6,w=Array(v.length+2).fill(0);v.forEach((z,i)=>{w[i]+=b*z;w[i+1]+=a*z;w[i+2]+=b*z});v=w}return v[q.length]}
let tests=0,branchTests=0,carryChecks=0,rows=[];
for(let d=2;d<=128;d++){
 let q=factors(d),E=crtE(d),must=expectedSupport(d);assert.deepEqual(support(E),must);
 assert(E.every((v,p)=>mod(v,d)===p));assert.equal(Math.max(...E),q.reduce((s,x)=>s+d-d/x,0));assert(E.slice(1).every(v=>v>0));assert.equal(must.length,q.reduce((s,x)=>s+x-1,0));tests+=d;let P=metrics(E).P;assert(Math.abs(P-carryP(q))<1e-12);assert(P>=5/(6*Math.PI*Math.sqrt(q.length))-1e-12 && P<=Math.sqrt(Math.PI/(2*q.length))+1e-12);carryChecks++;
 for(let b=0;b<5;b++){let F=E.map((v,p)=>v+d*(mod((p+3)*(b+1)*(7+p*p),13)-6));let have=new Set(support(F));assert(must.every(k=>have.has(k)));branchTests+=must.length;}
 if([4,6,7,9,12,15,21,30,42,60,84,105,120].includes(d)){
  let principal=metrics(Array.from({length:d},(_,p)=>p)),cs=metrics(E);
  let factP=q.reduce((s,x)=>s*(2+1/x**2)/3,1),factFe=q.reduce((s,x)=>s*metrics(Array.from({length:x},(_,p)=>p)).Fe,1);
  rows.push({d,q,degree:must.length,maxRingDistance:Math.max(...must.map(k=>Math.min(k,d-k))),width:Math.max(...E),principal,crtTotal:cs,crtSeparate:{P:factP,Fe:factFe,herald:1/d}});
 }
}
// Actual Csaszar triangulation: oriented lattice steps.
const delta={1:[1,0],2:[0,1],3:[1,1],4:[-1,-1],5:[0,-1],6:[-1,0]};
let faceChecks=0;
for(let i=0;i<7;i++)for(let f of [[i,mod(i+1,7),mod(i+3,7)],[i,mod(i+2,7),mod(i+3,7)]]){
 let x=0,y=0;for(let k=0;k<3;k++){let [dx,dy]=delta[mod(f[(k+1)%3]-f[k],7)];x+=dx;y+=dy}assert(x===0&&y===0);faceChecks++;
}
let routeChecks=0,reachChecks=0,programRows=[];
for(let d of [3,4,6,7,9,12,14,21,30,42,70])for(let s=-2;s<=2;s++)for(let t=-2;t<=3;t++){
 let g=gcd(gcd(d,7*s),t-2*s),hsize=d/g;let seen=new Set(['0,0']),queue=[[0,0]];
 for(let q=0;q<queue.length;q++){let [v,h]=queue[q];for(let a=1;a<7;a++){let [x,y]=delta[a],w=mod(v+a,7),label=s*x+t*y,dh=label+s*v-s*w;assert(dh%g===0);let h2=mod(h+dh/g,hsize);let offset=mod(s*v+g*h,d),offset2=mod(s*w+g*h2,d);assert.equal(mod(offset+label,d),offset2);
  // Counts positive increments only. Both clock shifts commute with their diagonal momentum energies.
  let ac=Math.max(label,0),bc=Math.max(-label,0);assert.equal(mod(offset+ac-bc,d),offset2);
  routeChecks++;
  let key=w+','+h2;if(!seen.has(key)){seen.add(key);queue.push([w,h2])}
 }}
 assert.equal(queue.length,7*hsize);reachChecks++;
 if(s===1&&t===2)programRows.push({d,closedOffsetSubgroup:hsize,programBits:Math.log2(hsize),fullClockBits:Math.log2(d)});
}
console.log(JSON.stringify({cyclotomicResidueChecks:tests,randomBranchMandatorySupportChecks:branchTests,carryChecks,rows,faceChecks,routeChecks,reachChecks,programRows},null,2));