const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_intrinsic_interactions/geometry_results.json","analysis/2026-12-10_toe_intrinsic_interactions/eleven_linear_stabilizer.js","analysis/2026-12-10_symmetry_selected_topological_dynamics/results.json"];
function verify(d){
const info=JSON.parse(d[0]).eleven_linear_stabilizer[0],T=JSON.parse(d[1].split("const t=")[1].split(",g=")[0])[0].cup.encodedTensor.map(x=>parseInt(x,16)),prev=JSON.parse(d[2]),n=10,N=1024,R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},span=bs=>bs.reduce((a,b)=>a.concat(a.map(x=>x^b)),[0]);
const rows=R(N).map(x=>R(n).map(j=>R(n).reduce((s,i)=>x>>i&1?s^T[i*n+j]:s,0))),rank=A=>{let p=new Uint16Array(n),r=0;for(let x of A)while(x){let i=31-Math.clz32(x);if(p[i])x^=p[i];else{p[i]=x;r++;break}}return r},q=rows.map(A=>rank(A)===8?1:0),Z=R(N).filter(x=>x&&!q[x]);
const base=span(info.basis),inv=new Map(base.map((x,i)=>[x,i])),gens=[0,3,15,39,75,99,170].map(i=>{let a=span(info.orbitRepresentatives[i]);return R(N).map(x=>a[inv.get(x)])});
let levels=[[[0]]],counts=[1],max=0;for(let k=1;k<=n;k++){let next=[];for(let S of levels[k-1]){let top=S[S.length-1],lim=top===0?1:2**(32-Math.clz32(top));for(let x of Z){if(x<lim)continue;if(S.some(s=>(x^s)<x))continue;if(S.some(s=>q[x^s]))continue;next.push(S.concat(S.map(s=>s^x)).sort((a,b)=>a-b))}}if(!next.length)break;levels.push(next);counts.push(next.length);max=k}
ck(counts[1]===prev.tqft.invariantTrivialSubgroups.lines&&counts[2]===prev.tqft.invariantTrivialSubgroups.planes,"previous counts");
let orbits=[],maximalCounts=[];for(let k=0;k<=max;k++){let L=levels[k],map=new Map(L.map((x,i)=>[x.join(),i])),seen=new Uint8Array(L.length),sizes={};for(let i=0;i<L.length;i++)if(!seen[i]){let Q=[i];seen[i]=1;for(let h=0;h<Q.length;h++)for(let g of gens){let key=L[Q[h]].map(x=>g[x]).sort((a,b)=>a-b).join(),j=map.get(key);ck(j!==undefined,"orbit closed");if(!seen[j]){seen[j]=1;Q.push(j)}}sizes[Q.length]=(sizes[Q.length]||0)+1}orbits.push(sizes);let nm=0;for(let S of L){let set=new Set(S);if(!Z.some(x=>!set.has(x)&&S.every(s=>!q[x^s])))nm++}maximalCounts.push(nm)}
// H^2(U,U1) choices for each trivial restriction; boundary algebra classifications up to conjugation in abelian V may identify twists by slant actions. Count raw pairs only.
let raw=counts.reduce((s,v,k)=>s+BigInt(v)*(1n<<BigInt(k*(k-1)/2)),0n);

let L=levels[max],r4=Z.filter(x=>rank(rows[x])===4),hist=(a,k)=>a[k]=(a[k]||0)+1,composition={},intersection={},relation={},radicalContainment={},candidates=[],radicalZeroSizes={};
const act=(A,x)=>A.reduce((s,v,i)=>x>>i&1?s^v:s,0);
for(let S of L){let a=r4.filter(x=>S.every(y=>act(rows[x],y)===0));ck(a.length===1,"unique radical");ck(S.filter(x=>rank(rows[x])===4).length===1&&S.includes(a[0]),"unique rank4 member");let Q=R(N).filter(x=>!q[x]&&!act(rows[a[0]],x));hist(radicalZeroSizes,Q.length);candidates.push(a[0])}
ck(new Set(candidates).size===77,"bijection");
for(let i=0;i<L.length;i++)for(let j=0;j<i;j++){let S=new Set(L[i]),k=L[j].filter(x=>S.has(x)).length;hist(intersection,k);hist(relation,rank(rows[candidates[i]^candidates[j]])+":"+k)}
ck(relation["6:4"]===2310&&relation["8:1"]===616,"Witt graph");
return {rankFourToBoundaryBijection:candidates.length,radicalZeroSizes,intersectionSizes:intersection,pairContractionRankVsIntersectionSize:relation,rankFourBoundaryPairs:candidates.map((x,i)=>[x,L[i]])};

}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
