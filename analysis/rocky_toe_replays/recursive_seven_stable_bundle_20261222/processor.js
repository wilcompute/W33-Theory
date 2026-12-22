console.log(JSON.stringify((()=>{
const perm=a=>a.length===0?[[]]:a.flatMap((v,i)=>perm(a.filter((_,j)=>i!==j)).map(w=>[v,...w]));
const G=perm([0,1,2,3]).filter(a=>a.flatMap((x,i)=>a.slice(i+1).map(y=>+(x>y))).reduce((x,y)=>x+y,0)%2===0);
const M=G.map(a=>G.map(b=>G.findIndex(c=>b.every((x,i)=>c[i]===a[x])))),inv=M.map(x=>x.indexOf(0)),con=(a,b)=>M[M[a][b]][inv[a]];
const canon=z=>G.map((_,g)=>z.map(x=>con(g,x)).join(',')).sort()[0];
let T=[[]],orbs=[new Set([''])],raw=0;
for(let d=1;d<=5;d++){T=T.flatMap(w=>G.map((_,g)=>g).filter(g=>w.every(a=>M[a][g]===M[g][a])).map(g=>w.concat(g)));raw+=T.length;let s=new Set(T.map(canon));if(s.size!==(4**d+3*3**d-1)/3)throw Error('Burnside');orbs.push(s);}
let parts=[];
for(let k=1;k<=5;k++){
 const f=new Map();
 for(let w of [...orbs[5]].sort()){const u=w.split(',').slice(0,5-k).map(Number),t=canon(u);if(!f.has(t))f.set(t,[]);f.get(t).push(w);}
 let hist={};
 for(const [h,list] of f){hist[list.length]=(hist[list.length]??0)+1;for(let j=0;j<list.length;j++){
  const w=list[j];if(canon(w.split(',').slice(0,5-k).map(Number))!==h||list.indexOf(w)!==j)throw Error('fiber map');
 }}
 parts.push({closed:k,target:f.size,sharpStash:Math.max(...[...f.values()].map(z=>z.length)),fiberHistogram:hist});
}
let bell=0;const mod=(x,q)=>(x%q+q)%q;
for(let q of [2,3,4,5,8,16])for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let u=0;u<q;u++){
 const rec=mod(u+a,q),phase=mod(-b*u,q);if(mod(rec-a,q)!==u||mod(phase+b*(rec-a),q)!==0)throw Error('teleport');bell++;
}
return {raw,dimensions:orbs.map(x=>x.size),parts,bell};

})(),null,2));
