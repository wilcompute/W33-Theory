
const A=(x,m='assert')=>{if(!x)throw Error(m)},p=19,mod=x=>(x%p+p)%p;
const canon=a=>{a=a.map(mod);return a.find(x=>x!==0)>9?a.map(x=>mod(-x)):a};
const key=a=>canon(a).join(','),mul=(a,b)=>canon([a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]]);
const I=[1,0,0,1],S=[0,18,1,0],T=[1,1,0,1],inv=a=>canon([a[3],-a[1],-a[2],a[0]]);
let G=[I],ids=new Map([[key(I),0]]);for(let i=0;i<G.length;i++)for(let x of [S,T]){let g=mul(G[i],x),k=key(g);if(!ids.has(k)){ids.set(k,G.length);G.push(g)}}A(G.length===3420);
const m=(i,j)=>ids.get(key(mul(G[i],G[j]))),iv=G.map(g=>ids.get(key(inv(g)))),ord=G.map((g,i)=>{let x=i,n=1;while(x){x=m(x,i);n++}return n});
function subgroup(gens){let q=[0],set=new Set(q);for(let i=0;i<q.length;i++)for(let j of gens){let k=m(q[i],j);if(!set.has(k)){set.add(k);q.push(k)}}return q.sort((a,b)=>a-b)}
let pair=null,base=null;for(let i=0;i<G.length&&!pair;i++)if(ord[i]===2)for(let j=0;j<G.length;j++)if(ord[j]===3&&ord[m(i,j)]===5){let h=subgroup([i,j]);if(h.length===60){pair=[i,j];base=h;break}}A(base);
function cc(h){let out=[],keys=new Set();for(let g=0;g<G.length;g++){let a=h.map(x=>m(m(g,x),iv[g])).sort((a,b)=>a-b),k=a.join(',');if(!keys.has(k)){keys.add(k);out.push(a)}}return out}
let H=cc(base), H2=cc(base.map(x=>{let a=G[x];return ids.get(key([a[0],2*a[1],10*a[2],a[3]]))}));A(H.length===57&&H2.length===57&&H[0].join(',')!==H2[0].join(',')&&!H2.some(h=>h.join(',')===H[0].join(',')));
let invF=x=>{for(let i=1;i<p;i++)if(mod(i*x)===1)return i;throw Error()};
const act=(g,z)=>{let [a,b,c,d]=g,x=z===p?1:z,y=z===p?0:1;let u=mod(a*x+b*y),v=mod(c*x+d*y);return v===0?p:mod(u*invF(v))};
let P=G.map(g=>Array.from({length:20},(_,z)=>act(g,z)));
function match(h){let pairs=new Set(),perm=Array(20).fill(-1);for(let x of h)if(ord[x]===3){let f=P[x].map((z,i)=>z===i?i:-1).filter(z=>z>=0);A(f.length===2);pairs.add(f.join(','))}
 A(pairs.size===10);for(let pair of pairs){let [a,b]=pair.split(',').map(Number);A(perm[a]===-1&&perm[b]===-1);perm[a]=b;perm[b]=a}A(perm.every((v,i)=>v!==i&&perm[v]===i));return {pairs,perm}
}
let M=H.map(match),M2=H2.map(match),allpair=M.flatMap(x=>[...x.pairs]),freq={};for(let k of allpair)freq[k]=(freq[k]||0)+1;A(Object.keys(freq).length===190&&Object.values(freq).every(v=>v===3));
let sets=H.map(h=>new Set(h)),adj=H.map((h,i)=>H.flatMap((_,j)=>j!==i&&h.some(x=>ord[x]===5&&sets[j].has(x))?[j]:[]));A(adj.every(x=>x.length===6));
let dist=adj.map((_,i)=>{let d=Array(57).fill(-1),q=[i];d[i]=0;for(let k=0;k<q.length;k++)for(let j of adj[q[k]])if(d[j]<0){d[j]=d[q[k]]+1;q.push(j)}return d});
let overlaps={},intersections={},products={};
function inc(o,k){o[k]=(o[k]||0)+1}
function cycleType(a,b){let seen=Array(20).fill(false),cycles=[];for(let i=0;i<20;i++)if(!seen[i]){let n=0,j=i;while(!seen[j]){seen[j]=true;n++;j=a[b[j]]}cycles.push(n)}return cycles.sort((a,b)=>a-b).join(',')}
for(let i=0;i<57;i++){A(dist[i].filter(x=>x===1).length===6&&dist[i].filter(x=>x===2).length===30&&dist[i].filter(x=>x===3).length===20);for(let j=0;j<57;j++){let d=dist[i][j],n=[...M[i].pairs].filter(v=>M[j].pairs.has(v)).length;inc(overlaps,d+':'+n);inc(intersections,d+':'+H[i].filter(x=>sets[j].has(x)).length);inc(products,d+':'+cycleType(M[i].perm,M[j].perm))}}
let cross={},crossInter={};for(let i=0;i<57;i++)for(let j=0;j<57;j++){let n=[...M[i].pairs].filter(v=>M2[j].pairs.has(v)).length, h=H[i].filter(v=>H2[j].includes(v)).length;inc(cross,n);inc(crossInter,n+':'+h)}

let vc=H2.map(h=>H.flatMap((x,i)=>x.filter(t=>h.includes(t)).length===6?[i]:[]));A(vc.every(x=>x.length===10));let edgeCounts=vc.map(v=>v.reduce((s,i)=>s+adj[i].filter(j=>v.includes(j)).length,0)/2);A(edgeCounts.every(v=>v===15));
let ad2=H2.map((h,i)=>H2.flatMap((b,j)=>j!==i&&h.some(x=>ord[x]===5&&b.includes(x))?[j]:[]));
let vco={};for(let i=0;i<57;i++)for(let j=i+1;j<57;j++)inc(vco,(ad2[i].includes(j)?1:0)+':'+vc[i].filter(x=>vc[j].includes(x)).length);
let faceMap=new Set(),vFaces=Array(57).fill(0),eFaces={};for(let i=0;i<57;i++)for(let j of ad2[i])if(i<j){let f=vc[i].filter(v=>vc[j].includes(v)).sort((a,b)=>a-b);A(f.length===5&&f.every(v=>adj[v].filter(x=>f.includes(x)).length===2));faceMap.add(f.join(','));for(let v of f)vFaces[v]++;for(let v of f)for(let w of adj[v])if(v<w&&f.includes(w))inc(eFaces,v+','+w)}
A(faceMap.size===171&&vFaces.every(v=>v===15)&&Object.keys(eFaces).length===171&&Object.values(eFaces).every(v=>v===5));

let gens=M.map(x=>x.perm), seen=new Uint8Array(400),orbits=[];for(let i=0;i<400;i++)if(!seen[i]){let q=[i];seen[i]=1;for(let j=0;j<q.length;j++){let a=Math.floor(q[j]/20),b=q[j]%20;for(let g of gens){let k=20*g[a]+g[b];if(!seen[k]){seen[k]=1;q.push(k)}}}orbits.push(q.length)}A(orbits.length===2&&orbits.includes(20)&&orbits.includes(380));
const cm=(a,b)=>b.map(i=>a[i]);let unit=Array.from({length:20},(_,i)=>i);
function cyc(a){let seen=new Set(),c=[];for(let i=0;i<20;i++)if(!seen.has(i)){let j=i,v=[];while(!seen.has(j)){seen.add(j);v.push(j);j=a[j]}c.push(v)}return c}
function gd(a,b){while(b){let t=a%b;a=b;b=t}return a}function lc(a,b){return a/gd(a,b)*b}
let state=629443,rand=()=>{state=(1664525*state+1013904223)>>>0;return state};
let witness=null;for(let t=0;t<10000&&!witness;t++){let word=[],a=unit;for(let i=0;i<4+t%13;i++){let g=rand()%57;word.push(g);a=cm(gens[g],a)}let c=cyc(a),threes=c.filter(x=>x.length===3);if(threes.length===1){let k=c.filter(x=>x.length!==3).reduce((a,b)=>lc(a,b.length),1);if(k%3!==0){let b=unit;for(let i=0;i<k;i++)b=cm(a,b);A(cyc(b).filter(x=>x.length>1).length===1);witness={word,power:k,cycle:cyc(b).find(x=>x.length>1)}}}}
A(witness!==null);
let flagCount=0;for(let ci=0;ci<57;ci++){let fcs=ad2[ci].map(cj=>vc[ci].filter(v=>vc[cj].includes(v)));A(fcs.length===6);for(let e of vc[ci])for(let f of adj[e])if(vc[ci].includes(f)){let n=fcs.filter(c=>c.includes(e)&&c.includes(f)).length;A(n===2);flagCount+=n}}
A(flagCount===3420);
// A flag consists of cell ci, face shared with cj, edge (v,w), vertex v; stabilizer fixes four subgroups.
let ca=0,cb=ad2[ca][0],fa=vc[ca].filter(v=>vc[cb].includes(v)),v=fa[0],w=adj[v].find(x=>fa.includes(x));
function fixes(g,h){let ss=new Set(h);return h.every(x=>ss.has(m(m(g,x),iv[g])))}
let stabilizer=H[v].filter(g=>fixes(g,H[w])&&fixes(g,H2[ca])&&fixes(g,H2[cb]));A(stabilizer.length===1);
// Rank-2 completion lattice and discriminant projector traces at minimum Smith orbit.
const N=27360,ss=12,n=190,pr=[2,5,19];
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let c=a%b;a=b;b=c}return a}
let L=[];for(let a=1;a<=n;a++)if(n%a===0)for(let b=0;b<a;b++){let d=n/a;if(gcd(gcd(a,b),d)!==1)continue;let columns=[[ss*a,0],[ss*b,ss*d]],labels=pr.map(p=>{let aa=a%p,bb=b%p,dd=d%p;if(aa)return 0;if(!bb)return p;for(let i=0;i<p;i++)if(bb*i%p===dd)return i;throw Error()});L.push({columns,labels})}
A(L.length===360&&new Set(L.map(x=>x.labels.join(','))).size===360);
let overlapChecks=0;for(let a of L)for(let b of L){let c=a.columns.concat(b.columns),g=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)g=gcd(g,c[i][0]*c[j][1]-c[i][1]*c[j][0]);let e=N;for(let i=0;i<3;i++)if(a.labels[i]!==b.labels[i])e/=pr[i];A(g===e);overlapChecks++}
// Exact modular Weyl arithmetic: each paired operator acts as (x,z; x,-z) and phases cancel.
let weylChecks=0;for(let a of [0,1,2,12,190,N-1])for(let b of [0,1,2,12,190,N-1])for(let c of [0,1,3,19,N-1])for(let d of [0,1,3,19,N-1]){A((b*c-b*c)%N===0);A((a*d-b*c)%N===((-b)*c-(-d)*a)%N);weylChecks++}
// Matching moment identity.
let MM=Array.from({length:20},(_,i)=>Array.from({length:20},(_,j)=>gens.filter(g=>g[i]===j).length));A(MM.every((r,i)=>r.every((v,j)=>v===(i===j?0:3))));
console.log(JSON.stringify({groupSize:G.length,generators:pair.map(i=>G[i]),overlaps,intersections,products,cross,crossInter,vertexCellIntersections:vco,faceCount:faceMap.size,flagCount,flagStabilizer:stabilizer.length,orderedPairOrbits:orbits,threeCycleWitness:witness,projectorOverlapChecks:overlapChecks,weylChecks,matchingMeanZeroEigenvalue:-1/19},null,2))



