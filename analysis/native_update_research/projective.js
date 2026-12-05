function algebra(){
 const mod=x=>(x%3+3)%3,ok=(v,s)=>{if(!v)throw Error(s)},c=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),e=v=>v.reduce((s,x,i)=>s+mod(x)*3**i,0),sc=(x,a)=>e(c(x).map(v=>v*a)),su=(x,y)=>e(c(x).map((v,i)=>v+c(y)[i])),ca=x=>sc(x,c(x).find(Boolean)),dot=(x,y)=>mod(c(x).reduce((s,v,i)=>s+v*c(y)[i],0));
 let P=[...new Set(Array.from({length:80},(_,i)=>ca(i+1)))].sort((a,b)=>a-b),lm=new Map();
 for(let i=0;i<40;i++)for(let j=i+1;j<40;j++){let a=P[i],b=P[j],u=[a,b,ca(su(a,b)),ca(su(a,sc(b,2)))].sort((a,b)=>a-b);lm.set(u.join(","),u)}
 let L=[...lm.values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]||a[3]-b[3]),N=L.length,all=Array.from({length:N},(_,i)=>i),mask=v=>v.reduce((s,x,i)=>s|(BigInt(x)<<BigInt(i)),0n);
 let A=P.map(p=>mask(L.map(u=>+u.includes(p)))),G=P.map(p=>mask(L.map(u=>+u.every(x=>dot(p,x)===0))));
 function insert(v,B,label=0n){while(v){let i=v.toString(2).length-1;if(B.has(i)){let [w,b]=B.get(i);v^=w;label^=b}else{B.set(i,[v,label]);return true}}return false}
 function reduce(v,B){let z=0n;while(v){let i=v.toString(2).length-1;ok(B.has(i),"span");let [w,b]=B.get(i);v^=w;z^=b}return z}
 function ker(rows){let a=rows.slice(),p=[],r=0;for(let j=0;j<N;j++){let b=1n<<BigInt(j),i=a.findIndex((v,k)=>k>=r&&(v&b));if(i<0)continue;[a[i],a[r]]=[a[r],a[i]];for(let k=0;k<a.length;k++)if(k!==r&&(a[k]&b))a[k]^=a[r];p.push(j);r++}return all.filter(i=>!p.includes(i)).map(i=>p.reduce((v,j,k)=>a[k]>>BigInt(i)&1n?v|(1n<<BigInt(j)):v,1n<<BigInt(i)))}
 let B=new Map(),V=[];G.forEach(v=>insert(v,B));for(let v of ker(A))if(insert(v,B,1n<<BigInt(V.length)))V.push(v);
 let K=V.length;ok(K===52,"logical");const ix=new Map(L.map((u,i)=>[u.join(","),i]));
 let acts=[],perms=[];for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j)acts.push({name:`t${i}${j}`,f:x=>{let v=c(x);v[j]=mod(v[j]+v[i]);return e(v)}});acts.push({name:"diag",f:x=>{let v=c(x);v[0]=mod(2*v[0]);return e(v)}});
 const bit=(v,i)=>Number(v>>BigInt(i)&1n),perm=(v,p)=>{let s=0n;for(let i=0;i<N;i++)if(bit(v,i))s|=1n<<BigInt(p[i]);return s};
 let matrices=acts.map(({name,f})=>{let p=L.map(u=>ix.get(u.map(x=>ca(f(x))).sort((a,b)=>a-b).join(",")));perms.push(p);return {name,cols:V.map(v=>reduce(perm(v,p),B))}});
 // rank equations for endomorphisms commuting with generators, 2704 unknowns.
 let E=new Map(),fixed=new Map(),images=new Map();for(let {cols} of matrices){let rows=Array.from({length:K},(_,i)=>mask(cols.map(v=>bit(v,i))));
 for(let i=0;i<K;i++){let row=rows[i]^(1n<<BigInt(i));insert(row,fixed);insert(cols[i]^(1n<<BigInt(i)),images);
 for(let j=0;j<K;j++){let v=rows[i]<<BigInt(j*K);for(let k=0;k<K;k++)if(bit(cols[j],k))v^=1n<<BigInt(k*K+i);insert(v,E)}}
 }
 let cyclic=[];for(let start of [0,1,2,3,4,5]){let D=new Map(),Q=[1n<<BigInt(start)];insert(Q[0],D);for(let v of Q)for(let {cols} of matrices){let z=0n;for(let i=0;i<K;i++)if(bit(v,i))z^=cols[i];if(insert(z,D))Q.push(z)}cyclic.push(D.size)}
 return {dimension:K,groupOrder:12130560,centralizerDimension:K*K-E.size,commonFixedDimension:K-fixed.size,coinvariantDimension:K-images.size,cyclicSpans:cyclic,generators:matrices.map(({name,cols})=>({name,cols:cols.map(v=>v.toString(16))}))};
}
console.log(JSON.stringify(algebra(),null,2));
