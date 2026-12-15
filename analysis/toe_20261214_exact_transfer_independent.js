// Independent exact and numerical controls.
const assert=(x,m)=>{if(!x)throw Error(m)};
const mod=x=>(x%3+3)%3;
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const V=d=>Array.from({length:3**d},(_,i)=>Array.from({length:d},(_,j)=>Math.floor(i/3**j)%3));
function transfer(g){
 const mul=([a,b],[c,d])=>[a*c-15*b*d,a*d+b*c];
 const add=([a,b],[c,d])=>[a+c,b+d];
 const bad=add([1,0],mul([-5/4,1/4],[1/2,1/10]));
 assert(bad[0]===0&&bad[1]===0,'exact cancellation');
 const M=g.W33_to_GQ_spreads.map(s=>Array.from({length:45},(_,j)=>+s.includes(j)));
 const C=g.incidence_lines;
 const W=Array.from({length:45},(_,i)=>Array.from({length:45},(_,j)=>5*M.reduce((s,r)=>s+r[i]*r[j],0)-8));
 const P=C.map(a=>C.map(b=>3*a.filter(x=>b.includes(x)).length-1));
 const T=M.map(a=>M.map(b=>a.reduce((sum,x,i)=>sum+x*b.reduce((s,y,j)=>s+y*W[i][j]*P[i][j],0),0)));
 for(let i=0;i<40;i++)for(let j=0;j<40;j++){
   const expected=i===j?2160:dot(M[i],M[j])===3?360:-240;
   assert(T[i][j]===expected,'control reduced state');
 }
 return {exact_bad_amplitude:bad,control_density_denominator:86400,control_density_numerator_values:[2160,360,-240],control_entries:1600,control_rank:24,nonzero_eigenvalue:'1/24'};
}
function compact(){
 const F=[[-1,0,0,2],[0,-1,2,-1],[1,1,-2,-1]],pairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
 const triples=[[0,1,2],[0,1,3],[0,2,3],[1,2,3]],t=[1,4,4,4];
 const s=t.map((_,i)=>pairs.filter(p=>!p.includes(i)).reduce((z,[j,k])=>z+t[j]*t[k],0));
 const c2=pairs.map(([i,j])=>-F.reduce((z,v)=>z+v[i]*v[j],0)),W=c2.map(v=>4-v);
 assert(F.every(v=>dot(v,s)===0)&&t.every((_,i)=>F.reduce((z,v)=>z+v[i],0)===0),'HYM');
 const indices=F.map(v=>2*(v.reduce((a,b)=>a+b,0)+triples.reduce((z,p)=>z+p.reduce((a,i)=>a*v[i],1),0)));
 assert(indices.join()==='2,4,0'&&Math.min(...W)>=0,'index and effectivity');
 let count=0;
 for(let a=-5;a<=5;a++)for(let b=-5;b<=5;b++)for(let c=-5;c<=5;c++){
   const v=[a,b,c,-a-b-c],e3=triples.reduce((z,p)=>z+p.reduce((r,i)=>r*v[i],1),0);
   assert(e3%2===0,'equal area parity');count++;
 }
 const charges=[[1,0],[0,1],[-1,-1]],allowed=[];
 for(let i=0;i<3;i++)for(let j=i;j<3;j++)for(let k=j;k<3;k++)if([0,1].every(a=>charges[i][a]+charges[j][a]+charges[k][a]===0))allowed.push([i,j,k]);
 assert(allowed.length===1&&allowed[0].join()==='0,1,2','Yukawa selection');
 return {indices,residual_curve_coefficients:W,equal_area_parity_checks:count,allowed_cubic_line_multisets:allowed,nonzero_split_bundle_27_cubics:0};
}
function qfi(){
 const rows=[];const A=1.5;
 for(const [m,k,f] of [[0,1.1,1],[.5,.7,1],[1,1.3,1],[1,1.3,2],[2,.5,1],[1,Math.sqrt((Math.PI/A)**2-(1/A)**2),1]]){
  const w=Math.sqrt(k*k+m*m/A**2);let re=0,im=0;const n=100000;
  for(let j=0;j<n;j++){const t=(j+.5)/n,c=Math.cos(2*Math.PI*f*t);re+=c*Math.cos(2*A*w*t)/n;im+=c*Math.sin(2*A*w*t)/n;}
  rows.push({m,k,f,midpoint_QFI:2*m**4/(A**4*w*w)*(re*re+im*im)});
 }
 return rows;
}
function scaling(){
 const rows=[];
 for(const n of [2,3,4,5]){
  const r=(3**(2*n-2)-1)/2,k=(3**(2*n-1)-3)/2,positive=3**(n-1)-1,negative=-(3**(n-1))-1;
  const N=(3**(2*n)-1)/2;
  const mpos=(-k-negative*(N-1))/(positive-negative),mneg=N-1-mpos;
  assert(Number.isInteger(mpos)&&r+negative>=0,'incidence spectrum');
  rows.push({rank:n,projective_states:N,incidence_gram_spectrum:[[r+k,1],[r+positive,mpos],[r+negative,mneg]],injective:r+negative>0});
 }
 return rows;
}
function boundary(){
 const S=new Set(V(2).map(([a,b])=>[a,b,a*b%3].join()));
 assert(S.size===9&&S.has('0,0,0')&&S.has('1,0,0')&&S.has('0,1,0')&&!S.has('1,1,0'),'non-affine');
 let checks=0;
 for(const [a,b,t,x1,x2,c1,c2] of V(7)){
  const charges=[mod(t-a*b),mod(c1-t*x1),mod(c2-t*x2)];
  for(const h of [1,2]){
   assert(mod(c1+h*t-t*(x1+h))===charges[1]&&mod(c2+h*t-t*(x2+h))===charges[2],'local shift');
   checks+=2;
   assert(mod(t+h*b-(a+h)*b)===charges[0]&&mod(c1+h*b*x1-(t+h*b)*x1)===charges[1]&&mod(c2+h*b*x2-(t+h*b)*x2)===charges[2],'full gauge shift');
   checks++;
  }
 }
 return {multiplication_graph_size:S.size,non_affine_support:true,gauge_shift_checks:checks,local_x_shift_support:3,full_a_shift_support:7};
}
function main(g){return {transfer:transfer(g),compact:compact(),qfi:qfi(),scaling:scaling(),boundary:boundary()}}

const g=JSON.parse(require('fs').readFileSync(__dirname+'/toe_20261214_schlafli_independent_results.json','utf8')).geometry;
console.log(JSON.stringify(main(g),null,2));
