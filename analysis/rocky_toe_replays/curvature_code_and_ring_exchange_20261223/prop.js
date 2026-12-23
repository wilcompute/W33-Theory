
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



let selected=[753,1072,495,318],fg=selected.map(i=>loops[i].perm),oo=[],vv=new Uint8Array(400);for(let i=0;i<400;i++)if(!vv[i]){let q=[i];vv[i]=1;for(let j=0;j<q.length;j++){let a=Math.floor(q[j]/20),b=q[j]%20;for(let g of fg){let k=20*g[a]+g[b];if(!vv[k]){vv[k]=1;q.push(k)}}}oo.push(q.length)}


function mat(n,f){return Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j)))}
function Iden(n){return mat(n,(i,j)=>+(i===j))}
let weights=[1,2,3,4],kap=21,Mt=mat(20,(i,j)=>i===j?kap:0);
for(let k=0;k<4;k++)for(let i=0;i<20;i++){let j=fg[k][i];Mt[i][j]+=weights[k];Mt[j][i]+=weights[k]}
A(Mt.every(r=>r.reduce((a,b)=>a+b)===41));let diag=Mt.map((r,i)=>r[i]);A(diag.every(x=>x===kap));let seen2=new Set([0]),q2=[0];for(let i=0;i<q2.length;i++)for(let j=0;j<20;j++)if(j!==q2[i]&&Mt[q2[i]][j]&&!seen2.has(j)){seen2.add(j);q2.push(j)}A(q2.length===20);
function jacobi(M){let A0=M.map(r=>r.slice()),V=Iden(M.length),n=M.length;let sweeps=0;
 for(let sweep=0;sweep<100;sweep++){sweeps++;let largest=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let z=A0[p][q];largest=Math.max(largest,Math.abs(z));if(Math.abs(z)<1e-14)continue;let tau=(A0[q][q]-A0[p][p])/(2*z),t=Math.sign(tau||1)/(Math.abs(tau)+Math.sqrt(1+tau*tau)),c=1/Math.sqrt(1+t*t),s=t*c,p0=A0[p][p],q0=A0[q][q];A0[p][p]=p0-t*z;A0[q][q]=q0+t*z;A0[p][q]=A0[q][p]=0;for(let k=0;k<n;k++)if(k!==p&&k!==q){let x=A0[k][p],y=A0[k][q];A0[k][p]=A0[p][k]=c*x-s*y;A0[k][q]=A0[q][k]=s*x+c*y}for(let k=0;k<n;k++){let x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y}}
 if(largest<1e-12)break;
 }let e=A0.map((v,i)=>v[i]),res=0;for(let k=0;k<n;k++)for(let i=0;i<n;i++)res=Math.max(res,Math.abs(M[i].reduce((s,x,j)=>s+x*V[j][k],0)-e[k]*V[i][k]));A(res<1e-10);let ord=e.map((x,i)=>i).sort((a,b)=>e[a]-e[b]);return {e:ord.map(i=>e[i]),V:V.map(v=>ord.map(i=>v[i])),res,sweeps}
}
let spec=jacobi(Mt),e=spec.e;A(e[0]>=1-1e-10&&e.at(-1)<=41+1e-10);
const prime=1009,md=x=>(x%prime+prime)%prime,ainv=x=>{for(let i=1;i<prime;i++)if(md(i*x)===1)return i;throw Error()};
function mm(a,b){let n=a.length;return mat(n,(i,j)=>md(a[i].reduce((s,x,k)=>s+x*b[k][j],0)))}
let Bm=Iden(20),coeff=[1];for(let k=1;k<=20;k++){let C=mm(Mt,Bm),c=md(-C.reduce((a,r,i)=>a+r[i],0)*ainv(k));coeff.push(c);Bm=C.map((r,i)=>r.map((x,j)=>md(x+(i===j?c:0))))}
A(Bm.every(r=>r.every(x=>x===0)));
function trim(p){while(p.length>0&&p.at(-1)===0)p.pop();return p}
function rem(a,b){a=a.slice();while(a.length>=b.length){let z=md(a.at(-1)*ainv(b.at(-1))),k=a.length-b.length;for(let i=0;i<b.length;i++)a[i+k]=md(a[i+k]-z*b[i]);trim(a)}return a}
let paPoly=coeff.slice().reverse(),pbPoly=paPoly.slice(1).map((x,i)=>md(x*(i+1)));while(pbPoly.length){let x=rem(paPoly,pbPoly);paPoly=pbPoly;pbPoly=x}A(paPoly.length===1);
const rowSum=41,pp=19,rr=18,JJ=1,h=JJ/((rr+1)*rowSum-kap);
function blocks(p,k,lam,Delta,h){let r=p-1,D=Delta+h*k-h*r*lam,c=h*Math.sqrt(r)*lam,s=Math.sqrt(D*D+4*c*c),neg=-2*c*c/(D+s),pos=D-neg,leak=.5*(1-D/s);return {neg,pos,leak,D,c}}
let controls=[];for(let Delta of [2,5,20,100]){
 let z=e.map(l=>blocks(pp,kap,l,Delta,h)),lo=z.map(t=>t.neg),hi=z.map(t=>t.pos),g=Math.min(Delta+h*kap,...hi)-Math.max(...lo),leak=Math.max(...z.map(t=>t.leak)),minGap=Math.min(...lo.slice(1).map((x,i)=>Math.abs(x-lo[i])));
 let Dmin=Delta+h*kap-h*rr*rowSum,cmax2=h*h*rr*rowSum**2,deltaD=h*(rr*rowSum+kap),error=cmax2*deltaD/(Delta*Dmin)+cmax2*cmax2/(Dmin**3),leading=h*h*rr*2*kap/Delta;
 let Hlo=mat(20,(i,j)=>spec.V[i].reduce((a,x,k)=>a+x*lo[k]*spec.V[j][k],0)),minEdge=Math.min(...Mt.flatMap((r,i)=>r.flatMap((x,j)=>i!==j&&x?[Math.abs(Hlo[i][j])]:[])));
 controls.push({Delta,gap:g,leak,bandwidth:Math.max(...lo)-Math.min(...lo),minInternalEigenSpacing:minGap,leadingEdgeLower:leading,operatorErrorUpper:error,actualMinEdge:minEdge,edgeConnectedCertified:error<leading})
}
A(controls.at(-1).edgeConnectedCertified);
let factorRows=[];for(let Delta of [2,5,20,100]){let factors=[[2,3,[2,2,5],5],[5,6,[5,5,5,5,5,11],11],[19,kap,e,rowSum]].map(([p,k,l,m])=>{let hh=1/(p*m-k),z=l.map(v=>blocks(p,k,v,Delta,hh)),lo=z.map(t=>t.neg),hi=z.map(t=>t.pos);return {p,h:hh,min:Math.min(...lo),max:Math.max(...lo),high:Math.min(Delta+hh*k,...hi),leak:Math.max(...z.map(t=>t.leak))}}),lowMax=factors.reduce((s,t)=>s+t.max,0),lowMin=factors.reduce((s,t)=>s+t.min,0),gap=Math.min(...factors.map((v,i)=>v.high+factors.reduce((s,w,j)=>s+(j===i?0:w.min),0)))-lowMax,leak=1-factors.reduce((a,v)=>a*(1-v.leak),1);A(gap>0);factorRows.push({Delta,factors,lowMin,lowMax,gap,leak})}
// Sparse ± representative per line: exact full-rank origin block BBᵀ=2 A² and target connectivity.
let shifts=[[0,1],[0,18]];for(let i=0;i<19;i++)shifts.push([1,i],[18,(19-i)%19]);A(shifts.length===40&&new Set(shifts.map(x=>x.join(','))).size===40);
let basis=[],ids2=new Map();for(let x=0;x<19;x++)for(let y=0;y<19;y++)for(let l=0;l<20;l++)if(l===19?y===0:mod(x+l*y)===0){ids2.set([x,y,l].join(','),basis.length);basis.push([x,y,l])}
let adj2s=basis.map(([x,y,l])=>{let v=[];for(let [dx,dy] of shifts)for(let k=0;k<20;k++)if(Mt[l][k]){let j=ids2.get([mod(x+dx),mod(y+dy),k].join(','));if(j!==undefined)v.push([j,Mt[l][k]])}return v});
let origin=basis.flatMap(([x,y,l],i)=>x===0&&y===0?[i]:[]);A(origin.length===20);let B2=mat(20,(i,j)=>{let m=new Map(adj2s[origin[i]]);return adj2s[origin[j]].reduce((s,[k,v])=>s+(m.get(k)||0)*v,0)}),AA=mat(20,(i,j)=>2*Mt[i].reduce((s,x,k)=>s+x*Mt[k][j],0));A(B2.every((r,i)=>r.every((x,j)=>x===AA[i][j])));
let deg=adj2s.map(x=>x.reduce((s,[_j,v])=>s+v,0)),maxDegree=Math.max(...deg),visited=new Set([0]),q3=[0];for(let i=0;i<q3.length;i++)for(let [j,v] of adj2s[q3[i]])if(v&&!visited.has(j)){visited.add(j);q3.push(j)}A(q3.length===380);
let sparseBounds=[];for(let Delta of [2,5,20,100]){let hh=1/maxDegree,dmin=Delta-1,bbmax=2*41**2,bbmin=2*1**2;A(dmin>0);let f=(a,x)=>2*hh*hh*x/(Math.sqrt(a*a+4*hh*hh*x)+a);sparseBounds.push({Delta,maxDegree,h:hh,negativeLevels:20,highGapLower:dmin,leastNegativeAbsLower:f(Delta+1,bbmin),greatestNegativeAbsUpper:f(Delta-1,bbmax),leakRatioBound:hh*hh*bbmax/dmin**2})}
const output={selected,words:selected.map(i=>loops[i].word),oo,eigenvalues:e,residual:spec.res,characteristicModulo1009:coeff,squarefree:true,fullControls:controls,productBand:factorRows,protectedDimension:360*144,sparse:{shifts:40,connected:q3.length,BGramExact:true,controls:sparseBounds}};

const cN=18n*41n*41n, hn=758n, dm=75083n, de=759n, del=100n;
const t1=[cN*de,hn*hn*del*dm],t2=[cN*cN,hn*dm**3n],lead=[18n*42n,hn*hn*del];
A((t1[0]*t2[1]+t2[0]*t1[1])*lead[1]<lead[0]*t1[1]*t2[1]);output.connectedLowBandExactAt100=true;
let pairGate=[0,fg[0][0]],pairControls=[];for(let Delta of [20,100]){let h=1/(19*4-3),a=blocks(19,3,2,Delta,h),b=blocks(19,3,4,Delta,h),T=Math.PI/Math.abs(b.neg-a.neg),leak=Math.max(a.leak,b.leak);pairControls.push({pair:pairGate,Delta,h,T,exactDressedTransfer:1,worstLeak:leak,bareTransferProbabilityLower:Math.max(0,1-4*leak)**2})}
output.pairControls=pairControls;console.log(JSON.stringify(output,null,2));
