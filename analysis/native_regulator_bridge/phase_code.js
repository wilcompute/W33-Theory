function phaseCode(){
 const mod=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},digit=(x,i)=>Math.floor(x/3**i)%3;
 function encode(j){let rows=[];for(let a=0;a<3;a++)for(let b=0;b<27;b++){let v=[];for(let i=0;i<3;i++){let k=mod(a+i*j),z=digit(b,i);v.push(z,mod(z+k),mod(z+2*k))}rows.push(v)}return rows}
 const E=[0,1,2].map(encode),N=9,all=Array.from({length:N},(_,i)=>i),key=(v,S)=>S.map(i=>v[i]).join("");let hist={},failExamples=[],checks=0,logicalChecks=0;
 for(let mask=0;mask<512;mask++){let R=all.filter(i=>(mask>>i)&1),C=all.filter(i=>!(mask>>i&1)),good=Array.from({length:3},(_,i)=>R.filter(j=>Math.floor(j/3)===i).length<=1).filter(Boolean).length>=2;
 // compute exact Knill-Laflamme sparse partial trace; group by complement strings.
 let maps=E.map(V=>{let M=new Map();for(let v of V){let k=key(v,C);if(!M.has(k))M.set(k,[]);M.get(k).push(key(v,R))}return M});
 function cross(i,j){let M=new Map();for(let [k,a] of maps[i])for(let x of a)for(let y of maps[j].get(k)||[]){let t=x+":"+y;M.set(t,(M.get(t)||0)+1)}return M}
 let base=cross(0,0),kl=true;for(let i=0;i<3;i++)for(let j=0;j<3;j++){let v=cross(i,j);kl&&=i===j?v.size===base.size&&[...v].every(([k,x])=>base.get(k)===x):v.size===0;checks++}
 ok(kl===good,"recursive criterion");hist[R.length]??={correctable:0,uncorrectable:0};hist[R.length][kl?"correctable":"uncorrectable"]++;
 if(!kl&&R.length===4&&failExamples.length<3)failExamples.push(R)
 }
 // four-share X_L = product of X on second minus third shares of outer second and third blocks.
 for(let j=0;j<3;j++){let target=new Set(E[mod(j+1)].map(v=>v.join("")));for(let v of E[j]){let w=v.slice();for(let [i,s] of [[4,1],[5,-1],[7,-1],[8,1]])w[i]=mod(w[i]+s);ok(target.has(w.join("")),"logical shift");logicalChecks++}}
 let rates=[];for(let p of [.01,.1,.2,.4,.49,.51]){let q=p;let levels=[];for(let l=1;l<=5;l++){q=3*q*q-2*q*q*q;levels.push({l,physical:3**l,failure:q,distance:2**l})}rates.push({p,levels})}
 return {hist,failExamples,KLmatrixTests:checks,logicalChecks,rates};
}
console.log(JSON.stringify(phaseCode(),null,2));
