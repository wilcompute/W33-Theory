function scaling(){
 const ok=(x,s)=>{if(!x)throw Error(s)},mod=(x,p)=>((x%p)+p)%p;
 function orbit(q,n){
  let m=n/2,F=q**n,N=(F-1)/(q-1),Q=q**(n-1),poly,seq;
  for(let c=1;c<F;c++){if(c%q===0)continue;let ds=Array.from({length:n},(_,i)=>Math.floor(c/q**i)%q);
   const step=x=>{let t=Math.floor(x/Q),y=x%Q;if(!t)return q*y;let z=0;for(let i=0;i<n;i++)z+=mod((i?Math.floor(y/q**(i-1))%q:0)-t*ds[i],q)*q**i;return z}
   let a=[1],x=step(1);while(x!==1&&x!==0&&a.length<F-1){a.push(x);x=step(x)}if(a.length===F-1&&x===1){poly=c;seq=a;break}}
  ok(seq,"primitive");let log=new Int32Array(F);seq.forEach((x,i)=>log[x]=i);
  let U=new Set(Array.from({length:q**m-1},(_,i)=>log[i+1]%N));
  let intersections=new Map();for(let h=1;h<N;h++){let inter=[...U].filter(a=>U.has(mod(a-h,N))).sort((a,b)=>a-b);if(inter.length===(q**(m-1)-1)/(q-1)){let k=inter.join(",");intersections.set(k,(intersections.get(k)||0)+1)}}
  let W=[];for(let x=1;x<q**m;x++)if(Math.floor(x/q)%q===0)W.push(log[x]%N);
  W=[...new Set(W)];let count=0;for(let h=0;h<N;h++)if(W.every(a=>U.has(mod(a-h,N))))count++;
  ok(intersections.size===q+1&&[...intersections.values()].every(x=>x===q),"shared checks");ok(count===(m>=3?1:q+1),"private check");
  // Trace-dual pairing: compute sum Frobenius powers via digitwise addition.
  const add=(a,b)=>{let c=0;for(let k=0;k<n;k++)c+=((Math.floor(a/q**k)+Math.floor(b/q**k))%q)*q**k;return c};
  const mul=(a,b)=>a&&b?seq[(log[a]+log[b])%(F-1)]:0;
  const trace=a=>{let b=a,s=0;for(let j=0;j<n;j++){s=add(s,b);b=b?seq[log[b]*q%(F-1)]:0}return s};
  let fprime=0;for(let j=1;j<=n;j++){let c=j===n?1:Math.floor(poly/q**j)%q;fprime=add(fprime,mul((j*c)%q,seq[j-1]))}
  let inv=seq[mod(-log[fprime],F-1)];ok(fprime!==0&&Array.from({length:m},(_,i)=>i).every(i=>Array.from({length:m},(_,j)=>j).every(j=>trace(mul(inv,seq[i+j]))===0)),"dual");
  // Exact Gaussian counts via product.
  let num=1n,den=1n;for(let i=0;i<m;i++){num*=BigInt(q)**BigInt(n-i)-1n;den*=BigInt(q)**BigInt(m-i)-1n}let total=num/den;
  return {q,n,N,poly,sharedChecks:intersections.size,otherOrbitsPerSharedCheck:q,privateChecksPerCoordinate:(q**m-1)/(q-1)-(q+1),witnessContainingOrbits:count,traceDualMultiplier:log[inv]%N,ambientCoordinates:total.toString(),orbitFraction:N/Number(total)};
 }
 let out=[];for(let q of [2,3,5])for(let n of (q===5?[4,6]:[4,6,8]))out.push(orbit(q,n));
 // Transfer matrix singular-value residual bound for domain wall Hamiltonian at origin.
 const wall=[];for(let L of [4,8,12,16,24,32]){
  // Q = bI - shift lower; left/right approximate zero singular vectors.
  const b=.5,norm=Math.sqrt((1-b**(2*L))/(1-b*b)),v=Array.from({length:L},(_,i)=>b**(L-1-i)/norm),w=v.slice().reverse();
  const Qv=v.map((x,i)=>b*x-(i?v[i-1]:0)),QTw=w.map((x,i)=>b*x-(i<L-1?w[i+1]:0));
  let residual=Math.hypot(...Qv),overlap=Qv.reduce((s,x,i)=>s+x*w[i],0);ok(Math.abs(residual-b**L/norm)<1e-13,"wall");
  wall.push({L,residual,mirrorMixing:overlap,oppositeWallProbability:b**(2*(L-1))/norm**2});
 }
 // Matched local gate measurement, exhaustive single-Pauli fault injection.
 const n=13;let ops=[{type:"H",q:[0]}];
 for(let i=1;i<n;i++)ops.push({type:"C",q:[0,i]});
 for(let i=0;i<n-1;i++){let a=n+i;ops.push({type:"P",q:[a]},{type:"C",q:[i,a]},{type:"C",q:[i+1,a]},{type:"Z",q:[a]})}
 for(let i=0;i<n;i++)ops.push({type:"C",q:[i,2*n+i]});
 for(let i=0;i<n;i++)ops.push({type:"X",q:[i]});
 let count=0,reject=0,accept=0,maxWeight=0,hist={};
 const xbit=p=>p&1,zbit=p=>p>>1;
 // Pauli error propagation, parity checks against ideal cat eigenvalues.
 for(let loc=-n;loc<ops.length;loc++){
  const op=loc<0?{type:"P",q:[loc+n]}:ops[loc],paulis=op.q.length===2?15:3;
  for(let p=1;p<=paulis;p++){count++;let x=Array(3*n).fill(0),z=x.slice(),flag=0,bit=0;
   function inject(q,a){x[q]^=xbit(a);z[q]^=zbit(a)}
   if(loc<0)inject(op.q[0],p);
   for(let j=0;j<ops.length;j++){let {type,q}=ops[j],a=q[0],b=q[1];
    if(type==="H")[x[a],z[a]]=[z[a],x[a]];
    if(type==="C"){x[b]^=x[a];z[a]^=z[b]}
    if(type==="P"){x[a]=0;z[a]=0}
    if(loc===j){inject(a,p&3);if(q.length===2)inject(b,p>>2)}
    if(type==="Z")flag|=x[a];if(type==="X")bit^=z[a];
   }
   if(flag){reject++;continue}accept++;
   let X=x.slice(2*n),Z=z.slice(2*n),weight=Math.min(X.reduce((s,v,i)=>s+ +(v||Z[i]),0),X.reduce((s,v,i)=>s+ +(!v||Z[i]),0));
   maxWeight=Math.max(maxWeight,weight);hist[`${weight},${bit}`]=(hist[`${weight},${bit}`]||0)+1;
  }
 }
 ok(maxWeight<=1,"single fault cat");
 return {orbits:out,domainWall:wall,cat:{locations:ops.length+n,pauliFaults:count,reject,accept,maxDataWeightModuloMeasuredX:maxWeight,histogram:hist}};
}
console.log(JSON.stringify(scaling(),null,2));
