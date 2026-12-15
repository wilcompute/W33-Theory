// Verify quartic resource injection for the six-qutrit W33 phase polynomial.
const mod=x=>(x%3+3)%3;
const V=Array.from({length:729},(_,j)=>Array.from({length:6},(_,i)=>Math.floor(j/3**i)%3));
const f=x=>mod(x[0]*x[1]*(x[2]*x[4]+x[3]*x[5]));
const monomials=[[0,1,2,4],[0,1,3,5]];
const counts={};let checked=0;
for(const m of V){
 const terms=new Map();
 for(const indices of monomials)for(let mask=0;mask<15;mask++){
  const keep=indices.filter((_,i)=>mask&(1<<i));
  const coeff=mod(-indices.filter((_,i)=>!(mask&(1<<i))).reduce((c,j)=>c*m[j],1));
  const key=keep.join(',');
  terms.set(key,mod((terms.get(key)||0)+coeff));
 }
 const ts=[...terms].filter(([,c])=>c).map(([k,c])=>[k?k.split(',').map(Number):[],c]);
 const degree=Math.max(0,...ts.map(([k])=>k.length));counts[degree]=(counts[degree]||0)+1;
 for(const x of V){
  const y=x.map((a,i)=>mod(a+m[i]));
  const correction=ts.reduce((s,[ix,c])=>s+c*ix.reduce((p,j)=>p*x[j],1),0);
  if(mod(f(y)+correction-f(x)))throw Error('phase injection');
  checked++;
 }
}
const result={measurement_outcomes:729,input_basis_states:729,exact_phase_checks:checked,correction_degree_histogram:counts};
if(typeof process!=='undefined')console.log(JSON.stringify(result,null,2));
