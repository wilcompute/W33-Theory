function experiment(){
 const ok=(v,m)=>{if(!v)throw Error(m)},mod=(x,p=3)=>((x%p)+p)%p;
 const coord=x=>Array.from({length:4},(_,i)=>Math.floor(x/3**i)%3),enc=v=>v.reduce((s,x,i)=>s+mod(x)*3**i,0);
 const sc=(x,a)=>enc(coord(x).map(v=>v*a)),sum=(x,y)=>enc(coord(x).map((v,i)=>v+coord(y)[i])),canon=x=>sc(x,coord(x).find(Boolean)),dot=(x,y)=>mod(coord(x).reduce((s,v,i)=>s+v*coord(y)[i],0));
 const P=[...new Set(Array.from({length:80},(_,i)=>canon(i+1)))].sort((a,b)=>a-b),L0=new Map();
 for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let a=P[i],b=P[j],u=[a,b,canon(sum(a,b)),canon(sum(a,sc(b,2)))].sort((a,b)=>a-b);L0.set(u.join(","),u)}
 const L=[...L0.values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2]||a[3]-b[3]),N=L.length;
 const A=P.map(p=>L.map(u=>+u.includes(p))),G=P.map(p=>L.map(u=>+u.every(x=>dot(p,x)===0)));
 const mask=v=>v.reduce((s,x,i)=>s|(BigInt(x)<<BigInt(i)),0n),pop=v=>{let c=0;while(v){v&=v-1n;c++}return c};
 function basis(rows){let B=new Map();for(let v of rows){while(v){let j=v.toString(2).length-1;if(B.has(j))v^=B.get(j);else{B.set(j,v);break}}}return B}
 function reduce(v,B){while(v){let j=v.toString(2).length-1;if(!B.has(j))break;v^=B.get(j)}return v}
 const rA=basis(A.map(mask)),rG=basis(G.map(mask));
 ok(N===130&&rA.size===39&&rG.size===39&&A.every(a=>G.every(g=>pop(mask(a)&mask(g))%2===0)),"CSS");
 let quad=L.map(u=>+u.every(x=>{let [a,b,c,d]=coord(x);return mod(a*c+b*d)===0})),w=mask(quad);
 const syn=(v,H)=>H.map(r=>pop(v&mask(r))%2);
 ok(pop(w)===8&&!syn(w,A).some(Boolean)&&reduce(w,rG)!==0n,"quadric logical");
 const dual=L.map(u=>L.findIndex(v=>v.every(x=>u.every(y=>dot(x,y)===0))));
 ok(new Set(dual).size===130&&dual.every((j,i)=>dual[j]===i),"polarity");
 const planeRelation=G.every((g,j)=>g.every((v,i)=>v===(1^P.reduce((s,p,k)=>s^(dot(P[j],p)===0?A[k][i]:0),0))));
 ok(planeRelation,"plane relation");
 const joined=basis([...A,...G].map(mask)).size;
 // Independent exact search for all cycles of weight <=6 through fixed line.
 // Complete branching: choose an odd point with fewest candidate extensions; all completions must cover it.
 const columns=L.map(u=>mask(P.map(p=>+u.includes(p)))),through=P.map(p=>L.flatMap((u,i)=>u.includes(p)?[i]:[]));
 let visited=0,solutions=new Set(),cache=new Set();
 function dfs(s,u,rem){visited++;if(!s){if(pop(u)<=6)solutions.add(u.toString());return}if(rem===0||pop(s)>4*rem)return;
  let key=u.toString();if(cache.has(key))return;cache.add(key);
  // A future line can meet at most 4 odd points; use max syndrome improvement.
  let max=0,chosen=null;for(let i=0;i<40;i++)if(s&(1n<<BigInt(i))){let list=through[i].filter(j=>!(u&(1n<<BigInt(j))));if(!chosen||list.length<chosen.length)chosen=list}
  for(let j=0;j<N;j++)if(!(u&(1n<<BigInt(j))))max=Math.max(max,pop(s&columns[j]));
  if(max<2&&pop(s)>0&&rem===1)return;
  for(let j of chosen)dfs(s^columns[j],u|(1n<<BigInt(j)),rem-1)
 }
 dfs(columns[0],1n,5);ok(solutions.size===0,"short cycles");
 const step=x=>{let t=Math.floor(x/27),y=x%27;return enc([-2*t,y%3-t,Math.floor(y/3)%3,Math.floor(y/9)%3])};
 let U=[1,3,canon(sum(1,3)),canon(sum(1,sc(3,2)))].sort((a,b)=>a-b),T=[];
 for(let i=0;i<40;i++){let j=L.findIndex(v=>v.join(",")===U.join(","));ok(j>=0&&!T.includes(j),"orbit");T.push(j);U=U.map(x=>canon(step(x))).sort((a,b)=>a-b)}
 function kernel(H){let a=H.map(v=>T.map(i=>v[i])),r=0,p=[];for(let j=0;j<40&&r<a.length;j++){let i=a.findIndex((v,k)=>k>=r&&v[j]);if(i<0)continue;[a[i],a[r]]=[a[r],a[i]];for(let k=0;k<a.length;k++)if(k!==r&&a[k][j])a[k]=a[k].map((x,i)=>x^a[r][i]);p.push(j);r++}
  return Array.from({length:40},(_,i)=>i).filter(i=>!p.includes(i)).map(i=>{let v=Array(40).fill(0);v[i]=1;p.forEach((j,k)=>v[j]=a[k][i]);return mask(v)})}
 const Z=kernel(A),X=kernel(G),enumerate=B=>Array.from({length:2**B.length},(_,i)=>B.reduce((s,b,j)=>i>>j&1?s^b:s,0n));
 const zs=enumerate(Z),xs=enumerate(X),embed=v=>T.reduce((s,t,i)=>v&(1n<<BigInt(i))?s|(1n<<BigInt(t)):s,0n);
 const hist=arr=>arr.reduce((s,v)=>(s[pop(v)]=(s[pop(v)]||0)+1,s),{});
 ok(zs.every(v=>!v||reduce(embed(v),rG))&&xs.every(v=>!v||reduce(embed(v),rA)),"orbit no stabilizers");
 const pair=Z.map(z=>X.map(x=>pop(z&x)%2)),pairRank=basis(pair.map(mask)).size;
 const rot=v=>((v<<1n)&((1n<<40n)-1n))|(v>>39n);
 ok(zs.every(v=>zs.includes(rot(v)))&&xs.every(v=>xs.includes(rot(v))),"cyclic");
 const period=v=>{if(!v)return 1;let w=rot(v),p=1;while(w!==v){w=rot(w);p++}return p};
 const minZ=zs.filter(Boolean).reduce((a,b)=>pop(a)<pop(b)?a:b);
 const graph=Array.from({length:40},(_,i)=>Array.from({length:40},(_,j)=>i!==j&&L[T[i]].some(x=>L[T[j]].includes(x))));
 const distances=graph.map((r,i)=>{let d=Array(40).fill(99),q=[i];d[i]=0;for(let j of q)for(let k=0;k<40;k++)if(graph[j][k]&&d[k]===99){d[k]=d[j]+1;q.push(k)}return d});
 const supp=v=>Array.from({length:40},(_,i)=>i).filter(i=>v&(1n<<BigInt(i)));
 const diameter=v=>Math.max(0,...supp(v).flatMap(i=>supp(v).map(j=>distances[i][j])));
 let ballRanks=[];for(let rad=0;rad<=Math.max(...distances[0]);rad++){let ball=mask(distances[0].map(x=>+(x<=rad)));ballRanks.push([rad,pop(ball),zs.filter(v=>(v&ball)===v).length,xs.filter(v=>(v&ball)===v).length])}
 return {N,K:N-rA.size-rG.size,ranks:[rA.size,rG.size],combinedRank:joined,intersectionRank:rA.size+rG.size-joined,planeRelation,quadricSupport:L.flatMap((u,i)=>quad[i]?[{index:i,points:u}]:[]),distance:8,independentShortSearch:{visited,uniqueStates:cache.size,cycles:solutions.size},orbit:{indices:T,Zbasis:Z.map(supp),Xbasis:X.map(supp),Zweight:hist(zs),Xweight:hist(xs),pair,pairRank,Zperiods:hist(zs.map(v=>BigInt((1n<<BigInt(period(v)))-1n))),Xperiods:hist(xs.map(v=>BigInt((1n<<BigInt(period(v)))-1n))),minZ:supp(minZ),minDiameter:Math.min(...zs.filter(Boolean).map(diameter)),graphDiameter:Math.max(...distances[0]),ballRanks}};
}
console.log(JSON.stringify(experiment(),null,2));
