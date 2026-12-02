const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),sum=a=>a.reduce((s,x)=>s+x,0),ok=(x,m)=>{if(!x)throw Error(m)};
let roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let a of [-2,2])for(let b of [-2,2])roots.push(I(8).map(k=>k===i?a:k===j?b:0));
for(let t=0;t<256;t++){let w=I(8).map(i=>(t>>i)&1?-1:1);if(w.filter(x=>x===-1).length%2===0)roots.push(w)}
roots=roots.filter(r=>r[5]===r[6]&&r[6]===r[7]);ok(roots.length===72,"roots");
let Y=[2,2,2,-3,-3,0,0,0],H=C.weights[10].map((x,i)=>x-C.weights[11][i]);
const sm=roots.filter(r=>r[0]===r[1]&&r[1]===r[2]&&r[3]===r[4]&&dot(r,Y)===0),su5=roots.filter(r=>r.slice(0,5).every(x=>x===r[0]));
ok(sm.length===2&&JSON.stringify(sm)===JSON.stringify(su5),"centralizer");
let keys=new Set(C.weights.map(w=>w.join(","))),ranks=roots.map(r=>C.weights.filter(w=>keys.has(w.map((x,i)=>x+r[i]).join(","))).length);ok(ranks.every(x=>x===6),"minimal root rank");
const y=C.weights.map(w=>dot(w,Y)/2),a7=C.weights.map(w=>7*dot(w,Y)/2+dot(w,H));let ynorm=dot(y,y),overlap=dot(y,a7);ok(ynorm>0&&overlap===7*ynorm,"hypercharge orth");
let budget=[];for(let pairs of [1,2])for(let s=0;s<=8;s++){let b0=36-9-6*pairs-3*s;budget.push({pairs,MNsectors:s,b0,rankBound:Math.min(27,6*s),enoughRank:6*s>=27,strictAF:b0>0})}
let sqcd=[];for(let n=2;n<=30;n++)sqcd.push({Nc:n,bE6:15-6*n,bHidden:3*n-27});ok(!sqcd.some(r=>r.bE6>0&&r.bHidden>0),"both AF");
return {smCentralizerRoots:sm,su5CentralizerRoots:su5,centralizerSMdim:5,centralizerSU5dim:4,minimalNilpotentRank27:6,hyperchargeRank:y.filter(x=>x).length,splitAdjointRank:a7.filter(x=>x).length,traceY2:ynorm,traceY_A_times7:overlap,budget,sqcd,scope:"Ordinary vectorlike hidden SU(Nc) SQCD with 27 flavors gauging E6 and replacing elementary adjoint, keeping two Higgs pairs: bE6=15-6Nc, bhidden=3Nc-27 (no simultaneous AF). Non-Lagrangian MN E6 rank-one sector k=6 costs k/2=3 in weak N=1 gauging; its Higgs-branch moment map lies in minimal nilpotent orbit. If unbroken SM includes Y, every individual moment map commutes with Y; trace(Y μ)=0 since each Y-eigenspace restriction is nilpotent. Thus no sum of such maps can equal either nonzero-hypercharge semisimple VEV. Stronger native root result: SM centralizer derived sl2 equals SU5 centralizer derived sl2, so each nilpotent moment map preserving SM is SU5 invariant. Does not exclude deformations changing chiral ring, nonminimal sectors, elementary adjoint retained, or other composite operators."}
}
console.log(JSON.stringify(run(C),null,2));
