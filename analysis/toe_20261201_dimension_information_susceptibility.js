function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),ok=(x,m)=>{if(!x)throw Error(m)};
let rows=[];for(let L of [8,16,32,64,128,256]){let rates=I(L).map(k=>1-Math.cos(2*Math.PI*k/L));for(let d=1;d<=6;d++){let n=L**d,z=1/n;let p=t=>{let a=sum(rates.map(x=>Math.exp(-x*t/d)))/L;return a**d-z};let integrals=[0,0,0]; // susceptibility, log determinant via Frullani, zero-point sqrt via Laplace
let lo=-22,hi=Math.log(20*d*L*L),N=2400,h=(hi-lo)/N;
for(let j=0;j<=N;j++){let t=Math.exp(lo+j*h),w=(j===0||j===N?1:j%2?4:2)*h/3,r=p(t),e=(1-z)*Math.exp(-t);integrals[0]+=w*t*r;integrals[1]+=w*(e-r);integrals[2]+=w*((1-z)-r)/Math.sqrt(t)/(2*Math.sqrt(Math.PI))}
 // add upper tail for sqrt; small t correction negligible for other integrals.
integrals[2]+=(1-z)/Math.sqrt(Math.PI*Math.exp(hi));rows.push({L,d,local_susceptibility:integrals[0],log_pseudodet_per_vertex:integrals[1],zero_point_mean_sqrt:integrals[2]})}}
let one=rows.filter(r=>r.d===1);ok(one.every(r=>Math.abs(r.local_susceptibility-(r.L*r.L-1)/(6*r.L))<1e-5),"1D exact susceptibility");
let targets=I(6).map(i=>i+1).map(d=>({d,ratio_last:rows.find(r=>r.L===256&&r.d===d).local_susceptibility/rows.find(r=>r.L===128&&r.d===d).local_susceptibility,infrared_finite:d>2}));return {rows,targets,rule:"Within gapless Euclidean cubic families, bounded zero-mode-subtracted local static susceptibility requires d>2; minimizing number of incident directions then selects d=3. Both requirements supplied; not a universal dynamical dimension selector."}
}
console.log(JSON.stringify(run(),null,2));
