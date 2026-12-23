'use strict';
function elimination(){
const assert=(x,m)=>{if(!x)throw Error(m||"assert")};
const A=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n));
const neg=a=>a.map(x=>-x), S=(a,b)=>A(a,neg(b)), M=(a,b)=>{let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c};
const sc=(a,k)=>a.map(x=>x*k), pow=(a,n)=>{let r=[1n];for(let i=0;i<n;i++)r=M(r,a);return r};
const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
let R=sc(M(M([0n,1n],[-9954n,5808n]),[-11375n,17424n]),484n*315n*168n);
let D=sc(M([-84n,88n],[-175n,396n]),1225n*3465n*924n);
let g=[...R,...D].reduce(gcd,0n);R=R.map(x=>x/g);D=D.map(x=>x/g);
assert(R.length===4&&D.length===3);
let a=[R[3]],b=[R[2],-D[2]],c=[R[1],-D[1]],d=[R[0],-D[0]];
let disc=A(A(M(pow(b,2),pow(c,2)),sc(M(a,pow(c,3)),-4n)),A(A(sc(M(pow(b,3),d),-4n),sc(M(pow(a,2),pow(d,2)),-27n)),sc(M(M(a,b),M(c,d)),18n)));
let gd=disc.reduce(gcd,0n);disc=disc.map(x=>x/gd);assert(disc.length===5&&disc[4]!==0n);
function modGCD(x,y,p){let mod=t=>(t%p+p)%p,trim=a=>{while(a.length&&!a[a.length-1])a.pop();return a};x=trim(x.map(mod));y=trim(y.map(mod));let inv=t=>{for(let i=1n;i<p;i++)if(t*i%p===1n)return i;throw Error("inv")};
while(y.length){let r=x.slice();while(r.length>=y.length){let k=r.length-y.length,f=mod(r.at(-1)*inv(y.at(-1)));for(let i=0;i<y.length;i++)r[k+i]=mod(r[k+i]-f*y[i]);trim(r)}x=y;y=r}
return x.map(t=>mod(t*inv(x.at(-1))));}
let der=disc.slice(1).map((x,i)=>x*BigInt(i+1));
let tests=[];for(let p of [11n,31n,101n,103n,107n]){if(disc.at(-1)%p===0n) continue;tests.push({p:p.toString(),gcd:modGCD(disc,der,p).map(String),commonRoot:modGCD(R,D,p).map(String)})}
assert(tests.some(t=>t.gcd.length===1&&t.commonRoot.length===1));
return {R:R.map(String),D:D.map(String),discriminant:disc.map(String),tests};
}
const result=elimination();
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],G=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(const p of perms)G.push({phase:[a,b,c],p});
const mul=(g,h)=>({phase:g.phase.map((x,i)=>(x+h.phase[g.p[i]])%3),p:g.p.map(i=>h.p[i])});let id={phase:[0,0,0],p:[0,1,2]},gens=[{phase:[1,0,0],p:[0,1,2]},{phase:[0,1,0],p:[0,1,2]},{phase:[0,0,1],p:[0,1,2]},{phase:[0,0,0],p:[1,0,2]},{phase:[0,0,0],p:[0,2,1]}];let queue=[id],seen=new Set([JSON.stringify(id)]);for(let i=0;i<queue.length;i++)for(const g of gens){let h=mul(queue[i],g),k=JSON.stringify(h);if(!seen.has(k)){seen.add(k);queue.push(h)}}if(queue.length!==162)throw Error('group');let determinantOne=G.filter(g=>g.phase.reduce((a,b)=>a+b,0)%3===0&&[0,3,4].includes(perms.findIndex(p=>JSON.stringify(p)===JSON.stringify(g.p)))).length;
const even=p=>((p[0]>p[1])+(p[0]>p[2])+(p[1]>p[2]))%2===0;determinantOne=G.filter(g=>g.phase.reduce((a,b)=>a+b,0)%3===0&&even(g.p)).length;const cyclic=G.filter(g=>even(g.p)).length;if(determinantOne!==27||cyclic!==81)throw Error('subgroup');
let rootsControl=[];const prior=[[-16.00534517176819,-23.128998685215127],[.7751839819103763,5.925835852130379],[1.9374161196923616,.9856150842779966]];
for(const[m,n] of prior){const p=m/n, evalP=a=>a.reduce((s,x,i)=>s+Number(x)*p**i,0);let rr=evalP(result.R),dd=evalP(result.D);if(Math.abs(rr-8*dd)>1e-5)throw Error('old orbit');rootsControl.push({p,residual:rr-8*dd})}
console.log(JSON.stringify({elimination:result,rootsControl,groupOrder:queue.length,determinantOne,cyclic},null,2));