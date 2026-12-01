function verify(){
const N=12,zero=()=>Array(N+1).fill(0n),mul=(a,b)=>{const c=zero();for(let i=0;i<=N;i++)for(let j=0;i+j<=N;j++)c[i+j]+=a[i]*b[j];return c},one=()=>{let a=zero();a[0]=1n;return a},pow=(a,k)=>{let r=one();for(let j=0;j<k;j++)r=mul(r,a);return r};
function invprod(k){let a=one();for(let n=1;n<=N;n++)for(let j=0;j<k;j++)for(let i=n;i<=N;i++)a[i]+=a[i-n];return a}
const d3=invprod(3), ch=j=>{let a=zero();for(let m=-10;m<=10;m++){const e=6*m*m+(j+1)*m;if(e>=0&&e<=N)a[e]+=BigInt(j+1+12*m)}return mul(a,d3)},shift=(a,k)=>{let b=zero();for(let i=k;i<=N;i++)b[i]=a[i-k];return b};
const c0=ch(0),c2=ch(2),c4=ch(4),f=zero();
// sum over all parent even j sectors. h_0=0,h_2=1/3,h_4=1.
let branch=[];
for(let i=0;i<81;i++){const w=Array.from({length:4},(_,j)=>2*(Math.floor(i/3**j)%3)),tw=w.filter(x=>x===2).length,four=w.filter(x=>x===4).length,m=tw===0?1:tw===3?2:0;if(!m)continue;let a=one();for(const j of w)a=mul(a,j===0?c0:j===2?c2:c4);a=shift(a,four+tw/3);for(let k=0;k<=N;k++)f[k]+=BigInt(m)*a[k];branch.push({w,m,h:four+tw/3})}
const e4=zero();e4[0]=1n;for(let i=1;i<=N;i++)for(let j=1;j<=i;j++)if(i%j===0)e4[i]+=240n*BigInt(j)**3n;
const target=mul(e4,invprod(8));if(!f.every((x,i)=>x===target[i]))throw Error("character mismatch");
const tuple=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3)),mod=x=>((x%3)+3)%3,wt=x=>x.filter(Boolean).length,iso=tuple(4).filter(x=>wt(x)===3),planes=new Map;for(const a of iso)for(const b of iso){if(b.every((x,i)=>x===a[i])||b.every((x,i)=>x===2*a[i]%3))continue;const p=tuple(2).map(([x,y])=>a.map((u,i)=>mod(x*u+y*b[i])));if(p.every(x=>wt(x)===0||wt(x)===3))planes.set(p.map(x=>x.join("")).sort().join("|"),p)}
if(planes.size!==8)throw Error("plane count");
const masks=[...planes.values()].map(p=>{let counts=Array(4).fill(0);for(const x of p)if(wt(x))counts[x.indexOf(0)]++;return counts});if(!masks.every(x=>x.join()==="2,2,2,2"))throw Error("same branching");
return {grade_max:N,coefficients:f.map(String),target:target.map(String),branching_by_lowest_weight:branch.reduce((d,x)=>{d[x.h]=(d[x.h]||0)+x.m;return d},{}),grade_one_decomposition:{parent_currents:12,boson_extension:20,tetracode_glue:216,total:248},tetracode_planes:planes.size,branching_identical_for_all:true}
}
console.log(JSON.stringify(verify(),null,2));
