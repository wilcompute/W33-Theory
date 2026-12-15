// Native minimal Fourier cut words and their first nonzero energy coefficients.
const m=x=>(x%3+3)%3,assert=(b,s)=>{if(!b)throw Error(s)},gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
function main(dat){
 const E=dat.edgeCases.map(x=>x.endpoints),marked=dat.picked,keep=E.map((_,i)=>i).filter(i=>!marked.includes(i)),adj=Array.from({length:80},()=>[]);
 for(let i of keep){let[a,b]=E[i];adj[a].push([b,i]);adj[b].push([a,i])}
 const loops=[];function dfs(s,p,es){let a=p.at(-1);if(p.length===8){if(p[1]>a)return;let e=adj[a].find(([b])=>b===s);if(!e)return;let r=Array(160).fill(0);for(let k=0;k<8;k++)r[(k===7?e[1]:es[k])]=p[k]<p[(k+1)%8]?1:2;loops.push(r);return}for(let[b,i]of adj[a])if(b>s&&!p.includes(b))dfs(s,[...p,b],[...es,i])}
 for(let a=0;a<80;a++)dfs(a,[a],[]);assert(loops.length===1382,'cycles');
 const basis=[],piv=[];for(let row of loops){let r=row.slice();for(let j=0;j<basis.length;j++){let c=r[piv[j]];if(c)r=r.map((x,k)=>m(x-c*basis[j][k]))}let j=r.findIndex(Boolean);if(j>=0){basis.push(r.map(x=>m(x*r[j])));piv.push(j)}}assert(basis.length===78,'rank');
 const sig=E.map((_,i)=>basis.map(r=>r[i])),key=v=>v.join(''),signed=(i,t)=>sig[i].map(x=>m(x*t)),sum=(a,b)=>a.map((x,k)=>m(x+b[k])),neg=v=>v.map(x=>m(-x));
 const singles=new Map();for(let i of keep)for(let t of [1,2]){let k=key(signed(i,t));assert(!singles.has(k)&&sig[i].some(Boolean),'no short cut');singles.set(k,[i,t])}
 const pairs=new Map(),cuts=new Map();
 function insert(word){word.sort((a,b)=>a[0]-b[0]);if(new Set(word.map(x=>x[0])).size!==word.length)return;if(word[0][1]===2)word=word.map(([i,t])=>[i,3-t]);const k=word.map(x=>x.join(':')).join(',');cuts.set(k,word)}
 for(let a=0;a<keep.length;a++)for(let b=a+1;b<keep.length;b++)for(let s of [1,2])for(let t of [1,2]){
  let i=keep[a],j=keep[b],v=sum(signed(i,s),signed(j,t)),k=key(v),q=key(neg(v)),w=[[i,s],[j,t]];
  if(singles.has(q))insert([...w,singles.get(q)]);
  for(let u of pairs.get(q)||[])insert([...w,...u]);
  if(!pairs.has(k))pairs.set(k,[]);pairs.get(k).push(w)
 }
 const words=[...cuts.values()].sort((a,b)=>a.length-b.length);assert(words.every(w=>loops.every(r=>m(w.reduce((s,[i,t])=>s+t*r[i],0))===0)),'annihilator');
 const counts={},edgeWords=E.map(()=>[]);for(let w of words){counts[w.length]=(counts[w.length]||0)+1;for(let[i]of w)edgeWords[i].push(w)}
 function plus([a,b],[c,d]){let p=a*d+c*b,q=b*d,g=gcd(p,q);return[p/g,q/g]}
 const coeffs=[];
 for(let w of words){const d=w.length,den=Array(1<<d).fill(0);for(let mask=1;mask<(1<<d)-1;mask++){den[mask]=loops.reduce((s,r)=>s+ +(m(w.reduce((a,[i,t],k)=>a+((mask>>k&1)?t*r[i]:0),0))!==0),0);assert(den[mask]>0,'minimal')}
  let val=[0n,1n];function perm(mask,p){if(mask===(1<<d)-1){val=plus(val,[1n,p]);return}for(let i=0;i<d;i++)if(!(mask>>i&1)){let q=mask|1<<i;perm(q,p*BigInt(den[q]||1))}}perm(0,1n);
  // V Fourier=-1/6; kinetic character gap=3 count/2; ± word pair charge difference factor 3.
  let num=3n*(2n**BigInt(d-1))*val[0],de=(6n**BigInt(d))*(3n**BigInt(d-1))*val[1],g=gcd(num,de);coeffs.push({word:w,coefficient:[String(num/g),String(de/g)],value:Number(num)/Number(de)});
 }
 let rows=E.map((_,i)=>{if(marked.includes(i))return{edge:i,d:1,coefficient:'1/2',value:.5};let d=Math.min(...edgeWords[i].map(w=>w.length));assert(d===dat.edgeCases[i].restrictedCut,'cut match');let v=[0n,1n],n=0;for(let c of coeffs)if(c.word.length===d&&c.word.some(([j])=>j===i)){v=plus(v,c.coefficient.map(BigInt));n++}return{edge:i,d,n,coefficient:v.join('/'),value:Number(v[0])/Number(v[1])}});
 let groups={};for(let d of [1,3,4]){let a=rows.filter(r=>r.d===d);groups[d]={n:a.length,min:Math.min(...a.map(r=>r.value)),max:Math.max(...a.map(r=>r.value)),distinct:new Set(a.map(r=>r.coefficient)).size}}
 return{loops:loops.length,rank:basis.length,counts,groups,rows,coeffs,scope:'Z3 magnetic Hamiltonian with each zero-winding octagon weight one; r^-1 B+r V'}
}
const fs=require('fs');console.log(JSON.stringify(main(JSON.parse(fs.readFileSync(__dirname+'/toe_20261215_temporal_native_five_fronts_results.json')).native),null,2));
