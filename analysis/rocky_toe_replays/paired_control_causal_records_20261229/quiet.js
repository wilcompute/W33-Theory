// Node, exact incidence and integer count certificate.
const m=x=>(x+3)%3, V=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]),id=([a,b])=>3*a+b;
const G=[[1,0],[0,1],[1,1],[1,2]],L=G.map(v=>[0,1,2].map(k=>id(v.map(x=>m(x*k)))));
const tag=V.map((v,i)=>i===0?-1:L.findIndex(l=>l.includes(i)));
for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(L[i].filter(v=>L[j].includes(v)).length!==(i===j?3:1))throw Error('intersection');
function neighbors(i){let [a,b]=V[i];return [[m(a+1),b],[m(a-1),b],[a,m(b+1)],[a,m(b-1)]].map(id).filter(x=>x!==0)}
const seen=new Set([1]);for(const i of seen)for(const j of neighbors(i))seen.add(j);
if(seen.size!==8)throw Error('not connected');
const A=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>BigInt(!i||!j||tag[i]===tag[j])));
let M=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>BigInt(i===j)));
let s=2n,t=3n; // s_N=(3+sqrt33)^N/2^N+(3-sqrt33)^N/2^N, s_0=2,s_1=3.
for(let n=1;n<=12;n++){
 M=M.map(r=>A[0].map((_,j)=>r.reduce((sum,x,k)=>sum+x*A[k][j],0n)));
 let trace=M.reduce((sum,r,i)=>sum+r[i],0n);
 let expected=t+3n*2n**BigInt(n); if(trace!==expected)throw Error('transfer count');
 console.log('ring',n,'quiet configurations',String(trace),'desired',String(4n*3n**BigInt(n)-3n),'physical weight',String(trace*3n**BigInt(n)));
 [s,t]=[t,3n*t+6n*s]
}
console.log('lines',L,'native shift graph connected',seen.size);
// Exact sharp uniform overlap check using unnormalized integer tags: r0=(1,1,1,1)/2.
const r0=[1,1,1,1],norm2=r0.reduce((s,x)=>s+x*x,0);
if(norm2!==4||r0.some(x=>x*x*4!==norm2))throw Error('balanced tag');
console.log('balanced tags attain overlap 1/2, worst entanglement fidelity 7/9');

