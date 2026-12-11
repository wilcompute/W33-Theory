const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_radical_gauge_optics/radical_incidence_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mul=(a,b)=>{let z=(b&1?a:0)^(b&2?a<<1:0);return z&4?z^7:z},sq=x=>mul(x,x),N=d[0].radicals.map(b=>b.map(x=>R(18).map(i=>Number(BigInt("0x"+x)>>BigInt(2*i)&3n)))),low=R(324).reduce((s,i)=>s|1n<<BigInt(2*i),0n),times=(x,a)=>{let l=x&low,h=(x>>1n)&low,z=h|((l^h)<<1n);return a===1?x:a===2?z:a===3?z^x:0n},P=new Map();function insert(x){while(x){let k=(x.toString(2).length-1)>>1,a=Number(x>>BigInt(2*k)&3n);if(P.has(k))x^=times(P.get(k),a);else{P.set(k,times(x,sq(a)));return}}}
let profile=[],checks=0;for(let [i,B] of N.entries()){let A=B.map(v=>v.slice()),p=[],r=0;for(let j of R(18)){let k=A.findIndex((v,k)=>k>=r&&v[j]);if(k<0)continue;[A[r],A[k]]=[A[k],A[r]];A[r]=A[r].map(x=>mul(x,sq(A[r][j])));for(let k of R(4))if(k!==r){let z=A[k][j];A[k]=A[k].map((x,l)=>x^mul(z,A[r][l]))}p.push(j);r++}ck(r===4,"rank");let F=R(18).filter(j=>!p.includes(j)).map(j=>R(18).map(k=>k===j?1:p.includes(k)?A[p.indexOf(k)][j]:0));
for(let v of B)for(let w of F){let x=0n;for(let j of R(18))for(let k of R(18))if(v[j]&&w[k])x|=BigInt(mul(v[j],w[k]))<<BigInt(2*(18*j+k));ck(R(18).reduce((s,j)=>s^mul(v[j],w[j]),0)===0,"identity");insert(x);checks++}
if(i<20||i===170)profile.push([i+1,P.size]);}
ck(P.size<=323,"scalars");return {constraints:checks,rank:P.size,endomorphismDimension:324-P.size,rankProfile:profile,allPreservingEndomorphismsAreScalars:P.size===323,globalF16ScalarActionPossible:P.size!==323};
}
console.log(JSON.stringify(verify(paths.map(p=>JSON.parse(fs.readFileSync(path.join(__dirname,'../..',p),'utf8')))),null,2));
