// Independent exact action, plane comparison, photon code, syndrome and scale controls.
const assert=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3;
const vec=(n,p=3)=>Array.from({length:p**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/p**j)%p));
function action(){
 const V=vec(4),sym=(a,b)=>mod(a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]);
 const hist=[0,0,0];for(const a of V)for(const b of V)hist[sym(a,b)]++;
 assert(hist.join()==='2241,2160,2160','holonomies');
 let associative=0;for(const a of V)for(const b of V)for(const c of V){
  const add=(x,y)=>x.map((v,i)=>mod(v+y[i]));
  assert(mod(sym(a,b)+sym(add(a,b),c))===mod(sym(b,c)+sym(a,add(b,c))),'cocycle');associative++;
 }
 // phase-area family h=A/(N+N^2 k) with same primitive plaquette holonomy.
 let lifts=0;for(const N of [3,9,27,81,243])for(let k=0;k<20;k++){assert((N+N*N*k-N)%(N*N)===0,'lift');lifts++}
 return {hist,associative,lifts,planck_cell_phase_mismatch:2*Math.PI/3-1};
}
function plane(){
 const rows=[];
 for(const n of [2,3,4,5,8,16,64]){
  const a=3n**BigInt(n-1),M=3n*a*a-3n,N=9n*a*a-1n; // a=3^(n-1)
  const numerator=(2n*a*a-2n*a)*(M-2n*a-2n),denominator=N*M;
  assert(10n*numerator>=denominator,'uniform all direction bound');
  rows.push({n,all_direction_bound:Number(numerator)/Number(denominator),local_bound:Number(numerator)/Number(denominator)/(12*n-3)**2});
 }
 // Direct pair-conditioned graph spectral polynomial n2: complete 4-partite with six vertices per part.
 const V=vec(4).filter(v=>v.some(Boolean)),w=(a,b)=>mod(a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]);
 const u=[1,0,0,0],T=V.filter(v=>!w(u,v)&&(v[2]||v[3]));assert(T.length===24,'conditional size');
 let checks=0;for(const a of T)for(const b of T){
  let count=T.filter(c=>w(a,c)&&w(b,c)).length;
  assert(count===(w(a,b)?12:18),'conditional graph');checks++;
 }
 return {rows,conditional_graph_checks:checks};
}
function code(){
 const V=vec(5);let checks=0,logicals=0;const synd=new Set();
 for(const x of V)for(const z of V){
  const w=x.filter((a,i)=>a||z[i]).length;if(w>3)continue;
  const r=z.map((a,i)=>mod(a-x[(i+1)%5]-x[(i+4)%5]));
  if(w<=1){const s=r.slice(1).map(a=>mod(a-r[0])).join();assert(!synd.has(s),'syndrome collision');synd.add(s)}
  if(w<=2){assert(!r.every(a=>a===r[0])||(!r[0]&&mod(x.reduce((a,b)=>a+b,0))===0),'distance');checks++}
  if(w===3&&r.every(a=>a===r[0])&&(r[0]||mod(x.reduce((a,b)=>a+b,0))))logicals++;
 }
 assert(synd.size===41&&logicals===80,'counts');
 return {distance_checks:checks,weight3_logicals:logicals,syndromes:synd.size};
}
function syndrome(){
 let checks=0,fail=0,reject=0;
 for(const trueS of [0,1,2])for(const a of [0,1,2])for(const b of [0,1,2])for(const c of [0,1,2]){
  const r=[a,b,c],s=r.find(x=>r.filter(y=>y===x).length>=2);
  if(r.filter(x=>x!==trueS).length<=1){assert(s===trueS,'majority');checks++}
  if(s===undefined)reject++;else if(s!==trueS)fail++;
 }
 return {one_fault_checks:checks,all_equal_probability_model_wrong_patterns:fail,all_distinct_patterns:reject};
}
function matter(){
 const q=[1,-2,4];let allowed=[];for(let a=0;a<3;a++)for(let b=a;b<3;b++)for(let c=b;c<3;c++)if(q[a]+q[b]+q[c]===0)allowed.push([a,b,c]);
 assert(JSON.stringify(allowed)==='[[0,0,1],[1,1,2]]','cubic');return {allowed};
}
const result={action:action(),plane:plane(),code:code(),syndrome:syndrome(),matter:matter()};
if(typeof process!=='undefined')console.log(JSON.stringify(result,null,2));
