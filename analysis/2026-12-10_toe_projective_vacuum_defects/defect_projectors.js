const fs=require('fs'),path=require('path');
const source="analysis/2026-12-10_toe_hidden_graph_recoupling/recoupling_results.json";
function verify(d){
const D=JSON.parse(d),R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%4+4)%4,m8=x=>(x%8+8)%8,bit=(x,i)=>x>>i&1,h=(a,b,c)=>D.cocycleTerms.reduce((s,[i,j,k])=>s^(bit(a,i)*bit(b,j)*bit(c,k)),0),sum=w=>w.reduce((s,x)=>s^x,0);
let bs=D.subgroups.map(b=>({...b,span:R(32).map(i=>b.basis.reduce((s,v,j)=>bit(i,j)?s^v:s,0))}));bs.forEach(b=>b.ix=new Map(b.span.map((x,i)=>[x,i])));
const ph=(b,x,y)=>b.psi[b.ix.get(x)][b.ix.get(y)],L=(b,a,w)=>mod(ph(b,a,w[0])-2*h(a,w[0],sum(w.slice(1)))),RR=(b,w,a)=>mod(ph(b,w.at(-1),a)+w.slice(0,-1).reduce((s,u,i)=>s+2*h(u,sum(w.slice(i+1)),a),0));
const chain=D.chain.map(x=>bs.find(b=>b.label===x)),[U,W,Z,V]=chain;
let I=U.span.filter(x=>Z.ix.has(x)),I2=W.span.filter(x=>V.ix.has(x));ck(I.length===4&&I2.length===4,"nonbacktracking");
function cosets(a,b){let S=new Set(a.span.flatMap(x=>b.span.map(y=>x^y))),ix=Array(1024).fill(-1),reps=[];for(let g of R(1024))if(ix[g]<0){let c=reps.length;reps.push(g);for(let x of S)ix[g^x]=c}return {ix,reps}}
function loop(a,b,w,t){let v=w.slice();v[0]^=t;let p=L(a,t,w)+RR(b,v,t);v[v.length-1]^=t;return {v,p:mod(p)}}
function make(a,b,mid,x){let words=[];for(let u of a.span)for(let w of mid.span){let z=x^u^w;if(b.ix.has(z))words.push([u,w,z])}ck(words.length===32,"grade dimension");let ix=new Map(words.map((w,i)=>[w.join(),i])),I=a.span.filter(x=>b.ix.has(x)),ts=I.slice(1,3),ops=ts.map(t=>words.map(w=>{let {v,p}=loop(a,b,w,t);return [ix.get(v.join()),p]}));let sq=ops.map(o=>mod(o[0][1]+o[o[0][0]][1]));for(let [k,o] of ops.entries())ck(o.every(([j,p],i)=>o[j][0]===i&&mod(p+o[j][1])===sq[k]),"square");
let [P,Q]=ops,c=mod(P[0][1]+Q[P[0][0]][1]-Q[0][1]-P[Q[0][0]][1]);ck(c===0||c===2,"comm");ck(P.every(([j,p],i)=>Q[j][0]===P[Q[i][0]][0]&&mod(p+Q[j][1]-Q[i][1]-P[Q[i][0]][1])===c),"comm scalar");return {words,ops,sq,c,ts}}
let C=cosets(U,Z),C2=cosets(W,V),fibers=C.reps.map(x=>make(U,Z,W,x)),summary=fibers.map((f,i)=>({grade:C.reps[i],commutator:f.c,squares:f.sq,irreps:f.c===0?4:1,irrepDim:f.c===0?1:2,multiplicity:f.c===0?8:16,matrices:f.ops}));ck(summary.filter(x=>!x.commutator).length===2,"census");
let words=[];for(let u of U.span)for(let w of W.span)for(let z of Z.span){let v=u^w^z;if(V.ix.has(v))words.push([u,w,z,v])}ck(words.length===1024,"total grade");let ix=new Map(words.map((w,i)=>[w.join(),i]));
const flatten=w=>mod(2*h(w[0],w[1]^w[2],w[3])+2*h(w[1],w[2],w[3]));
function embedded(side,t,w){let v=w.slice(),p;if(side===0){let o=loop(U,Z,v.slice(0,3),t);v=o.v.concat(w[3]);p=mod(o.p+flatten(v)-flatten(w))}else{let o=loop(W,V,v.slice(1),t);v=[w[0]].concat(o.v);p=o.p}return [ix.get(v.join()),p]}
const groups=[{a:U,b:Z,mid:W,c:C,I},{a:W,b:V,mid:Z,c:C2,I:I2}];
let projs=groups.map((g,side)=>{let out=[];for(let ci of R(4)){let mask=words.map(w=>g.c.ix[sum(side===0?w.slice(0,3):w.slice(1))]===ci),ids=R(1024).filter(i=>mask[i]),ops=g.I.slice(1,3).map(t=>words.map(w=>embedded(side,t,w)));
 let norm=ops.map(o=>o.map(([j,p],i)=>[j,m8(2*p-mod(p+o[j][1]))]));let [A,B]=norm,c=m8(A[ids[0]][1]+B[A[ids[0]][0]][1]-B[ids[0]][1]-A[B[ids[0]][0]][1]);ck(c===0||c===4,"comm sign");ck(ids.every(i=>m8(A[i][1]+B[A[i][0]][1]-B[i][1]-A[B[i][0]][1])===c),"fiber comm");ck(norm.every(o=>ids.every(i=>o[o[i][0]][0]===i&&m8(o[i][1]+o[o[i][0]][1])===0)),"normalized");
 for(let e of R(c===0?4:1)){let rows=words.map((w,i)=>{if(!mask[i])return [];if(c)return [[i,0,4]];let [a,p]=A[i],[b,q]=B[i],[ab,r]=B[a];return [[i,0,1],[a,m8(p+4*bit(e,0)),1],[b,m8(q+4*bit(e,1)),1],[ab,m8(p+r+4*bit(e,0)+4*bit(e,1)),1]]});let rank=ids.length/(c?1:4);out.push({coset:ci,character:c?null:e,rank,rows})}}
 return out});
function inner(P,Q){let hist=Array(8).fill(0);for(let i of R(1024))for(let [j,p,a] of P.rows[i])for(let [k,q,b] of Q.rows[i])if(j===k)hist[m8(p-q)]+=a*b;ck(hist[2]===hist[6]&&hist[1]-hist[3]-hist[5]+hist[7]===0&&hist[1]+hist[3]-hist[5]-hist[7]===0,"nonrational or imaginary overlap");return (hist[0]-hist[4])/16}
for(let P of projs)for(let i of R(P.length))for(let j of R(P.length))ck(inner(P[i],P[j])===(i===j?P[i].rank:0),"orthogonal projectors");
let overlap=projs[0].map(p=>projs[1].map(q=>inner(p,q)));ck(overlap.every((r,i)=>r.reduce((s,x)=>s+x,0)===projs[0][i].rank),"row completeness");ck(projs[1].every((q,j)=>overlap.reduce((s,r)=>s+r[j],0)===q.rank),"col completeness");
return {chain:D.chain,gradeFibers:summary,totalGrade:0,dimension:words.length,leftProjectors:projs[0].map(({rows,...p})=>p),rightProjectors:projs[1].map(({rows,...p})=>p),traceOverlap:overlap,measurementTransition:overlap.map((r,i)=>r.map(v=>v/projs[0][i].rank))};
}
console.log(JSON.stringify(verify(fs.readFileSync(path.join(__dirname,'../..',source),'utf8')),null,2));
