import assert from 'node:assert/strict';
const E=Array.from({length:7},(_,i)=>[1,2,3].map(d=>[i,(i+d)%7])).flat(), n=E.length;
const V=Array.from({length:7},(_,i)=>i);
function stiffness(d){const M=new Int32Array(n*n);for(let a of V){let b=(a+d)%7,c=(a+2*d)%7;let v=E.map(([x,y])=>[[a,b],[b,c],[c,a]].reduce((s,[u,w])=>s+ +(x===u&&y===w)- +(x===w&&y===u),0));for(let i=0;i<n;i++)for(let j=0;j<n;j++)M[i*n+j]+=v[i]*v[j];}return M;}
const G=[1,2,3].map(stiffness),L0=new Int32Array(n*n);
for(let i=0;i<n*n;i++)L0[i]=7*+(Math.floor(i/n)===i%n)-G.reduce((s,g)=>s+g[i],0);
function rank(p){let rows=[],pivots=[],inv=Array.from({length:p},(_,i)=>{for(let k=1;k<p;k++)if(i*k%p===1)return k;return 0;}); const mod=x=>(x%p+p)%p;
function add(v){v=Int32Array.from(v,mod);for(let j=0;j<rows.length;j++){let k=pivots[j],a=v[k];if(a)for(let h=0;h<v.length;h++)v[h]=mod(v[h]-a*rows[j][h]);}let k=v.findIndex(x=>x!==0);if(k<0)return false;let a=inv[v[k]];v=Int32Array.from(v,x=>mod(a*x));rows.push(v);pivots.push(k);return true;}
function bracket(a,b){const c=new Int32Array(n*n);for(let i=0;i<n;i++)for(let j=0;j<n;j++){let s=0;for(let k=0;k<n;k++)s+=a[i*n+k]*b[k*n+j]-b[i*n+k]*a[k*n+j];c[i*n+j]=mod(s);}return c;}
let gens=[L0,...G].map(g=>Int32Array.from(g,mod));gens.forEach(add);for(let i=0;i<rows.length;i++)for(let g of gens)add(bracket(rows[i],g));return rows.length;}
assert.equal(rank(101),21);assert.equal(rank(103),21);
const faces=[];for(let i of V)for(let d of [1,2])faces.push([i,(i+d)%7,(i+3)%7].sort((a,b)=>a-b).join());
// Reconstruction from the two resolvent coefficients: at z=7 the double-residue identifies incident edges,
// at infinity the first off-diagonal coefficient distinguishes a facial wedge.
const incident=(e,f)=>e.reduce((s,x,i)=>s+f.reduce((t,y,j)=>t+(x===y?(-1)**(i+j):0),0),0);
const found=new Set();for(let i=0;i<n;i++)for(let j=0;j<i;j++){if(incident(E[i],E[j])!==0&&L0[i*n+j]===0)found.add([...new Set([...E[i],...E[j]])].sort((a,b)=>a-b).join());}
assert.equal(found.size,14);assert(faces.every(f=>found.has(f)));
console.log(JSON.stringify({lieRanks:{101:rank(101),103:rank(103)},edgePairs:n*(n-1)/2,reconstructedFaces:found.size}));
