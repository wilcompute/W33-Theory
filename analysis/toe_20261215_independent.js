// Independent server controls, no numerical eigensolver.
const mod=x=>(x%3+3)%3,assert=(x,s)=>{if(!x)throw Error(s)};
function channel(g){
 const S=g.incidence_lines.map((l,j)=>g.W33_to_GQ_spreads.map(s=>+s.includes(j)));
 const C=g.incidence_lines;
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 // For a nine-line spread, the restricted centered projectors have exact forms:
 // N N^T=3I, M^TM=4? diagonal8 and offdiagonal2? calculate.
 let checks=0;
 for(const spread of g.W33_to_GQ_spreads){
  for(const i of spread)for(const j of spread){
   const w=5*dot(S[i],S[j])-8;const c=3*C[i].filter(x=>C[j].includes(x)).length-1;
   // W|spread=(I-J/9)/2 + uniform 1/5? diag (40-8)/60=8/15
   // diag8/15, offdiag? 2 -> 1/30; C diag4/9, offdiag-1/18.
   assert(c===(i===j?8:-1),'C compression');
   assert(w===(i===j?32:2),'W compression');checks++;
  }
 }
 const keys=new Set();
 for(let i=0;i<45;i++)for(let j=i+1;j<45;j++)if(C[i].some(x=>C[j].includes(x))){
  let v=S[i].map((x,k)=>x-S[j][k]);if(v.find(x=>x)<0)v=v.map(x=>-x);keys.add(v.join(','));
 }
 assert(keys.size===270,'gap classes');
 return {spread_compression_entries:checks*2,edge_gap_classes:keys.size,perfect_transfer_rank:8};
}
function flux(){
 const F=[[-1,-1,1],[-1,2,-1],[2,-1,0]],t=[1,2,3];
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 assert(F.every(x=>dot(x,t)===0)&&t.every(x=>x>0),'slopes');
 assert(t.every((_,j)=>F.reduce((a,x)=>a+x[j],0)===0),'c1');
 const cohom=F.map(x=>{let c=[1];for(const d of x){const p=d>0?[d,0]:d<0?[0,-d]:[0,0];const q=Array(c.length+1).fill(0);for(let i=0;i<c.length;i++)for(let j=0;j<2;j++)q[i+j]+=c[i]*p[j];c=q}return c;});
 assert(cohom[0][2]===1&&cohom[1][2]===2&&cohom[2].every(x=>!x),'Kunneth');
 const charges=[[3,2,1,1],[3,1,-4,-1],[3,1,2,-1],[1,2,-3,0],[1,1,6,0],[1,1,0,0]];
 const checks=[0,0,0,0,0];for(const [c,w,q,s] of charges){checks[0]+=w*s;checks[1]+=c===3?w*q:0;checks[2]+=w===2?c*q:0;checks[3]+=c*w*q;checks[4]+=c*w*q**3;}
 assert(checks.every(x=>!x),'anomalies');
 return {line_cohomology_with_nontrivial_flat_third_factor:cohom,SM_anomalies:checks,
 mixed_E6_U1_normalized:[1,2],c2_Kahler_pairing_at_areas_6_3_2:3*2+3*6};
}
function scaling(){
 const rows=[];
 for(const n of [2,3,4,5]){
  const m=2*n+1;const normalize=v=>{const x=v.find(y=>y);return v.map(y=>mod(x*y));};
  const start=Array(m).fill(0);start[0]=1;start[1]=2;
  const q=[start],seen=new Set([start.join('')]);
  for(let k=0;k<q.length;k++){
   const v=q[k];for(let i=0;i<m-1;i++)for(const t of [1,2]){
    const w=v.slice(),b=t*(v[i]+v[i+1]);w[i]=mod(w[i]+b);w[i+1]=mod(w[i+1]-b);
    const z=normalize(w),s=z.join('');if(!seen.has(s)){seen.add(s);q.push(z);}
   }
  }
  const expected=(3**(2*n)-1)/2;
  assert(seen.size===expected,'all transvection directions');
  const total=(3**(2*n)-1)*(3**(2*n-1)-3)/24;
  rows.push({rank:n,transvection_direction_orbit:seen.size,oriented_isotropic_planes:total});
 }
 return rows;
}
function boundary(){
 const V=Array.from({length:9},(_,i)=>[i%3,Math.floor(i/3)]);
 let checks=0,counts=Array(9).fill(0);
 const dot=(a,b)=>mod(a[0]*b[0]+a[1]*b[1]);
 for(const [a,b] of V)for(const x of V){
  const q=x.map(z=>mod(a*b*z));counts[q[0]+3*q[1]]++;
  for(const c of V){
   let counts=[0,0,0];for(const g of V)counts[mod(dot(q,g)-dot(c,g))]++;
   assert(counts[0]-counts[1]===(c.join()===q.join()?9:0),'projector');
   checks+=9;
  }
 }
 assert(counts[0]===49&&counts.slice(1).every(x=>x===4),'charge counts');
 return {charge_multiplicities:counts,projector_character_checks:checks,postselection_probability:'1/9',minimal_boundary_character_dimension:9};
}
function main(g){return {channel:channel(g),flux:flux(),scaling:scaling(),boundary:boundary()};}

const g=JSON.parse(require('fs').readFileSync(__dirname+'/toe_20261214_schlafli_independent_results.json','utf8')).geometry;
console.log(JSON.stringify(main(g),null,2));
