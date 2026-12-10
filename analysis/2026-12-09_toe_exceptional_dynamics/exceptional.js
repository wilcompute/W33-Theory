function exceptional(){
const ck=(x,m)=>{if(!x)throw Error(m)},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),add=(a,b)=>a.map((x,i)=>x+b[i]),neg=a=>a.map(x=>-x),key=a=>a.join(","),R=[];
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let a of [-2,2])for(let b of [-2,2])R.push(Array.from({length:8},(_,k)=>k===i?a:k===j?b:0));
for(let s=0;s<256;s++)if(s.toString(2).replace(/0/g,"").length%2===0)R.push(Array.from({length:8},(_,i)=>s>>i&1?-1:1));
const d6=R.filter(r=>r[6]===0&&r[7]===0),e7=R.filter(r=>r[6]===r[7]),extra=e7.filter(r=>r[0]**2===1&&r.every(x=>Math.abs(x)===1)),a1=e7.filter(r=>r.slice(0,6).every(x=>x===0)),orbit=R.filter(r=>r[6]-r[7]===2);
function close(seed){let S=new Map(seed.map(r=>[key(r),r])),rounds=[S.size];while(true){let old=[...S.values()];for(let a of old)for(let b of old)if(dot(a,b)===-4){let c=add(a,b);S.set(key(c),c);}if(S.size===old.length)break;rounds.push(S.size);}return rounds;}
let counts={};for(let a of extra)for(let b of extra)if(dot(a,b)===-4){let c=add(a,b),t=c.slice(0,6).every(x=>!x)?"A1":"D6";counts[t]=(counts[t]||0)+1;}
let branch={};for(let w of orbit){let t=w.slice(0,6).every(x=>Math.abs(x)===1)?"spinor":"vector";branch[t]=(branch[t]||0)+1;}
const parity=a=>a.slice(0,6).filter(x=>x===-1).length%2;
ck(R.length===240&&e7.length===126&&d6.length===60&&a1.length===2&&extra.length===64&&orbit.length===56,"counts");
ck(extra.every(x=>parity(x)===0)&&orbit.filter(x=>x.slice(0,6).every(y=>Math.abs(y)===1)).every(x=>parity(x)===1),"chirality");
let paths=extra.map(x=>close([...d6,x,neg(x)]));ck(paths.every(x=>x.at(-1)===126),"completion");
let extra8=R.filter(r=>!e7.some(x=>key(x)===key(r))&&Math.abs(r[6]-r[7])===2);let e8=close([...e7,extra8[0],neg(extra8[0])]);ck(e8.at(-1)===240,"e8");
return {roots:{D6:d6.length,A1:a1.length,E7:e7.length,E8:R.length},e7Closure:paths[0],all64SeedsClose:paths.length,spinorBracketTargets:counts,minusculeBranch:branch,adjointSpinorParity:0,minusculeSpinorParity:1,e8Closure:e8,proof:"In standard E8 root lattice (doubled coordinates), E7 orthogonal to e7-e8 contains D6 plus A1 plus even chiral spinor doublet. Closure under addition of roots with inner product -1 generates E7 from D6 plus any opposite pair of spinor roots; E8 from E7 plus a mixed root and negative. The 56 weights are E8 roots with inner product +1 against removed root projected onto E7 hyperplane. They branch as opposite chirality32 and vector12 doublet. This is conditional root completion with supplied extra generator, not evidence that microscopic Spin12 has actual E7 dynamical symmetry. 32 alone cannot be the 56 in this embedding."};}
console.log(JSON.stringify(exceptional(),null,2));
