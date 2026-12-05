function extras(){
 const mod=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)};
 const co=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),enc=v=>v.reduce((s,x,i)=>s+mod(x)*3**i,0),sc=(x,a)=>enc(co(x).map(v=>v*a)),sum=(x,y)=>enc(co(x).map((v,i)=>v+co(y)[i])),can=x=>sc(x,co(x).find(Boolean)),dot=(x,y)=>mod(co(x).reduce((s,v,i)=>s+v*co(y)[i],0));
 const P=[...new Set(Array.from({length:80},(_,i)=>can(i+1)))].sort((a,b)=>a-b),lm=new Map();for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let a=P[i],b=P[j],u=[a,b,can(sum(a,b)),can(sum(a,sc(b,2)))].sort((a,b)=>a-b);lm.set(u.join(","),u)}
 const L=[...lm.values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]||a[3]-b[3]),N=L.length;
 const mask=v=>v.reduce((s,x,i)=>s|(BigInt(x)<<BigInt(i)),0n),wt=v=>{let n=0;while(v){v&=v-1n;n++}return n},inner=(a,b)=>wt(a&b)%2;
 const A=P.map(p=>mask(L.map(u=>+u.includes(p)))),G=P.map(p=>mask(L.map(u=>+u.every(x=>dot(p,x)===0))));
 function basis(rows){let B=new Map();for(let v of rows){while(v){let i=v.toString(2).length-1;if(B.has(i))v^=B.get(i);else{B.set(i,v);break}}}return B}
 function red(v,B){while(v){let i=v.toString(2).length-1;if(!B.has(i))return v;v^=B.get(i)}return v}
 let E=basis(A.slice(1).map(a=>a^A[0])),F=basis(G.slice(1).map(g=>g^G[0]));
 ok(E.size===38&&F.size===38&&[...E.values()].every(v=>!red(v,F)),"common even");
 ok([...E.values()].every(v=>wt(v)%4===0)&&[...E.values()].every(v=>[...E.values()].every(w=>!inner(v,w))),"doubly even");
 let a=A[0],g=G[0],ones=(1n<<130n)-1n;ok(inner(a,a)===1&&inner(g,g)===1&&!inner(a,g)&&!red(a^g^ones,E),"gauge qubits");
 function kernel(rows){let M=rows.slice(),p=[],r=0;for(let j=0;j<N;j++){let b=1n<<BigInt(j),i=M.findIndex((v,k)=>k>=r&&!!(v&b));if(i<0)continue;[M[r],M[i]]=[M[i],M[r]];for(let k=0;k<M.length;k++)if(k!==r&&M[k]&b)M[k]^=M[r];p.push(j);r++}
  return Array.from({length:N},(_,i)=>i).filter(i=>!p.includes(i)).map(i=>p.reduce((v,j,k)=>M[k]&(1n<<BigInt(i))?v|(1n<<BigInt(j)):v,1n<<BigInt(i)))}
 let K=kernel([...E.values(),a,g]),base=new Map(E),V=[];for(let v of K){let r=red(v,base);if(r){base.set(r.toString(2).length-1,r);V.push(v)}}
 ok(V.length===52&&V.every(v=>wt(v)%2===0&&!inner(v,a)&&!inner(v,g)),"logical complement");
 let pairs=[];while(V.length){let v=V.shift(),i=V.findIndex(w=>inner(v,w));ok(i>=0,"nondegenerate");let [w]=V.splice(i,1);V=V.map(x=>x^(inner(x,w)?v:0n)^(inner(x,v)?w:0n));pairs.push([v,w])}
 ok(pairs.length===26&&pairs.flat().every((v,i)=>pairs.flat().every((w,j)=>inner(v,w)===+(j===(i^1)))),"hyperbolic");
 const support=v=>Array.from({length:N},(_,i)=>i).filter(i=>v&(1n<<BigInt(i)));
 // Symplectic W33 region: all lines isotropic for fixed nonsingular form.
 let W=L.flatMap((u,i)=>{let x=co(u[0]),y=co(u[1]);return mod(x[0]*y[2]+x[1]*y[3]-x[2]*y[0]-x[3]*y[1])===0?[i]:[]});
 let WM=W.reduce((s,i)=>s|(1n<<BigInt(i)),0n),RM=ones^WM,rank=v=>basis(v).size;
 let localZ=W.length-rank(A.map(v=>v&WM))-rank(G)+rank(G.map(v=>v&RM)),localX=W.length-rank(G.map(v=>v&WM))-rank(A)+rank(A.map(v=>v&RM));
 let z=kernel([...A,...L.flatMap((_,i)=>WM&(1n<<BigInt(i))?[]:[1n<<BigInt(i)])]),x=kernel([...G,...L.flatMap((_,i)=>WM&(1n<<BigInt(i))?[]:[1n<<BigInt(i)])]);
 let r=rank(z.map(v=>mask(x.map(w=>inner(v,w)))));
 // Exact graph tree counts via Bareiss.
 const step=x=>{let t=Math.floor(x/27),y=x%27;return enc([-2*t,y%3-t,Math.floor(y/3)%3,Math.floor(y/9)%3])};
 let remain=new Set(lm.keys()),trees=[],offsets=[];while(remain.size){let k=remain.values().next().value,u=lm.get(k),O=[];while(remain.has(u.join(","))){remain.delete(u.join(","));O.push(u);u=u.map(x=>can(step(x))).sort((a,b)=>a-b)}
  if(O.length!==40)continue;
  let d=O.flatMap((u,i)=>i&&u.some(x=>O[0].includes(x))?[i]:[]);offsets.push(d);
  let M=Array.from({length:39},(_,i)=>Array.from({length:39},(_,j)=>BigInt(i===j?d.length:d.includes((j-i+40)%40)?-1:0)));
  let prev=1n;for(let k=0;k<38;k++){let p=M[k][k];ok(p!==0n,"pivot");for(let i=k+1;i<39;i++)for(let j=k+1;j<39;j++){let v=M[i][j]*p-M[i][k]*M[k][j];ok(v%prev===0n,"exact division");M[i][j]=v/prev}prev=p}
  trees.push(M[38][38].toString())
 }
 let iso=[];for(let i=0;i<offsets.length;i++)for(let j=i+1;j<offsets.length;j++){let mult=Array.from({length:40},(_,i)=>i).filter(k=>offsets[i].every(v=>offsets[j].includes(v*k%40)));iso.push([i,j,mult])}
 return {commonCode:{rank:E.size,encoded:54,doublyEven:true,gaugeA:support(a),gaugeG:support(g),logicalPairs:pairs.map(p=>p.map(support)),logicalGramRank:52,phaseCZPairs:26},W33Region:{coordinates:W.length,supported:[localZ,localX],pairRank:r,restrictedKernelDims:[z.length,x.length]},orbitSelection:{treeCounts:trees,multiplierIsomorphisms:iso}};
}
console.log(JSON.stringify(extras(),null,2));
