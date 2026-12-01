function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),ok=(x,m)=>{if(!x)throw Error(m)},bits=x=>{let n=0;while(x){x&=x-1;n++}return n},perms=a=>a.length?a.flatMap((v,i)=>perms(a.filter((_,j)=>i!==j)).map(x=>[v,...x])):[[]],sign=p=>(-1)**sum(p.map((x,i)=>p.slice(i+1).filter(y=>y<x).length));
function bil(m,a,b){if(!(m&(1<<b)))return null;let s=(-1)**bits(m&((1<<b)-1));m^=1<<b;if(m&(1<<a))return null;s*=(-1)**bits(m&((1<<a)-1));return [m|(1<<a),s]}
function add(v,m,x){let y=(v.get(m)||0)+x;if(y)v.set(m,y);else v.delete(m)}
function op(v,a,b){let w=new Map;for(const [m,c] of v){let r=bil(m,a,b);if(r)add(w,r[0],c*r[1])}return w}
function accum(v,w,k=1){for(const [m,c] of w)add(v,m,k*c);return v}
function equal(a,b){return a.size===b.size&&[...a].every(([m,c])=>b.get(m)===c)}
const rows=[];
for(const N of [2,3,4]){let basis=I(2**(2*N)).filter(m=>bits(m)===N),checks=0;for(const m of basis)for(const a of I(N))for(const b of I(N))for(const i of I(N))for(const j of I(N)){let v=new Map([[m,1]]),L=accum(op(op(v,i,N+j),a,b),op(op(v,a,b),i,N+j),-1),R=a===i?new Map():new Map();if(b===i)R=op(v,a,N+j);ok(equal(L,R),"left covariance");let q=accum(op(op(v,i,N+j),N+a,N+b),op(op(v,N+a,N+b),i,N+j),-1),r=a===j?accum(new Map(),op(v,i,N+b),-1):new Map();ok(equal(q,r),"right covariance");checks+=2}
let det=new Map;for(const p of perms(I(N))){let v=new Map([[((1<<N)-1)<<N,1]]);for(let i=N-1;i>=0;i--)v=op(v,i,N+p[i]);accum(det,v,sign(p))}let fact=I(N).reduce((s,i)=>s*(i+1),1);ok(det.size===1&&Math.abs(det.get((1<<N)-1))===fact,"det");
 // two-site color-singlet matter/rishon transfer: explicit 4N-mode Fock state; local gauge generators at each site.
 // modes left rishon, left matter, right rishon, right matter; T maps left matter->left rishon and right rishon->right matter.
 let v=new Map([[(((1<<N)-1)<<N)|(((1<<N)-1)<<(2*N)),1]]),norms=[1],trans=[];
 for(let k=1;k<=N;k++){let w=new Map;for(let i=0;i<N;i++)for(let j=0;j<N;j++)accum(w,op(op(v,i,N+i),3*N+j,2*N+j));let nn=sum([...w.values()].map(x=>x*x));trans.push(Math.sqrt(nn/norms.at(-1)));norms.push(nn);
 for(let site of [0,2*N])for(let a=0;a<N;a++)for(let b=0;b<N;b++){let test=accum(op(w,site+a,site+b),op(w,site+N+a,site+N+b));if(a===b)accum(test,w,-1);ok(test.size===0,"singlet")}v=w}
 ok(trans.every((x,i)=>Math.abs(x-(N-i)*(i+1))<1e-10),"baryon amplitude");
 rows.push({N,link_dimension:basis.length,covariance_checks:checks,determinant_matrix_element:det.get((1<<N)-1),singlet_transfer_amplitudes:trans,virtual_baryon_coefficient:fact**2})
}
return rows
}
console.log(JSON.stringify(run(),null,2));
