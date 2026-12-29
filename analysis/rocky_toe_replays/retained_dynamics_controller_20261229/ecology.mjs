// Local commutator channels and reversible Hasse parity transducer. Node.js replay.
const assert=(p,m="assertion")=>{if(!p)throw Error(m)};
function groups(p,n){const d=p**(2*n),id=Array.from({length:d},(_,x)=>x),co=id.map(x=>Array.from({length:2*n},(_,i)=>Math.floor(x/p**i)%p));let mod=x=>(x%p+p)%p,enc=v=>v.reduce((s,x,i)=>s+mod(x)*p**i,0);
 let add=co.map(a=>Uint16Array.from(co,b=>enc(a.map((x,i)=>x+b[i])))),scale=Array.from({length:p},(_,a)=>Uint16Array.from(co,v=>enc(v.map(x=>a*x)))),pair=co.map(a=>Uint8Array.from(co,b=>mod(a.reduce((s,x,i)=>s+x*b[i^1]*(i%2?-1:1),0))));
 let rows=[];
 function rec(cols,V){if(cols.length===2*n){let map=new Uint16Array(d),inv=new Uint16Array(d);for(let i=0;i<d;i++){let t=0;for(let j=0;j<2*n;j++)t=add[t][scale[co[i][j]][cols[j]]];map[i]=t;inv[t]=i}rows.push({map,inv});return}for(let e of V)if(e!==0)for(let f of V)if(pair[e][f]===1){let W=V.filter(v=>pair[e][v]===0&&pair[f][v]===0);rec(cols.concat([e,f]),W)}}
 rec([],id);let size=p**(n*n);for(let i=1;i<=n;i++)size*=p**(2*i)-1;assert(rows.length===size,"group size");
 // Full exact transitive orbit histogram for representative nonzero vector tests plus all rows preserve pairing of basis.
 let orbitChecks=0,orbitColumns=[];for(let x of id.slice(1)){let count=new Int32Array(d);for(let S of rows)count[S.map[x]]++;assert(count[0]===0);for(let v of id.slice(1)){assert(count[v]===rows.length/(d-1));orbitChecks++}orbitColumns.push(count[1])}
 return {p,n,d,rows,orbitChecks,co,pair}
}
const gp=new Map();const get=(p,n)=>{let k=p+":"+n;if(!gp.has(k))gp.set(k,groups(p,n));return gp.get(k)};
for(let p of [2,3])for(let n of [1,2])get(p,n);
function calc(QX,QY,QZ,x,y,z){let DA=QX*QY-1,DB=QY*QZ-1;
 let a=(!x&&!y)?1:(y?QX:QX-1)/DA,b=(!y&&!z)?1:(y?QZ:QZ-1)/DB;
 return a*b
}
function exactPair(p,nx,ny,nz){let X=p**(2*nx),Y=p**(2*ny),Z=p**(2*nz),A=get(p,nx+ny),B=get(p,ny+nz),cases=[],opChecks=0;
 for(let x of X>1?[0,1]:[0])for(let y of Y>1?[0,1]:[0])for(let z of Z>1?[0,1]:[0]){
  let wA=x+X*y,wB=y+Y*z,count=0;
  // Forward and inverse actual adjoint label permutations. Translation twirls eliminate all unequal phase coefficients.
  for(let S of A.rows)for(let T of B.rows){
   let wb1=T.inv[wB],y1=wb1%Y,z1=(wb1-y1)/Y,wa1=x+X*y1;
   let wa2=S.inv[wa1],x2=wa2%X,y2=(wa2-x2)/X;
   let wb3=T.map[y2+Y*z1],y3=wb3%Y,z3=(wb3-y3)/Y;
   let wa4=S.map[x2+X*y3],x4=wa4%X,y4=(wa4-x4)/X;
   let survive=wa4===wa1&&wb3===wB;
   let independent=(Math.floor(S.inv[wA]/X)===y)&&(T.inv[wB]%Y===y);
   assert(survive===independent,"phase closure");if(survive){assert(x4===x&&y4===y&&z3===z,"offdiag survival");count++}opChecks++
  }
  let lambda=count/(A.rows.length*B.rows.length),target=calc(X,Y,Z,x,y,z);assert(Math.abs(lambda-target)<1e-14,"channel lambda");cases.push({x,y,z,count,lambda,target})
 }
 let f=0;for(let a of cases){let mult=(a.x?X-1:1)*(a.y?Y-1:1)*(a.z?Z-1:1);f+=a.lambda*mult}
 return {p,nx,ny,nz,A:A.rows.length,B:B.rows.length,opChecks,cases,entanglementFidelity:f/(X*Y*Z)}
}
const exact=[exactPair(2,1,1,1),exactPair(3,1,1,0),exactPair(3,0,1,1),exactPair(3,0,1,0),exactPair(3,1,0,1),exactPair(2,0,2,0)];
// Full qutrit two-site symplectic orbit census independently integrates each factor (2+2).
function exactFactors(p,nx,ny,nz){
 let X=p**(2*nx),Y=p**(2*ny),Z=p**(2*nz),A=get(p,nx+ny),B=get(p,ny+nz),rows=[];
 for(let x of X>1?[0,1]:[0])for(let y of Y>1?[0,1]:[0])for(let z of Z>1?[0,1]:[0]){
 let a=0,b=0;for(let S of A.rows)a+=+(Math.floor(S.inv[x+X*y]/X)===y);for(let T of B.rows)b+=+(T.inv[y+Y*z]%Y===y);let lambda=(a/A.rows.length)*(b/B.rows.length);assert(Math.abs(lambda-calc(X,Y,Z,x,y,z))<1e-14);rows.push({x,y,z,a,b,lambda})}
 return {p,nx,ny,nz,cases:rows}
}
const factors=[exactFactors(3,1,1,1),exactFactors(3,0,2,0),exactFactors(2,1,1,1)];
// Actual odd-prime translation character cancellation and direct cyclic phase census
let characterChecks=0;for(let n of [1,2]){const G=get(3,n);for(let a=0;a<G.d;a++)for(let b=0;b<G.d;b++){let hist=[0,0,0];for(let t=0;t<G.d;t++)hist[(G.pair[t][a]-G.pair[t][b]+3)%3]++;assert(a===b?hist[0]===G.d&&hist[1]===0:hist.every(x=>x===G.d/3));characterChecks++}}
const G=get(3,1);let directLabelChecks=0;const D=G.d;let hist=new Int32Array(D*3);
for(let A of G.rows)for(let B of G.rows)for(let t=0;t<D;t++)for(let u=0;u<D;u++){let w=1,w1=B.inv[w],w2=A.inv[w1],w3=B.map[w2],w4=A.map[w3],phase=(G.pair[t][w4]-G.pair[t][w1]+G.pair[u][w3]-G.pair[u][w]+6)%3;hist[3*w4+phase]++;directLabelChecks++}
for(let v=0;v<D;v++){let a=hist[3*v]-hist[3*v+1],b=hist[3*v+1]-hist[3*v+2];assert(b===0);assert(a===(v===1?directLabelChecks/64:0))}
let phaseCensus={directLabelChecks,hist:Array.from(hist),lambda:(hist[3]-hist[4])/directLabelChecks};
// Independent exact tiny operator geometry and ancestry coupling.
function graph(n,edges){let adj=Array.from({length:n},()=>[]);edges.forEach(([u,v],i)=>{assert(u<v);adj[u].push([v,i]);adj[v].push([u,i])});return {n,edges,adj}}
const complete=n=>graph(n,Array.from({length:n},(_,i)=>Array.from({length:n-i-1},(_,k)=>[i,i+k+1])).flat());
const cycle=n=>graph(n,Array.from({length:n-1},(_,i)=>[i,i+1]).concat([[0,n-1]]));
function heawood(){const es=[];for(let l=0;l<7;l++)for(let a of [0,1,3])es.push([(l+a)%7,7+l]);return graph(14,es)}
function birth(G,o,d,v){assert(!((o>>v)&1));let parent=[];for(let [u,e] of G.adj[v])if((o>>u)&1){parent.push(u);if(u<v)d|=1<<e;else d&=~(1<<e)}return parent.length?[o|(1<<v),d,parent.length===1&&parent[0]===0]:null}
function finalCovers(G,o,d){let pred=new Int32Array(G.n);for(let [e,[u,v]] of G.edges.entries())if((o>>u&1)&&(o>>v&1)){if(d>>e&1)pred[v]|=1<<u;else pred[u]|=1<<v}let n=0;for(let v=1;v<G.n;v++)if((o>>v&1)&&pred[v]===1)n++;return n}
function countBirths(G){let Q=[[1,0,0,0]],mp=new Map([["1:0",0]]),arcs=0,merges=0,maxG=0;for(let i=0;i<Q.length;i++){let [o,d,p,g]=Q[i];let cover=finalCovers(G,o,d),N=0;for(let v=1;v<G.n;v++)N+=o>>v&1;assert((N-cover)%2===p&&Math.floor((N-cover)/2)===g,"local cover event parity");maxG=Math.max(maxG,g);for(let v=1;v<G.n;v++)if(!(o>>v&1)){let a=birth(G,o,d,v);if(!a)continue;arcs++;let [oo,dd,c]=a,pp=p^(c?0:1),gg=g+(!c&&p?1:0),key=oo+":"+dd;
 if(!mp.has(key)){mp.set(key,Q.length);Q.push([oo,dd,pp,gg])}else{merges++;let prior=Q[mp.get(key)];assert(prior[2]===pp&&prior[3]===gg,"history parity invariance")}}}
 return {n:G.n,edges:G.edges.length,states:Q.length,birthArcs:arcs,historyMergeChecks:merges,maxG}
}
let birthRows=[countBirths(complete(4)),countBirths(complete(7)),countBirths(cycle(8)),countBirths(heawood())];
// Every event carries a unique label slot and preloaded reversible classical gate data. No discarded labels.
// Controller: for non-cover, if parity=0 swap event's preloaded label into empty cache; if parity=1
// produce pair label [cache,current] on used event and empty cache by swap; keep original event labels read-only.
// Reversal traverses records and undoes commutator before reversing swaps; here exact finite label bookkeeping.
let streamChecks=0,inverseChecks=0;for(let n=0;n<=15;n++)for(let x=0;x<2**n;x++){
 let parity=0,cache=-1,pairs=[],audit=[];for(let i=0;i<n;i++){let noncover=(x>>i)&1;audit.push([parity,cache,pairs.length]);if(noncover){if(!parity){assert(cache<0);cache=i;parity=1}else{pairs.push([cache,i]);cache=-1;parity=0}}streamChecks++}
 let k=0;for(let t=x;t;t&=t-1)k++;assert(parity===(k%2)&&pairs.length===Math.floor(k/2));assert(new Set(pairs.flat()).size===2*pairs.length);
 for(let i=n-1;i>=0;i--){let noncover=(x>>i)&1;if(noncover){if(parity){assert(cache===i);parity=0;cache=-1}else{let [a,b]=pairs.pop();assert(b===i);cache=a;parity=1}}assert(parity===audit[i][0]&&cache===audit[i][1]&&pairs.length===audit[i][2]);inverseChecks++}
}

// Exact rational NPT threshold, local probe robustness, and dependence graph tests.
let entanglementRows=[];for(let p of [2,3,5,7])for(let x=1;x<=8;x++)for(let y=1;y<=4;y++){
 let DX=BigInt(p)**BigInt(x),DY=BigInt(p)**BigInt(y),numer=DX*DX-1n,denom=DX*DX*DY*DY-1n,npt=(DX+1n)*numer>denom;
 assert(npt===(x>=2*y),"exclusive NPT criterion");
 // overlap reduction with neither/one/many exclusive dimensions, exact EB threshold
 for(let z of [0,1,3]){let DZ=BigInt(p)**BigInt(z),N=DX*DX*DZ*DZ,D=denom*(DY*DY*DZ*DZ-1n);assert((DY+1n)*N<=D,"overlap EB");assert(BigInt(p*p)*N<=D,"local contraction bound")}
 assert(BigInt(p*p)*numer<=denom);
 if(p===3&&x<=4&&y<=2)entanglementRows.push({p,x,y,lambda:Number(numer)/Number(denom),npt,threshold:1/(Number(DX)+1)})
}
const probeBounds=[2,3,5,7].map(p=>({p,falseNegativeBound:(2*p*p-1)/(p**4),overlapOnlyBound:1/(p*p-1)}));
// 40-point W(3,3) and actual Fano/Heawood incidence supports: test intersection witness graph.
function supportGraph(name,sets){let pairs=0,linked=0,intersections={},classes={};for(let i=0;i<sets.length;i++)for(let j=i+1;j<sets.length;j++){
 let c=sets[i].filter(v=>sets[j].includes(v)).length,x=sets[i].length-c,z=sets[j].length-c,X=9**x,Y=9**c,Z=9**z;let active=c>0;let overlap=c?calc(X,Y,Z,0,1,0):1;
 assert(active===(overlap<1));pairs++;linked+=+active;intersections[c]=(intersections[c]||0)+1;if(active){classes[overlap]=(classes[overlap]||0)+1}
}return {name,sets:sets.length,pairs,linked,intersections,overlapContractions:classes}}
let incidence=[supportGraph("Fano lines",Array.from({length:7},(_,i)=>[i,(i+1)%7,(i+3)%7])),
supportGraph("K7 edge exchanges",complete(7).edges),supportGraph("Heawood edge exchanges",heawood().edges)];
// Construct W(3,3) lines directly from normalized projective vectors and symplectic orthogonality.
let pts=[];const f3=x=>(x%3+3)%3;for(let i=1;i<81;i++){let a=Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3);if(a.find(x=>x!==0)===1)pts.push(a)}
let norm=a=>{let c=a.find(x=>x!==0);return a.map(x=>f3(x*c)).join("")};let idx=new Map(pts.map((a,i)=>[a.join(""),i])),lineSet=new Map(),sform=(a,b)=>f3(a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]);
for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(sform(pts[i],pts[j])===0){let a=pts[i],b=pts[j];let ids=[i,j,idx.get(norm(a.map((x,k)=>f3(x+b[k])))),idx.get(norm(a.map((x,k)=>f3(x-b[k]))))].sort((x,y)=>x-y);lineSet.set(ids.join(","),ids)}
assert(lineSet.size===40);let w=supportGraph("W(3,3) lines",[...lineSet.values()]);assert(w.linked===240&&w.intersections[0]===540);incidence.push(w)
let result={groupCensus:[...gp.values()].map(g=>({p:g.p,n:g.n,size:g.rows.length,orbitChecks:g.orbitChecks})),exact,factors,characterChecks,phaseCensus,birthRows,streamChecks,inverseChecks,entanglementRows,probeBounds,incidence};if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
