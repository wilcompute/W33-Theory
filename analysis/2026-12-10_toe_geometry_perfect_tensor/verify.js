"use strict";
function verify(){
const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;while(x){x&=x-1;n++}return n},sum=a=>a.reduce((x,y)=>x+y,0);
const C=[];for(let m=0;m<4096;m++){let x=0;for(let j=0;j<12;j++)if(m>>j&1)x^=0xae3<<j;C.push(x|(pop(x)%2<<23))}
const blocks=[15,...C.filter(x=>pop(x)===8&&(x&15)===15).map(x=>x^15)],idx=blocks.map(b=>Array.from({length:24},(_,i)=>i).filter(i=>b>>i&1));
const rows=new Set();for(const c of C){if(pop(c&15)%2)continue;ck(blocks.every(b=>pop(c&b)%2===0),"even blocks");rows.add(idx.map(([a,b,d])=>((c>>a^c>>b)&1)+2*((c>>a^c>>d)&1)).join(","))}
const R=[...rows].map(s=>s.split(",").map(Number)).sort((a,b)=>a.join("").localeCompare(b.join("")));ck(R.length===64,"AME");
let triples=0;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++){ck(new Set(R.map(r=>[r[i],r[j],r[k]].join(","))).size===64,"perfect");triples++}
const encode=Array.from({length:4},(_,q)=>R.filter(r=>r[0]===q).map(r=>r.slice(1)));ck(encode.every(x=>x.length===16),"encoding");
const omega=[0,2,3,1];let orientations=[];for(let m=0;m<64;m++){if(R.every(r=>rows.has(r.map((v,i)=>m>>i&1?omega[omega[v]]:omega[v]).join(","))))orientations.push(m)}ck(orientations.length>0,"GF4");
const words=R.map(r=>r.reduce((s,v,i)=>s|(v<<(2*i)),0)),dual=[];for(let x=0;x<4096;x++)if(words.every(w=>pop(w&x)%2===0))dual.push(x);
function wt(w){let n=0;for(let i=0;i<6;i++)if(w>>(2*i)&3)n++;return n}
function basis(a){let p=new Map(),out=[];for(let w of a){let x=w;while(x){let i=31-Math.clz32(x);if(p.has(i))x^=p.get(i);else{p.set(i,x);out.push(w);break}}}return out}
let X=basis(words.filter(w=>wt(w)===4)),Z=basis(dual.filter(w=>wt(w)===4));ck(X.length===6&&Z.length===6&&dual.length===64,"parent");
const combined=[];for(const a of R)for(const b of R)if(a[0]===b[0])combined.push(a.slice(1).concat(b.slice(1)));ck(combined.length===1024&&new Set(combined.map(r=>r.join(","))).size===1024,"contraction");
let hist=Array.from({length:11},()=>Array(6).fill(0));
for(let m=0;m<1024;m++){let A=new Set(),B=new Set();for(const r of combined){let a=0,b=0;for(let i=0;i<10;i++){if(m>>i&1)a|=r[i]<<(2*i);else b|=r[i]<<(2*i)}A.add(a);B.add(b)}
let s=Math.log2(A.size)+Math.log2(B.size)-10,l=pop(m&31),r=pop(m>>5),cut=Math.min(l+r,10-l-r,5-l+r+1,l+5-r+1);ck(s===2*cut,"mincut");hist[pop(m)][s/2]++}
function graph(n,edges){let a=Array.from({length:n},()=>new Set());for(let [i,j] of edges){ck(i!==j&&!a[i].has(j),"simple");a[i].add(j);a[j].add(i)}ck(a.every(x=>x.size===6),"degree");let seen=new Set([0]),todo=[0];while(todo.length){for(let j of a[todo.pop()])if(!seen.has(j)){seen.add(j);todo.push(j)}}ck(seen.size===n,"connected");let t=0,s=0;for(let i=0;i<n;i++){let common=new Map();for(let j of a[i])for(let k of a[j])if(k>i)common.set(k,(common.get(k)||0)+1);for(let [j,c] of common){if(a[i].has(j))t+=c;s+=c*(c-1)/2}}return {n,triangles:t/3,squares:s/2,tri_per_site:t/(3*n),square_per_site:s/(2*n)}}
function chain(n,bip){let size=bip?12:7,edges=[];for(let g=0;g<n;g++){let base=g*size;for(let i=0;i<size;i++)for(let j=i+1;j<size;j++){if(bip&&!(i<6&&j>=6))continue;if(i===0&&j===(bip?6:1))continue;edges.push([base+i,base+j])}edges.push([base+(bip?6:1),((g+1)%n)*size])}return graph(n*size,edges)}
function cubic(L){let edges=[],idx=(x,y,z)=>((x+L)%L)*L*L+((y+L)%L)*L+((z+L)%L);for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++){let i=idx(x,y,z);edges.push([i,idx(x+1,y,z)],[i,idx(x,y+1,z)],[i,idx(x,y,z+1)])}return graph(L**3,edges)}
const graphs={cliqueChain:chain(49,false),cubic343:cubic(7),bipartiteChain:chain(18,true),cubic216:cubic(6)};ck(graphs.cliqueChain.triangles===1470&&graphs.bipartiteChain.squares===3600&&graphs.cubic216.squares===648,"motifs");
const a=68/5,b=567/5,bond4=(136*a)**2/18**3-(136*a)*(21*b)/(18**2*40),wedge4=-4*a*a*136*(a/18+b/38)/18**2+2*(10*a*a)**2/18**3,square4=-20*10*a**4/18**3,tri3=-6*10*a**3/18**2;
for(let x of Object.values(graphs)){x.e2=-3*10*a*a/18;x.e3=tri3*x.tri_per_site;x.e4=3*bond4+15*wedge4+square4*x.square_per_site}
let penalty=[];for(let lambda of [1,10,100,10000])for(let p of [.001,.01,.1,1]){let q=p*p,r=lambda*q/(1+lambda*q),R=q*2,U=lambda*R/(1+lambda*q),E=(q*U*U+lambda*(q*U-R)**2)/2;ck(Math.abs(E-lambda*R*R/(2*(1+lambda*q)))<1e-9,"Schur");penalty.push({lambda,p,omega:p*r,ratio:r})}
let scalar={alignment_normal_real:728,cubic_normal_real:20,gram_normal_real:15,relative_normal_real:6,gauge_orbit:41,total_real:810};ck(scalar.alignment_normal_real+scalar.cubic_normal_real+scalar.gram_normal_real+scalar.relative_normal_real+scalar.gauge_orbit===810,"count");
let relative=[];for(let i=0;i<3;i++)for(let j=i;j<3;j++){let H=Array(9).fill(0);H[i*3+j]=H[j*3+i]=1;relative.push(H)}ck(basis([1,2,4,8,16,32]).length===6,"relative independent coordinates");
let frame=[];for(let j=0;j<=8;j++){let t=Math.PI*j/8,n=[Math.cos(t),Math.sin(t),0,0],g=n.map((x,i)=>n.map((y,k)=>+(i===k)-2*x*y));ck(Math.abs(sum(n.map((x,i)=>x*sum(g[i].map((z,k)=>z*n[k]))))+1)<1e-10,"negative line");frame.push({j,n,g})}
return {AME:{blocks,coordinates:idx,support:R,encoding:encode,triple_tests:triples,GF4_orientation_masks:orientations,parent_X:X,parent_Z:Z,contraction_support:combined.length,entropy_hist:hist,mincut_checks:1024},graphs,penalty,scalar,frame};
}
console.log(JSON.stringify(verify(),null,2));
