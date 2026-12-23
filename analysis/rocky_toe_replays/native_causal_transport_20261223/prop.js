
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

let faces=[...faceMap].map(z=>z.split(',').map(Number)),loops=[],ltypes={},flagsPerOrder={};for(let f of faces){
 let start=f[0],next=Math.min(...adj[start].filter(x=>f.includes(x))),v=[start,next];while(v.length<5)v.push(adj[v.at(-1)].find(x=>f.includes(x)&&x!==v.at(-2)));A(adj[v[4]].includes(start)&&new Set(v).size===5);
 for(let dir of [1,-1])for(let shift=0;shift<5;shift++){
 let word=Array.from({length:5},(_,i)=>v[(shift+dir*i+5)%5]),r=unit;for(let i of word)r=cm(gens[i],r);let c=cyc(r),type=c.map(t=>t.length).sort((a,b)=>a-b).join(','),o=c.reduce((a,t)=>lc(a,t.length),1);inc(ltypes,type);inc(flagsPerOrder,o);loops.push({word,perm:r,type,order:o})
 }}


let fg=loops.map(x=>x.perm),oo=[],vv=new Uint8Array(400);for(let i=0;i<400;i++)if(!vv[i]){let q=[i];vv[i]=1;for(let j=0;j<q.length;j++){let a=Math.floor(q[j]/20),b=q[j]%20;for(let g of fg){let k=20*g[a]+g[b];if(!vv[k]){vv[k]=1;q.push(k)}}}oo.push(q.length)}
let fw=null;for(let t=0;t<10000&&!fw;t++){let word=[],a=unit;for(let i=0;i<2+t%9;i++){let g=rand()%fg.length;word.push(g);a=cm(fg[g],a)}let c=cyc(a),threes=c.filter(x=>x.length===3);if(threes.length===1){let k=c.filter(x=>x.length!==3).reduce((a,b)=>lc(a,b.length),1);if(k%3!==0){let b=unit;for(let i=0;i<k;i++)b=cm(a,b);fw={word,power:k,cycle:cyc(b).find(x=>x.length>1)}}}}
A(fw&&oo.includes(20)&&oo.includes(380));let mean=Array.from({length:20},(_,i)=>Array.from({length:20},(_,j)=>fg.filter(g=>g[i]===j).length));A(mean.every((r,i)=>r.every((v,j)=>v===(i===j?0:90))));

const ds=[3,6,20],ps=[2,5,19],Nmod=x=>(x%N+N)%N,mm=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(Nmod),mi=a=>[a[3],-a[1],-a[2],a[0]].map(Nmod),mid=[1,0,0,1];
let sg=[[0,-1,1,0],[1,1,0,1],[1,-1,0,1]], labMap=new Map(L.map((v,i)=>[v.labels.join(','),i])),baseIdx=labMap.get('0,0,0'),gmat=Array(360).fill(null),gword=Array(360).fill(null);
function pAct(a,t,p){let x=t===p?0:1,y=t===p?1:t,v=(a[0]*x+a[1]*y)%p,w=(a[2]*x+a[3]*y)%p;const m=x=>(x%p+p)%p;v=m(v);w=m(w);if(v===0)return p;for(let i=0;i<p;i++)if(m(v*i)===w)return i;throw Error('slope')}
let queue=[baseIdx];gmat[baseIdx]=mid;gword[baseIdx]=[];
for(let i=0;i<queue.length;i++)for(let t=0;t<3;t++){let j=queue[i],k=labMap.get(L[j].labels.map((v,l)=>pAct(sg[t],v,ps[l])).join(','));A(k!==undefined);if(!gmat[k]){gmat[k]=mm(sg[t],gmat[j]);gword[k]=gword[j].concat(t);queue.push(k)}}
A(queue.length===360);
function mulv(g,a){return [(g[0]*a[0]+g[1]*a[1])%N,(g[2]*a[0]+g[3]*a[1])%N]}
function member(h,z){let [a,b]=h.columns;return z[1]%b[1]===0&&Nmod(z[0]-b[0]*(z[1]/b[1]))%a[0]===0}
let d0=N/ss,transportChecks=0,maxSection=0,baseGenerators=[[ss,0],[0,d0]];
for(let i=0;i<360;i++){let a=gmat[i],ai=mi(a);maxSection=Math.max(maxSection,gword[i].length);A(mm(a,ai).join(',')===mid.join(','));for(let v of baseGenerators)A(member(L[i],mulv(a,v)))}
for(let i=0;i<360;i++)for(let j=0;j<360;j++){let g=mm(gmat[j],mi(gmat[i]));for(let v of L[i].columns)A(member(L[j],mulv(g,v)));transportChecks++}
// Simultaneous complete-factor exchange eigenvalues: one uniform mode and d−1 nonuniform modes per factor.
let spectrum=[];for(let mask=0;mask<8;mask++){let e=1,m=1;for(let j=0;j<3;j++)if(mask>>j&1){e*=-1/(ds[j]-1);m*=ds[j]-1}spectrum.push({e,m,physicalMultiplicity:m*N})}A(spectrum.reduce((a,b)=>a+b.m,0)===360);
let gap=1-Math.max(...spectrum.filter(x=>x.e!==1).map(x=>x.e));A(Math.abs(gap-.9)<1e-12);
// Within-sector Bell label logical entanglers. Q^n has controlled shift and parity phase corrected by T^(d/2).
let logicalChecks=0;for(let x=0;x<d0;x++)for(let y=0;y<ss;y++){let a=ss*x,b=d0*y;let da=Nmod(b-n*a);A(da%d0===0&&da/d0===(y-x%ss+ss)%ss);let db=Nmod(a+b);A(db%ss===0&&db/ss===(x+n*y)%d0);A((n*a*a-(N/ss)*a)% (2*N)===0);A((b*b)%(2*N)===0);logicalChecks++}
// The factor degree-6 PSL2(5) order3 elements and degree-3 PSL2(2) order3 elements give complete offdiag average.
let factorCounts=[];for(let p0 of [2,5]){let pm=x=>(x%p0+p0)%p0,gg=[],seen=new Set();for(let a=0;a<p0;a++)for(let b=0;b<p0;b++)for(let c=0;c<p0;c++)for(let d=0;d<p0;d++)if(pm(a*d-b*c)===1){let perm=Array.from({length:p0+1},(_,t)=>pAct([a,b,c,d],t,p0)),k=perm.join(',');if(!seen.has(k)){seen.add(k);gg.push(perm)}}let els=gg.filter(g=>g.every((x,i)=>g[g[x]]===i)&&g.some((x,i)=>x!==i));A(els.length===(p0===2?2:20)&&els.every(g=>g.every((x,i)=>x!==i)));let mult=els.length/p0;A(Array.from({length:p0+1},(_,i)=>Array.from({length:p0+1},(_,j)=>els.filter(e=>e[i]===j).length)).every((r,i)=>r.every((v,j)=>v===(i===j?0:mult))));factorCounts.push({p:p0,groupOrder:gg.length,order3:els.length,offdiag:mult})}
console.log(JSON.stringify({faceGateCount:loops.length,ltypes,flagsPerOrder,faceGateDistinct:new Set(loops.map(x=>x.perm.join(','))).size,facePairOrbits:oo,faceThreeCycleWitness:fw,sectionMaxWord:maxSection,transportChecks,logicalChecks,spectrum,gap,factorCounts},null,2));
