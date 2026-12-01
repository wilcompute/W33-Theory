const D=require('../data/toe_20261201_balanced_SM_check_extension.json'),E=require('../data/toe_20261201_balanced_SM_neutral_tradeoff.json');
function run(D,E){
const mod=x=>(x%3+3)%3,I=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),wt=a=>a.filter(Boolean).length,zero=()=>I(15).map(()=>0),key=a=>a.join(""),add=(a,b,k=1)=>a.map((v,i)=>mod(v+k*b[i])),ok=(v,m)=>{if(!v)throw Error(m)};
let seed=12777;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
function span(A){let R=[zero()];for(let a of A)R=R.flatMap(r=>I(3).map(k=>add(r,a,k)));return R}
function basis(A,k){let B=[],piv=[];for(let a of A){let v=a.slice();for(let [j,b] of piv){let q=v[j];if(q)v=add(v,b,-q)}let j=v.findIndex(Boolean);if(j<0)continue;v=v.map(x=>mod(x*v[j]));piv.push([j,v]);B.push(a);if(B.length===k)return B}return null}
let Xs=span(D.X).filter(a=>wt(a)&&wt(a)<=8&&a.find(Boolean)===1),Zs=span(D.Z).filter(a=>wt(a)===4&&a.find(Boolean)===1);
let LX=D.best.a,LZ=D.best.remaining[0],supports=D.best.remaining.map(a=>I(15).filter(i=>a[i])),s0=I(15).filter(i=>LX[i]);ok(E.neutral.every(a=>dot(a,LX)===1&&D.X.every(x=>dot(x,a)===0)),"neutral");
function counts(B,s){return s.map(i=>B.filter(r=>r[i]).length)}
function amp(s,k){return 2*(1/(s[0]*s[1])+1/(s[0]*s[2])+1/(s[1]*s[2]))/k**2}
let bz=null,bx=null;
for(let j=0;j<20000;j++){let Z=basis(Zs.map(a=>({a,w:rand()+.1*s0.filter(i=>a[i]).length})).sort((a,b)=>a.w-b.w).map(a=>a.a),9);if(!Z)continue;let s=counts(Z,s0),v=amp(s,1);if(!bz||v>bz.v)bz={Z,v,s}}
for(let j=0;j<30000;j++){let X=basis(Xs.map(a=>({a,w:rand()-.025*wt(a)})).sort((a,b)=>a.w-b.w).map(a=>a.a),5);if(!X)continue;let rates=supports.map(s=>amp(counts(X,s),2)),v=Math.max(...rates);if(!bx||v<bx.v)bx={X,v,rates}}
ok(bx.X.every(x=>bz.Z.every(z=>dot(x,z)===0)),"CSS");let ratios=bx.rates.map(v=>bz.v/v);
let neutralPairs=E.neutral.map(a=>I(14).filter(i=>a[i]));ok(new Set(neutralPairs.flat()).size===14,"partition");let witnesses=[];for(let r of Xs)if(r[14]){ok(neutralPairs.every(p=>p.some(i=>r[i]))&&wt(r)>=8,"weight lower bound");witnesses.push(r)}
return {XcandidateCount:Xs.length,ZcandidateCount:Zs.length,bestX:bx.X,bestZ:bz.Z,siteSyndromes:bz.s,Cm:bz.v,CJ:bx.rates,ratios,range:[Math.min(...ratios),Math.max(...ratios)],neutralPairs,centralCheckMinimum:8,scope:"Deterministic random search within unchanged balanced CSS stabilizer spaces. All 7 triples retained exactly. No ancillas; X cap8 and Z cap4. Exact lower bound: each retained neutral triple consists of central site14 and disjoint pair; any weight3 conjugate with unit pairing on all7 must act on site14. Distance>=2 forces some X check act on 14, and orthogonality forces support in each of the seven pairs, hence weight>=8 (even with ancillas if original neutral operators undressed). Perturbative amplitudes are isolated representative processes, not full microscopic phase."}}
console.log(JSON.stringify(run(D,E),null,2));
