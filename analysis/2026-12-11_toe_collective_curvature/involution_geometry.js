const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json","analysis/2026-12-11_toe_radical_gauge_optics/radical_hypergraph_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%19+19)%19,inv=x=>R(19).find(y=>mod(x*y)===1),P=d[0].edgeToConjugatePair;
const norm=M=>{let f=inv(M.find(x=>x));return M.map(x=>mod(x*f))},mul=(a,b)=>norm([mod(a[0]*b[0]+a[1]*b[2]),mod(a[0]*b[1]+a[1]*b[3]),mod(a[2]*b[0]+a[3]*b[2]),mod(a[2]*b[1]+a[3]*b[3])]),I=[1,0,0,1],key=x=>x.join(),order=a=>{let b=I;for(let n=1;n<=6840;n++){b=mul(a,b);if(key(b)===key(I))return n}throw Error("order")};
let V=P.map(({a,b})=>norm([a,mod(-a*a-b*b),1,mod(-a)])),ix=new Map(V.map((x,i)=>[key(x),i]));ck(ix.size===171&&V.every(x=>order(x)===2),"involutions");
const cr=(i,j)=>{if(i===j)return 0;let a=P[i],b=P[j],r=mod(mod((a.a-b.a)**2+(a.b-b.b)**2)*inv(mod((a.a-b.a)**2+(a.b+b.b)**2)));return Math.min(r,inv(r))};
let classes={},orders={},C=R(171).map(i=>R(171).map(j=>cr(i,j)));
for(let i of R(171))for(let j of R(i)){let c=C[i][j],o=order(mul(V[i],V[j]));classes[c]=(classes[c]||0)+1;let k=c+":"+o;orders[k]=(orders[k]||0)+1}
let allG=[];for(let a of R(19))for(let b of R(19))for(let c of R(19))for(let e of R(19))if(mod(a*e-b*c)){let x=[a,b,c,e];if(x.find(v=>v)===1)allG.push(x)}ck(allG.length===6840,"PGL");
let tripleData={};
for(let r of [9,10]){
let t=d[1][r].orbits[0].representative,st=allG.filter(g=>{let h=norm([g[3],mod(-g[1]),mod(-g[2]),g[0]]);return t.every(i=>t.includes(ix.get(key(mul(mul(g,V[i]),h)))))});
let hist={},kernel=[],action={};for(let g of st){let h=norm([g[3],mod(-g[1]),mod(-g[2]),g[0]]),perm=t.map(i=>t.indexOf(ix.get(key(mul(mul(g,V[i]),h)))));action[key(perm)]=(action[key(perm)]||0)+1;if(key(perm)==="0,1,2")kernel.push(g);let o=order(g);hist[o]=(hist[o]||0)+1}
let c=r===9?18:6,triangles=0,productTriples=0,pairs=0,common={};for(let i of R(171))for(let j of R(i))if(C[i][j]===c){pairs++;let n=R(171).filter(k=>C[i][k]===c&&C[j][k]===c).length;common[n]=(common[n]||0)+1;for(let k of R(j))if(C[i][k]===c&&C[j][k]===c){triangles++;if(key(mul(V[i],V[j]))===key(V[k]))productTriples++}}
tripleData[r]={stabilizer:st.length,elementOrders:hist,action,kernelOrders:kernel.map(order),triangles,productTriples,pairs,common};
}
function poly(A){let n=A.length,B=A.map(r=>r.map(BigInt)),M=R(n).map(i=>R(n).map(j=>BigInt(i===j))),tr=[],p=[1n];for(let k=1;k<=n;k++){M=B.map(r=>R(n).map(j=>r.reduce((s,x,i)=>s+x*M[i][j],0n)));tr.push(M.reduce((s,r,i)=>s+r[i],0n));let t=p.reduce((s,x,i)=>s+x*tr[k-i-1],0n);ck(t%BigInt(k)===0n,"newton");p.push(-t/BigInt(k))}return p.map(String)}
let vals=[...new Set(C[0])].sort((a,b)=>a-b),spectra={};for(let c of [18,6]){let shells=vals.map(v=>R(171).filter(i=>C[0][i]===v)),A=shells.map(s=>shells.map(t=>{let n=t.filter(j=>C[s[0]][j]===c).length;ck(s.every(i=>t.filter(j=>C[i][j]===c).length===n),"equitable");return n}));let v=R(171).map(i=>BigInt(i===0)),mom=[];for(let k=0;k<=20;k++){mom.push(String(v[0]*171n));v=R(171).map(i=>R(171).reduce((s,j)=>s+(C[i][j]===c?v[j]:0n),0n))}spectra[c]={shells:vals,sizes:shells.map(s=>s.length),quotient:A,polynomial:poly(A),traceMoments:mom}}
return {orders,triples:tripleData,spectra};
}
console.log(JSON.stringify(verify(paths.map(p=>JSON.parse(fs.readFileSync(path.join(__dirname,'../..',p),'utf8')))),null,2));
