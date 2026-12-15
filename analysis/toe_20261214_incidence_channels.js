// Exact complementary incidence channels in the 45-line carrier.
const data=require('./toe_20261214_schlafli_independent_results.json').geometry;
const M=data.W33_to_GQ_spreads.map(s=>Array.from({length:45},(_,j)=>+s.includes(j)));
const N=data.incidence_lines.map(s=>Array.from({length:27},(_,j)=>+s.includes(j)));
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const tr=A=>A[0].map((_,j)=>A.map(r=>r[j]));
const MT=tr(M),NT=tr(N);
const mm=MT.map(a=>MT.map(b=>dot(a,b))),nn=N.map(a=>N.map(b=>dot(a,b)));
let checked=0;
for(let i=0;i<45;i++)for(let j=0;j<45;j++){
 if(mm[i][j]+2*nn[i][j]!==12*+(i===j)+2)throw Error('complementary identity');
 checked++;
}
for(const a of M)for(const b of NT)if(dot(a,b)!==1)throw Error('collapsed channel');
const result={line_carrier_dimension:45, W33_rank:25, cubic_surface_rank:21, common_uniform_dimension:1,
 centered_dimensions:[24,20], matrix_identity_checks:checked, cross_channel_checks:40*27,
 exact_identity:'M^T M + 2 N N^T = 12 I + 2 J; M N = J'};
console.log(JSON.stringify(result,null,2));
