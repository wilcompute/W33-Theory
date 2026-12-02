const D=require('../data/toe_20261130_signed_e6_cubic.json');
function run(D){
const I=n=>Array.from({length:n},(_,i)=>i),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),eq=(a,b)=>a.every((x,i)=>x===b[i]),ok=(x,m)=>{if(!x)throw Error(m)};
let R=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let a of [-2,2])for(let b of [-2,2])R.push(I(8).map(k=>k===i?a:k===j?b:0));for(let i=0;i<256;i++){let v=I(8).map(k=>(i>>k)&1?-1:1);if(v.filter(x=>x===-1).length%2===0)R.push(v)}R=R.filter(r=>r[5]===r[6]&&r[6]===r[7]);ok(R.length===72,"roots");
const y=[2,2,2,-3,-3,0,0,0],smC=[[1,-1,0,0,0,0,0,0],[0,1,-1,0,0,0,0,0],[0,0,0,1,-1,0,0,0]],su5C=[...smC,[0,0,1,-1,0,0,0,0]];
const centralR=C=>R.filter(r=>C.every(c=>dot(c,r)===0)),smR=centralR([...smC,y]),su5R=centralR(su5C);ok(smR.length===2&&su5R.length===2&&smR.every(r=>dot(r,y)===0),"centralizer "+JSON.stringify({smR,su5R}));
let w=D.weights;const neutral=w.map((v,i)=>({v,i})).filter(({v})=>dot(v,y)===0&&smC.every(c=>dot(v,c)===0));ok(neutral.length===2&&neutral.every(({v})=>su5C.every(c=>dot(c,v)===0)),"neutral weights");
let smRoot=R.filter(r=>r.slice(5).every(x=>x===0)&&r.filter(x=>x!==0).length===2&&r.reduce((s,x)=>s+x,0)===0&&((r.slice(3,5).every(x=>x===0))||(r.slice(0,3).every(x=>x===0))));
let su5Root=R.filter(r=>r.slice(5).every(x=>x===0)&&r.filter(x=>x!==0).length===2&&r.reduce((s,x)=>s+x,0)===0);
ok(smRoot.length===8&&su5Root.length===20,"unbroken roots");
for(let r of su5Root)for(let {v} of neutral)ok(!w.some(z=>eq(z,v.map((x,i)=>x+r[i]))),"neutral SU5 singlet");
for(let r of smR)for(let s of smRoot)ok(!R.some(z=>eq(z,r.map((x,i)=>x+s[i]))),"central root bracket");
const A7=w.map(v=>7*dot(v,y)/2+dot(v,w[10].map((x,i)=>x-w[11][i])));ok(w.every((v,i)=>Number.isInteger(A7[i])),"rational");
for(let c of smC){ok(w.reduce((s,v,i)=>s+dot(v,c)*A7[i],0)===0,"orthogonal");for(let {v} of neutral)ok(dot(v,c)===0,"annihilate")}
for(let r of smRoot)for(let i=0;i<w.length;i++){let j=w.findIndex(v=>eq(v,w[i].map((x,k)=>x+r[k])));if(j>=0)ok(A7[i]===A7[j],"commute")}
return {roots:R.length,SMcentralizerRootCount:smR.length,SU5centralizerRootCount:su5R.length,SMcentralizerDim:6-3+smR.length,SU5centralizerDim:6-4+su5R.length,SMneutral27:neutral.map(x=>x.i),SU5neutral27:neutral.map(x=>x.i),SMsemisimpleAdjointDirections:smRoot.length+smC.length,SMrootCount:smRoot.length,traceY_A:w.reduce((s,v,i)=>s+dot(v,y)/2*A7[i]/7,0),scope:"Exact root/weight verification of the conditional renormalizable adjoint zero-mode obstruction; arbitrary number of adjoints and 27 pairs and singlets but no other charged Higgs representations, unbroken standard SM embedding, SUSY F,D-flat vacuum. Nonperturbative and irrelevant terms excluded."}
}
console.log(JSON.stringify(run(D),null,2));
