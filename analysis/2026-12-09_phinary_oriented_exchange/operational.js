"use strict";
function operational(){
 const ck=(v,m)=>{if(!v)throw Error(m)},phi=(1+Math.sqrt(5))/2, mod=(x,p)=>(x%p+p)%p;
 // Modular syndromes for phinary weight vector (1,0), multiplication by phi.
 const mods=[];for(let p of [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101]){
  let v=[1,0],seen=new Set(),n=0;while(true){let k=v.join(","),neg=v.map(x=>mod(-x,p)).join(","),key=k<neg?k:neg;if(seen.has(key))break;ck(v.some(x=>x),"nonzero");seen.add(key);n++;v=[v[1],mod(v[0]+v[1],p)];}
  mods.push({p,distinctUnsignedPositions:n,syndromePairSpace:p*p});
 }
 const code=[];for(let L=3;L<=16;L++){
  let N=1<<L,a=new Int32Array(N),b=new Int32Array(N),pow=[[1,0]];for(let i=1;i<L;i++)pow.push([pow[i-1][1],pow[i-1][0]+pow[i-1][1]]);
  let fibers=new Map();for(let s=0;s<N;s++){if(s){let j=31-Math.clz32(s&-s);a[s]=a[s^(1<<j)]+pow[j][0];b[s]=b[s^(1<<j)]+pow[j][1];}let key=a[s]+","+b[s];if(!fibers.has(key))fibers.set(key,[]);fibers.get(key).push(s);}
  let best=[...fibers.values()].reduce((x,y)=>x.length>=y.length?x:y),syndrome=new Map(),min=Infinity;
  for(let s of best)for(let i=-1;i<L;i++){
   let t=i<0?s:s^(1<<i),key=t;ck(!syndrome.has(key),"orthogonal X error sectors");syndrome.set(key,[s,i]);if(i>=0){let da=a[t]-a[s],db=b[t]-b[s],sign=s>>i&1?-1:1;ck(da===sign*pow[i][0]&&db===sign*pow[i][1],"error charge");}
  }
  for(let i=0;i<best.length;i++)for(let j=i+1;j<best.length;j++){let x=best[i]^best[j],n=0;while(x){x&=x-1;n++;}min=Math.min(min,n);}
  ck(min===3,"distance3");
  const varying=Array.from({length:L},(_,i)=>new Set(best.map(s=>(s>>i)&1)).size).filter(x=>x===2).length;
  code.push({L,largestTestedFiber:best.length,bitFlipDistance:min,orthogonalErrorWords:syndrome.size,varyingBits:varying,logicalBits:Math.log2(best.length),exampleWords:L===3?best.map(x=>x.toString(2).padStart(L,"0")):undefined});
 }
 // Edge-block spectral triple: phases drop out of commutator norm. Test weighted metric
 // from two distinct paths around a 4-cycle, with rational real vertex observables.
 const edges=[[0,1,1],[1,2,phi],[2,3,phi**2],[3,0,phi**3]];
 const dist=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?0:Infinity));for(let [a,b,l] of edges)dist[a][b]=dist[b][a]=l;
 for(let k=0;k<4;k++)for(let i=0;i<4;i++)for(let j=0;j<4;j++)dist[i][j]=Math.min(dist[i][j],dist[i][k]+dist[k][j]);
 let witnesses=0,res=0;for(let root=0;root<4;root++){let f=dist[root];for(let [a,b,l] of edges)for(let t of [0,.2,.7,1.5,Math.PI]){let x=(f[b]-f[a])/l,n=Math.hypot(x*Math.cos(t),x*Math.sin(t));ck(n<=1+1e-12,"Lipschitz");res=Math.max(res,Math.abs(n-Math.abs(x)));witnesses++;}}
 // Weighted adjacency cycle, magnetic loop phase affects trace(A^4), despite identical metric.
 const product=edges.reduce((p,e)=>p/e[2],1),phaseRows=[];
 const z=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
 const mm=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,v,k)=>z(s,mul(v,B[k][j])),[0,0])));
 let zero=null;for(let t of [0,.2,.7,1.5,Math.PI]){
  let A=Array.from({length:4},()=>Array.from({length:4},()=>[0,0]));for(let i=0;i<edges.length;i++){let [a,b,l]=edges[i],p=i===3?t:0;A[a][b]=[Math.cos(p)/l,Math.sin(p)/l];A[b][a]=[Math.cos(p)/l,-Math.sin(p)/l];}
  let A2=mm(A,A),A4=mm(A2,A2),tr=A4.reduce((s,r,i)=>s+r[i][0],0);if(zero===null)zero=tr;ck(Math.abs(tr-zero-8*product*(Math.cos(t)-1))<1e-12,"magnetic moment");phaseRows.push({phase:t,trace4:tr});
 }
 // Two reset channels L_a = [[0,0],[a,-I]] in affine Bloch representation.
 const mult=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,x,k)=>s+x*B[k][j],0))),sub=(A,B)=>A.map((r,i)=>r.map((x,j)=>x-B[i][j])),comm=(A,B)=>sub(mult(A,B),mult(B,A));
 const reset=a=>[[0,0,0,0],[0,-1,0,0],[0,0,-1,0],[a,0,0,-1]],bracket=comm(reset(1),reset(-1));
 ck(JSON.stringify(bracket)==="[[0,0,0,0],[0,0,0,0],[0,0,0,0],[2,0,0,0]]","reset bracket");
 const nonPositive=[];for(let t of [.001,.01,.1])nonPositive.push({t,blochZAfterFormalPositiveBracket:1+2*t,minimumEigenvalue:-t,orderDifference:(1-Math.exp(-t))**2*2});
 // Local swap exchanges: [S_i,S_(i+1)] gives triple orientation. Nested commutator gives 4-site terms.
 const perms=new Map(),id=[0,1,2,3,4],swap=i=>id.map((a,j)=>j===i?i+1:j===i+1?i:a);
 const mulP=(a,b)=>b.map(x=>a[x]),key=p=>p.join(""),single=p=>new Map([[key(p),1]]),add=(m,k,v)=>{let t=(m.get(k)||0)+v;if(t)m.set(k,t);else m.delete(k)};
 const mulG=(A,B)=>{let C=new Map();for(let [a,x] of A)for(let [b,y] of B)add(C,key(mulP(a.split("").map(Number),b.split("").map(Number))),x*y);return C};
 const commG=(A,B)=>{let C=mulG(A,B);for(let [k,v] of mulG(B,A))add(C,k,-v);return C};
 const S=Array.from({length:4},(_,i)=>single(swap(i))),D=commG(S[0],S[1]),nest=commG(S[2],D);
 ck(D.size===2&&nest.size===4&&[...nest.keys()].every(p=>p.slice(0,4).split("").every((x,i)=>Number(x)!==i)),"range growth");
 // Exact blocking of a hard-core transfer T_z with arbitrary fugacity z.
 const rg=[];for(let z0 of [.25,1,2,4,16]){
  const a=(1+Math.sqrt(1+4*z0))/2,b=1-a,r=b/a;let blocks=[];for(let n of [1,2,3,4,8])blocks.push({n,ratio:r**n,sign:Math.sign(r**n)});
  rg.push({fugacity:z0,lambdaPlus:a,lambdaMinus:b,ratio:r,blocks});
 }
 // At z=1, max entropy (Parry) transition: 0=empty; P00=1/phi, P01=1/phi^2; P10=1.
 let P=[[1/phi,1/phi**2],[1,0]],P2=mult(P,P);ck(Math.abs(P2[1][1]-1/phi**2)<1e-12,"blocked 11 restored");
 return {modular:mods,bitFlipCode:code,spectral:{dist,phaseWitnesses:witnesses,residual:res,phaseRows},channels:{bracket,nonPositive,swapBracket:[...D],nestedSwap:[...nest]},RG:{rows:rg,parry:P,blocked:P2,blocked11:P2[1][1]}};
}
console.log(JSON.stringify(operational(),null,2));
