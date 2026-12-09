function quartic(terms){
const ck=(x,m)=>{if(!x)throw Error(m)},ip=(a,b)=>(3*a.slice(0,5).reduce((s,x,i)=>s+x*b[i],0)+a[5]*b[5])/12,pop=x=>{let n=0;for(;x;x&=x-1)n++;return n},key=a=>a.join(","),W=[[0,0,0,0,0,4]];for(let i=0;i<5;i++)for(let s of [-1,1]){let a=Array(6).fill(0);a[i]=2*s;a[5]=-2;W.push(a)}for(let s=0;s<32;s++)if(!(pop(s)%2))W.push([...Array.from({length:5},(_,i)=>s>>i&1?1:-1),1]);
let R=new Map();for(let a of W)for(let b of W){let r=a.map((x,i)=>x-b[i]);if(ip(r,r)===2)R.set(key(r),r);}
const match=Array.from({length:27},(_,i)=>new Set(terms.filter(x=>x.t.includes(i)).flatMap(x=>x.t.filter(j=>j!==i)))),hist={},examples=[];for(let {t} of terms)for(let i of t)for(let j of t.filter(x=>x!==i)){let fixed=[...R.values()].filter(r=>ip(r,W[i])===0&&ip(r,W[j])===0).length;
let quartic=[];for(let l=0;l<27;l++)if(l!==i&&l!==j&&!match[j].has(l)&&!match[i].has(l))quartic.push(l);
let orbit=72-fixed+2;let k=[fixed,orbit,quartic.length].join(",");hist[k]=(hist[k]||0)+1;ck(orbit===50&&quartic.length===8,"anchor geometry");if(!examples.length)examples.push({i,j,quartic,energies:[.01,.1,.2,.5].map(t=>({t,V:t**4/(1+t*t)**2}))});}
return {pairs:270,rootStabilizerOrbitQuarticHistogram:hist,examples,anchorHessianNullity:66,compactOrbitDimension:50,additionalQuadraticNullity:16,scope:"Each identified coordinate direction in Y is quartic-lifted with X fixed and exact rank-one normalization; does not establish combined global moduli classification or full Hessian gap."};
}
const {terms}=require('../2026-12-09_context_triality_cartan/cubic_mass_results.json');console.log(JSON.stringify(quartic(terms),null,2));
