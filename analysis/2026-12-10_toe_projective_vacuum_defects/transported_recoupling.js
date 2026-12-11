const fs=require('fs'),path=require('path');
const source="analysis/2026-12-10_toe_hidden_graph_recoupling/recoupling_results.json";
function verify(d){
const D=JSON.parse(d),R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},m=x=>(x%8+8)%8,b=(x,i)=>x>>i&1,sum=w=>w.reduce((s,x)=>s^x,0),par=x=>{x^=x>>8;x^=x>>4;x^=x>>2;x^=x>>1;return x&1};
const H=R(1024).map(a=>R(10).map(j=>D.cocycleTerms.reduce((s,[i,k,l])=>k===j&&b(a,i)?s^(1<<l):s,0))),h=(a,b0,c)=>{let x=0;for(let j of R(10))if(b(b0,j))x^=H[a][j];return par(x&c)};
for(let x of R(1024))ck(par(x)===((x.toString(2).split("1").length%2)^1),"parity");
let B=D.chain.map(x=>D.subgroups.find(g=>g.label===x)).map(g=>({...g,span:R(32).map(i=>g.basis.reduce((s,x,j)=>b(i,j)?s^x:s,0))}));B.forEach(g=>g.ix=new Map(g.span.map((x,i)=>[x,i])));let [U,W,Z,V]=B;
const ph=(g,x,y)=>2*g.psi[g.ix.get(x)][g.ix.get(y)],L=(g,a,w)=>{let v=w.slice();v[0]^=a;return {v,p:m(ph(g,a,w[0])-4*h(a,w[0],sum(w.slice(1))))}},RR=(g,w,a)=>{let v=w.slice();v[w.length-1]^=a;return {v,p:m(ph(g,w.at(-1),a)+w.slice(0,-1).reduce((s,u,i)=>s+4*h(u,sum(w.slice(i+1)),a),0))}},loop=(g,k,w,t)=>{let a=L(g,t,w),c=RR(k,a.v,t);return {v:c.v,p:m(a.p+c.p)}};
function transport(g,k,w,a,z){let x=L(g,a,w),y=RR(k,x.v,z);return {v:y.v,p:m(x.p+y.p)}}
function make(g,k,mid){
 let I=g.span.filter(x=>k.ix.has(x)),ts=I.slice(1,3),reps=[],cos=Array(1024).fill(-1),pairs=Array(1024),S=new Map();for(let a of g.span)for(let z of k.span)if(!S.has(a^z))S.set(a^z,[a,z]);for(let x of R(1024))if(cos[x]<0){let ci=reps.length;reps.push(x);for(let [v,az] of S){cos[x^v]=ci;pairs[x^v]=az}}
 let data=reps.map(x=>{let w;for(let a of g.span){for(let y of mid.span){let z=x^a^y;if(k.ix.has(z)){w=[a,y,z];break}}if(w)break}let O=ts.map(t=>loop(g,k,w,t)),sq=O.map((o,i)=>m(o.p+loop(g,k,o.v,ts[i]).p));let comm=m(O[0].p+loop(g,k,O[0].v,ts[1]).p-O[1].p-loop(g,k,O[1].v,ts[0]).p);ck(sq.every(x=>x%2===0),"square exponent");return {sq,comm}});
 function op(w,i){let x=sum(w),c=cos[x],t=ts[i],[a,z]=pairs[x],w0=[w[0]^a,w[1],w[2]^z],p0=transport(g,k,w0,a,z),o=loop(g,k,w0,t),p1=transport(g,k,o.v,a,z);return {v:p1.v,p:m(o.p-data[c].sq[i]/2+p1.p-p0.p)}}
 let checks=0;
 for(let a of g.span)for(let y of mid.span)for(let z of k.span){let w=[a,y,z],c=cos[sum(w)];if(data[c].comm)continue;for(let i of R(2)){let o=op(w,i);for(let [side,G] of [[0,g],[1,k]])for(let t of G.basis){let f=v=>side?RR(G,v,t):L(G,t,v),p=f(o.v),q=f(w),r=op(q.v,i);ck(p.v.join()===r.v.join()&&m(o.p+p.p-q.p-r.p)===0,"transported intertwiner");checks++}}}
 return {cos,data,op,checks};
}
let A=make(U,Z,W),C=make(W,V,Z),words=[];for(let u of U.span)for(let w of W.span)for(let z of Z.span){let v=u^w^z;if(V.ix.has(v))words.push([u,w,z,v])}let ix=new Map(words.map((w,i)=>[w.join(),i])),N=words.length;ck(N===1024,"fiber");
const flatten=w=>m(4*h(w[0],w[1]^w[2],w[3])+4*h(w[1],w[2],w[3]));
function inop(side,w,i){if(side===0){let o=A.op(w.slice(0,3),i),v=o.v.concat(w[3]);return {v,p:m(o.p+flatten(v)-flatten(w))}}let o=C.op(w.slice(1),i);return {v:[w[0]].concat(o.v),p:o.p}}
let I=U.span.filter(x=>V.ix.has(x)),ts=I.slice(1,3),outer0=ts.map(t=>loop(U,V,words[0],t)),sq=outer0.map((o,i)=>m(o.p+loop(U,V,o.v,ts[i]).p)),comm=m(outer0[0].p+loop(U,V,outer0[0].v,ts[1]).p-outer0[1].p-loop(U,V,outer0[1].v,ts[0]).p);
function outop(w,i){let o=loop(U,V,w,ts[i]);return {v:o.v,p:m(o.p-sq[i]/2)}}
let operators=[0,1].map(side=>[0,1].map(i=>words.map(w=>{let o=inop(side,w,i);return [ix.get(o.v.join()),o.p]}))),outer=[0,1].map(i=>words.map(w=>{let o=outop(w,i);return [ix.get(o.v.join()),o.p]})),cos=[words.map(w=>A.cos[sum(w.slice(0,3))]),words.map(w=>C.cos[sum(w.slice(1))])];
for(let side of R(2))for(let i of R(N)){let c=cos[side][i];for(let x of outer){ck(cos[side][x[i][0]]===c,"outer preserves coset");if((side?C:A).data[c].comm)continue;for(let y of operators[side]){let [a,p]=x[i],[b0,q]=y[i];ck(y[a][0]===x[b0][0]&&m(p+y[a][1]-q-x[b0][1])===0,"outer intertwining")}}}
let outerCount=comm===0?2:1;
function basis(side){
 let out=[],G=side?C:A;for(let ci of R(4))for(let char of R(G.data[ci].comm?1:4)){
 let list=outer.slice(0,outerCount).map(o=>[o,0]);if(!G.data[ci].comm)list=list.concat(operators[side].map((o,i)=>[o,4*b(char,i)]));let visited=new Set();
 for(let i of R(N))if(cos[side][i]===ci&&!visited.has(i)){let orbit=[[i,0]];for(let [op,phase] of list)orbit=orbit.concat(orbit.map(([j,p])=>[op[j][0],m(p+op[j][1]+phase)]));ck(new Set(orbit.map(x=>x[0])).size===orbit.length,"free orbit");for(let [j] of orbit)visited.add(j);for(let [op,phase] of list)for(let [j,p] of orbit){let [k,q]=op[j],target=orbit.find(x=>x[0]===k);ck(target&&m(p+q+phase-target[1])===0,"eigenvector")}out.push({coset:ci,character:G.data[ci].comm?null:char,orbit})}}
 return out;
}
let bases=[basis(0),basis(1)],M=bases[0].length;ck(M===bases[1].length&&M===N/2**outerCount,"multiplicity dimension");
const z=R(8).map(k=>[Math.cos(Math.PI*k/4),Math.sin(Math.PI*k/4)]),rIndex=R(N).map(()=>[]);for(let [j,v] of bases[1].entries())for(let [x,p] of v.orbit)rIndex[x].push([j,p]);
let F=[],nonzero=0,maxRowError=0;for(let a of bases[0]){let map=new Map();for(let [x,p] of a.orbit)for(let [j,q] of rIndex[x]){if(!map.has(j))map.set(j,Array(8).fill(0));map.get(j)[m(p-q)]++}
 let row=[];for(let [j,c] of map){let re=c.reduce((s,v,k)=>s+v*z[k][0],0),im=c.reduce((s,v,k)=>s+v*z[k][1],0),den=a.orbit.length*bases[1][j].orbit.length;if(Math.hypot(re,im)<1e-9)continue;row.push({j,c,den});nonzero++}let n=row.reduce((s,{c,den})=>s+(c.reduce((s,v,k)=>s+v*z[k][0],0)**2+c.reduce((s,v,k)=>s+v*z[k][1],0)**2)/den,0);maxRowError=Math.max(maxRowError,Math.abs(n-1));F.push(row)}
ck(maxRowError<1e-9,"row unit norm");let hist={};for(let row of F)hist[row.length]=(hist[row.length]||0)+1;
return {chain:D.chain,transportChecks:[A.checks,C.checks],outerCommutator:comm,outerSquarePhases:sq,outerCharacter:"positive on each selected normalized generator",multiplicityDimension:M,nonzeroEntries:nonzero,rowSupportCensus:hist,maxRowError,bases,F};
}
console.log(JSON.stringify(verify(fs.readFileSync(path.join(__dirname,'../..',source),'utf8')),null,2));
