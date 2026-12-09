function fusion(){
 const ck=(x,m)=>{if(!x)throw Error(m)},p=101,phi=23,mod=x=>(x%p+p)%p,inv=x=>{x=mod(x);for(let i=1;i<p;i++)if(i*x%p===1)return i;throw Error("zero")};ck(mod(phi*phi-phi-1)===0,"golden root");
 const results=[];
 for(let n=2;n<=8;n++){
 let paths=[[1]];for(let i=0;i<n;i++)paths=paths.flatMap(a=>a.at(-1)?[[...a,0]]:[[...a,0],[...a,1]]); // 1 vacuum,0 tau
 let D=paths.length,idx=new Map(paths.map((a,i)=>[a.join(""),i])),pairs=[],pidx=new Map(),end=paths.map(a=>a.at(-1));
 for(let i=0;i<D;i++)for(let j=0;j<D;j++)if(end[i]===end[j]){pidx.set(i*D+j,pairs.length);pairs.push([i,j]);}
 const mu=[phi,1],G=[];
 for(let i=1;i<n;i++){let col=paths.map((a,j)=>{if(a[i-1]!==a[i+1])return [];let z=a[i-1],b=a[i],out=[];for(let c of z?[0]:[0,1]){let q=a.slice();q[i]=c;out.push([idx.get(q.join("")),mod(mu[b]*inv(mod(phi*mu[z])))]);}return out;});G.push(col);}
 const len=pairs.length,identity=new Uint8Array(len);for(let i=0;i<D;i++)identity[pidx.get(i*D+i)]=1;
 const piv=new Map(),basis=[],insert=v=>{for(let j=0;j<len;j++)if(v[j]){let b=piv.get(j);if(b){let a=v[j];for(let k=j;k<len;k++)v[k]=mod(v[k]-a*b[k]);}else{let a=inv(v[j]);for(let k=j;k<len;k++)v[k]=v[k]*a%p;piv.set(j,v);basis.push(v);return true;}}return false;};
 insert(identity);for(let j=0;j<basis.length&&basis.length<len;j++)for(let g of G){let v=new Uint8Array(len),a=basis[j];for(let k=0;k<len;k++)if(a[k]){let [i,l]=pairs[k];for(let [r,c] of g[i]){let h=pidx.get(r*D+l);v[h]=mod(v[h]+a[k]*c);}}insert(v);}
 ck(basis.length===len,"full block algebra "+n);
 results.push({n,pathDimension:D,sectorDims:[end.filter(x=>x===1).length,end.filter(x=>x===0).length],algebraDimension:len,rankMod101:basis.length});
 }
 // Actual constrained block with outer tau labels and one internal bit: all local M2 vs TL span{I,P}.
 const f=(1+Math.sqrt(5))/2,a=1/f**2;return {results,localCounterexample:{physicalBlockAlgebraDimension:4,fusionTwoAnyonAlgebraDimension:2,commutatorOffDiagonal:Math.sqrt(a*(1-a))}};
}
function holonomy(){
 const ck=(x,m)=>{if(!x)throw Error(m)},mul=(a,b)=>[a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]],inv=a=>[a[0],-a[1],-a[2],-a[3]],trace=a=>2*a[0],unit=[1,0,0,0],prod=xs=>xs.reduce(mul,unit),norm=a=>Math.hypot(...a),diff=(a,b)=>norm(a.map((x,i)=>x-b[i]));
 const t=[.3,.7,1.1],A=t.map((x,i)=>[Math.cos(x),...Array.from({length:3},(_,j)=>i===j?Math.sin(x):0)]),B=A.map(a=>[a[0],a[1],a[2],-a[3]]);
 const single=A.map(trace),pairs=[],pairB=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){pairs.push(trace(mul(A[i],A[j])));pairB.push(trace(mul(B[i],B[j])));}
 ck(diff(single,B.map(trace))<1e-12&&diff(pairs,pairB)<1e-12,"mirror pair");
 // cube based loops: spanning tree 7 edges, 5 free. enumerate Q8 assignment and gauge orbits.
 const Q=[unit,[-1,0,0,0],[0,1,0,0],[0,-1,0,0],[0,0,1,0],[0,0,-1,0],[0,0,0,1],[0,0,0,-1]],key=a=>a.join(","),ix=new Map(Q.map((a,i)=>[key(a),i])),M=Q.map(a=>Q.map(b=>ix.get(key(mul(a,b))))),I=Q.map(a=>ix.get(key(inv(a)))),edges=[];for(let x=0;x<8;x++)for(let d=0;d<3;d++)if(!(x>>d&1))edges.push([x,x^1<<d]);let tree=new Set();for(let x=1;x<8;x++){let b=x&-x;tree.add(edges.findIndex(([u,v])=>u===(x^b)&&v===x));}const chord=edges.map((_,i)=>i).filter(i=>!tree.has(i));ck(chord.length===5,"cycle rank");
 const edgeIndex=new Map(edges.map(([a,b],i)=>[a+","+b,i]));
 const faces=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let k=0;k<8;k++)if(!(k>>i&1)&&!(k>>j&1))faces.push([k,k^1<<i,k^1<<i^1<<j,k^1<<j,k]);
 const faceProduct=(g,f)=>{let z=0;for(let i=0;i<4;i++){let a=f[i],b=f[i+1],e=edgeIndex.get(Math.min(a,b)+","+Math.max(a,b));z=M[z][a<b?g[e]:I[g[e]]];}return z;};
 let orbits=new Set(),faceTrace=new Set(),basedFace=new Set(),flat=0,ambiguous=new Map();for(let n=0;n<8**5;n++){
  let x=chord.map((_,i)=>Math.floor(n/8**i)%8),g=Array(12).fill(0);chord.forEach((e,i)=>g[e]=x[i]);let rep=Q.map((_,h)=>x.map(a=>M[M[h][a]][I[h]]).join("")).sort()[0];orbits.add(rep);
  let F=faces.map(f=>faceProduct(g,f));let T=F.map(i=>trace(Q[i])).join(",");faceTrace.add(T);if(!ambiguous.has(T))ambiguous.set(T,new Set());ambiguous.get(T).add(rep);
  let fRep=Q.map((_,h)=>F.map(a=>M[M[h][a]][I[h]]).join("")).sort()[0];basedFace.add(fRep);if(F.every(x=>x===0))flat++;
 }
 ck(flat===1&&orbits.size===(8**5*2+6*4**5)/8,"Burnside");
 return {mirror:{single,pairs,tripleA:trace(prod(A)),tripleB:trace(prod(B)),difference:trace(prod(A))-trace(prod(B)),expected:-4*t.reduce((s,x)=>s*Math.sin(x),1)},cube:{group:"Q8",vertices:8,edges:12,faces:6,independentBasedLoops:5,assignments:8**5,gaugeOrbits:orbits.size,faceTraceSignatures:faceTrace.size,basedFaceOrbits:basedFace.size,largestTraceAmbiguity:Math.max(...[...ambiguous.values()].map(x=>x.size)),flatAssignments:flat}};
}
console.log(JSON.stringify({fusion:fusion(),holonomy:holonomy()},null,2));
