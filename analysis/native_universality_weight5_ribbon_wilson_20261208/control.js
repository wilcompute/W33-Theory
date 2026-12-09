function control(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m||"assert")},norm=a=>Math.sqrt(dot(a,a)),outer=(a,b)=>a.map(x=>b.map(y=>x*y)),mul=(A,B)=>A.map(r=>B[0].map((_,j)=>sum(r.map((x,k)=>x*B[k][j])))),I=n=>R(n).map(i=>R(n).map(j=>+(i===j)));
let N=6,words=[];for(let i=0;i<N;i++){let a=R(N).map(j=>j===i?2:0);words.push(a)}for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)words.push(R(N).map(k=>+(k===i||k===j)));
let pairs=R(N).flatMap(i=>R(N).filter(j=>j>i).map(j=>[i,j])),cups=pairs.map(([i,j])=>words.map(a=>a.every((v,k)=>k===i||k===j||v===0)&&a[i]+a[j]===2?(a[i]===1?-1:1)/Math.sqrt(3):0));
let gram=cups.map(a=>cups.map(b=>dot(a,b))),err=0;for(let i of R(15))for(let j of R(15))err=Math.max(err,Math.abs(gram[i][j]-(i===j?1:pairs[i].some(x=>pairs[j].includes(x))?1/3:0)));assert(err<1e-12);
let basis=[];for(let v of cups){let w=v.slice();for(let b of basis){let c=dot(w,b);w=w.map((x,i)=>x-c*b[i])}let n=norm(w);assert(n>1e-6);basis.push(w.map(x=>x/n))}
let a=[1,-1,0].map(x=>x/Math.sqrt(2)),b=[1,1,-2].map(x=>x/Math.sqrt(6)),code=[a,b].flatMap(x=>[a,b].map(y=>words.map(w=>{let i=w.slice(0,3).indexOf(1),j=w.slice(3).indexOf(1);return i>=0&&j>=0?x[i]*y[j]:0})));
let cr=0;for(let v of code){let p=basis.reduce((s,b)=>s+dot(v,b)**2,0);cr=Math.max(cr,Math.abs(p-1))}assert(cr<1e-12);
// native exact CZ via reflection about product of two antisymmetric difference vectors? project cup onto code: cross pair cup overlap = -x_i y_j/sqrt3.
// single-block exchange swap matrices restricted one-deficit highest space.
let swap=(i,j)=>[a,b].map(x=>[a,b].map(y=>dot(x,y.map((v,k)=>k===i?y[j]:k===j?y[i]:v))));
let X=swap(0,1),Y=swap(1,2),comm=mul(X,Y).map((r,i)=>r.map((x,j)=>x-mul(Y,X)[i][j]));assert(norm(comm.flat())>1);
// Full Lie closure on 15-dimensional highest-weight block using rational nonorthogonal basis: P_i coordinate matrix e_i * Gram row. Scale by3.
// track complex type parity (real skew vs i times real); modular elimination over 101.
let p=101,mod=x=>(x%p+p)%p,inv=x=>{let r=1;for(let i=0;i<p-2;i++)r=mod(r*x);return r},D=15;
let gens=R(D).map(i=>R(D*D).map(k=>Math.floor(k/D)===i?Math.round(3*gram[i][k%D]):0)),B=[new Map(),new Map()],queue=[];
function add(v,t){for(let i=0;i<v.length;i++){let x=mod(v[i]);if(!x)continue;let b=B[t].get(i);if(b){for(let j=i;j<v.length;j++)v[j]=mod(v[j]-x*b[j]);}else{let a=inv(x);for(let j=i;j<v.length;j++)v[j]=mod(v[j]*a);B[t].set(i,v);queue.push([v,t]);return}}}
for(let g of gens)add(g.slice(),1);for(let q=0;q<queue.length&&queue.length<D*D;q++){let [v,t]=queue[q];for(let g of gens){let w=R(D*D).map(k=>{let i=Math.floor(k/D),j=k%D;return mod(sum(R(D).map(l=>v[i*D+l]*g[l*D+j]-g[i*D+l]*v[l*D+j])))});add(w,1-t);if(queue.length===D*D)break}}assert(queue.length===225);
// actual W33 path six vertices connected with triples adjacent; SWAP routing supports all pairs.
let mod3=x=>(x%3+3)%3,pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),u=v.find(x=>x);return v.map(x=>mod3(x*u)).join("")}))].map(s=>s.split("").map(Number)),adj=(a,b)=>mod3(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])===0;
let path=[0];while(path.length<6)path.push(pts.findIndex((a,i)=>!path.includes(i)&&adj(a,pts[path.at(-1)])));assert(path.every(i=>i>=0));
return {gramResidual:err,codeProjectionResidual:cr,gramEigenvalues:[{v:11/3,m:1},{v:5/3,m:5},{v:1/3,m:9}],lieRanks:{real:B[0].size,imaginary:B[1].size,total:queue.length},singleBlockSwaps:[X,Y],singleBlockCommutatorNorm:norm(comm.flat()),W33path:path.map(i=>pts[i].join(""))}
}
console.log(JSON.stringify(control(),null,2));
