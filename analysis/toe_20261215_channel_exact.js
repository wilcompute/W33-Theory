// Integer arithmetic independent certificate for perfect cross-channel transport.
const fs=require('fs');
const G=JSON.parse(fs.readFileSync(__dirname+'/toe_20261214_schlafli_independent_results.json','utf8')).geometry;
const M=G.W33_to_GQ_spreads.map(s=>Array.from({length:45},(_,j)=>+s.includes(j)));
const N=G.incidence_lines.map(s=>Array.from({length:27},(_,j)=>+s.includes(j)));
const tr=A=>A[0].map((_,j)=>A.map(r=>r[j]));
const mul=(A,B)=>{const T=tr(B);return A.map(r=>T.map(c=>r.reduce((s,x,i)=>s+x*c[i],0)));};
const add=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j]));
const scale=(A,t)=>A.map(r=>r.map(x=>x*t));
const eq=(A,B)=>A.every((r,i)=>r.every((x,j)=>x===B[i][j]));
const zero=()=>Array.from({length:45},()=>Array(45).fill(0));
const W=mul(tr(M),M).map(r=>r.map(x=>5*x-8)); // projector times 60
const C=mul(N,tr(N)).map(r=>r.map(x=>3*x-1)); // projector times 18
const assert=(ok,m)=>{if(!ok)throw Error(m)};
assert(eq(mul(W,W),scale(W,60))&&eq(mul(C,C),scale(C,18))&&eq(mul(W,C),zero()),'projectors');
let left=zero(),right=zero(),checks=0;
for(const m of M){
 const Q=scale(mul(W.map(r=>r.map((x,j)=>x*m[j])),C),-1); // Q = 540 P_W U_p P_C
 const S=mul(tr(Q),Q),T=mul(Q,tr(Q));
 assert(S.reduce((a,r,i)=>a+r[i],0)===8*540**2,'rank');
 assert(eq(mul(S,S),scale(S,540**2))&&eq(mul(T,T),scale(T,540**2)),'partial isometry');
 left=add(left,S);right=add(right,T);checks+=2*45**2;
}
assert(eq(scale(left,18),scale(C,16*540**2)),'input tight frame');
assert(eq(scale(right,180),scale(W,40*540**2)),'output tight frame');
const result={controls:40,rank_per_control:8,integer_projector_entries_checked:checks,
    coherent_isometry_normalization:'1/4',input_frame_scalar:16,output_frame_scalar:'40/3'};
console.log(JSON.stringify(result,null,2));
