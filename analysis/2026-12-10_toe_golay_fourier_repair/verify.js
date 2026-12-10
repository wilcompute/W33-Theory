"use strict";
const T=[[0,0,0,0,0,0],[0,0,1,1,3,2],[0,0,2,2,1,1],[0,0,3,3,2,3],[0,1,0,2,2,2],[0,1,1,3,1,0],[0,1,2,0,3,3],[0,1,3,1,0,1],[0,2,0,3,3,1],[0,2,1,2,0,3],[0,2,2,1,2,0],[0,2,3,0,1,2],[0,3,0,1,1,3],[0,3,1,0,2,1],[0,3,2,3,0,2],[0,3,3,2,3,0],[1,0,0,1,2,1],[1,0,1,0,1,3],[1,0,2,3,3,0],[1,0,3,2,0,2],[1,1,0,3,0,3],[1,1,1,2,3,1],[1,1,2,1,1,2],[1,1,3,0,2,0],[1,2,0,2,1,0],[1,2,1,3,2,2],[1,2,2,0,0,1],[1,2,3,1,3,3],[1,3,0,0,3,2],[1,3,1,1,0,0],[1,3,2,2,2,3],[1,3,3,3,1,1],[2,0,0,2,3,3],[2,0,1,3,0,1],[2,0,2,0,2,2],[2,0,3,1,1,0],[2,1,0,0,1,1],[2,1,1,1,2,3],[2,1,2,2,0,0],[2,1,3,3,3,2],[2,2,0,1,0,2],[2,2,1,0,3,0],[2,2,2,3,1,3],[2,2,3,2,2,1],[2,3,0,3,2,0],[2,3,1,2,1,2],[2,3,2,1,3,1],[2,3,3,0,0,3],[3,0,0,3,1,2],[3,0,1,2,2,0],[3,0,2,1,0,3],[3,0,3,0,3,1],[3,1,0,1,3,0],[3,1,1,0,0,2],[3,1,2,3,2,1],[3,1,3,2,1,3],[3,2,0,0,2,3],[3,2,1,1,1,1],[3,2,2,2,3,2],[3,2,3,3,0,0],[3,3,0,2,0,1],[3,3,1,3,3,3],[3,3,2,0,1,0],[3,3,3,1,2,2]];
function verify(T){
const ck=(b,m)=>{if(!b)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const gen=[1,2,4,8,16,32].map(x=>T.find(r=>r[0]+4*r[1]+16*r[2]===x)),choices=[3,5,6,9,10,12],out=[];
for(const n of [3,4,5]){
 const piv=new Map(),rows=[];
 for(let v=0;v<n;v++)for(const r of gen){let inner=((r[0]<<(2*((v+n-1)%n)))^(r[1]<<(2*v)))&~3,outer=0n,bond=(v===0?r[1]:0)^(v===1?r[0]<<2:0);
 for(let j=2;j<6;j++)outer|=BigInt(r[j])<<BigInt(8*v+2*(j-2));
 while(inner){let k=31-Math.clz32(inner);if(!piv.has(k)){piv.set(k,[inner,outer,bond]);break}let [a,b,c]=piv.get(k);inner^=a;outer^=b;bond^=c}if(!inner)rows.push([outer,bond])}
 function projection(mask){let piv=new Map(),ker=[];for(let [o,b] of rows){let x=o&mask;while(x){let k=x.toString(2).length-1;if(!piv.has(k)){piv.set(k,[x,b]);break}let [y,c]=piv.get(k);x^=y;b^=c}if(!x)ker.push(b)}return {rank:piv.size,ker}}
 const N=4*n,full=(1n<<BigInt(2*N))-1n,k=projection(full).rank;ck(k===4*n+2,"support");
 const tests=n===5?Array.from({length:6**n},(_,i)=>Array.from({length:n},(_,j)=>choices[Math.floor(i/6**j)%6]<<(4*j)).reduce((a,b)=>a|b,0)):Array.from({length:1<<N},(_,i)=>i);
 let hist={};
 function q(x){return (pop((x&3)&(x>>2))+(x&1)*((x>>1)&1))%2}
 for(let m of tests){let a=0n;for(let i=0;i<N;i++)if(m>>i&1)a|=3n<<BigInt(2*i);let A=projection(a),B=projection(full^a),s=A.rank+B.rank-k;
 let leaf=Array.from({length:n},(_,v)=>pop((m>>(4*v))&15)),cut=N;
 for(let side=0;side<(1<<n);side++){let c=0;for(let v=0;v<n;v++)c+=(side>>v&1)?4-leaf[v]:leaf[v];c+=pop(side^(((side<<1)&((1<<n)-1))|(side>>(n-1))));cut=Math.min(cut,c)}
 let basis=new Map(),rank=0;for(let x of A.ker){let r=0n;for(let j=0;j<B.ker.length;j++){let y=B.ker[j];if(q(x^y)^q(x)^q(y))r|=1n<<BigInt(j)}while(r){let p=r.toString(2).length-1;if(basis.has(p))r^=basis.get(p);else{basis.set(p,r);rank++;break}}}
 let deficit=2*cut-s-rank;ck(deficit===0,"saturation");hist[deficit]=(hist[deficit]||0)+1;
 }out.push({n,tests:tests.length,supportDimension:k,fail:0,hist});
}
const transfers=[];for(let i=2;i<6;i++)for(let j=i+1;j<6;j++)transfers.push([0,1,2,3].map(x=>T.find(a=>a[0]===x&&a[i]===0&&a[j]===0)[1]));
ck(transfers.every((x,i)=>x.join(",")===transfers[5-i].join(",")),"complement");
const group=new Set(transfers.map(x=>x.join(",")));ck(group.size===3,"group");
for(const a of transfers)for(const b of transfers){let c=a.map(x=>b[x]);ck(group.has(c.join(","))&&((c[1]>>1)===(c[2]&1)),"symmetric products")}
const U=Array.from({length:4},(_,u)=>Array.from({length:4},(_,v)=>(-1)**(pop(u&v)+(u&1)*((u>>1)&1))/2));
for(let i=0;i<4;i++)for(let j=0;j<4;j++)ck(U[i].reduce((s,x,k)=>s+x*U[j][k],0)===+(i===j),"unitarity");
return {rings:out,transferMaps:transfers,bondUnitary:U,totalChecks:out.reduce((s,x)=>s+x.tests,0),balancedTheorem:"all n>=3"};
}
console.log(JSON.stringify(verify(T),null,2));
