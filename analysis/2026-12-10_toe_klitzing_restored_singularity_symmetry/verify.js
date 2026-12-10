"use strict";
function verify(){
const I=n=>Array.from({length:n},(_,i)=>i),pop=x=>{let n=0;while(x){x&=x-1;n++}return n},ck=(x,m)=>{if(!x)throw Error(m)},per=p=>{let a=I(12);for(let [i,j] of p){a[i-1]=j-1;a[j-1]=i-1}return a},r=[[[5,10],[6,9],[7,12],[8,11]],[[1,6],[2,5],[3,8],[4,7]],[[5,9],[6,10],[7,11],[8,12]],[[5,8],[6,7],[9,12],[10,11]]].map(per),comp=(a,b)=>b.map(x=>a[x]),G=[I(12)],ix=new Map([[G[0].join(),0]]);
for(let g of G)for(let p of r){let h=comp(g,p),k=h.join();if(!ix.has(k)){ix.set(k,G.length);G.push(h)}}ck(G.length===96,"group");
let R=r.map(p=>G.map(g=>ix.get(comp(g,p).join()))),L=r.map(p=>G.map(g=>ix.get(comp(p,g).join()))),N=G.length;
function part(mask){let a=Array(N).fill(-1),B=[];for(let i=0;i<N;i++)if(a[i]<0){let b=[i];a[i]=B.length;for(let x of b)for(let j=0;j<4;j++)if(mask>>j&1&&a[R[j][x]]<0){a[R[j][x]]=B.length;b.push(R[j][x])}B.push(b)}return {a,B}}
let P=I(16).map(part),near=(i,j)=>i!==j&&(i===1||j===1);
function rank(a){let piv=new Map();for(let x of a)while(x){let i=x.toString(2).length-1;if(piv.has(i))x^=piv.get(i);else{piv.set(i,x);break}}return piv.size}
let word=Array(N).fill(null),Q0=[0];word[0]=[];for(let x of Q0)for(let j=0;j<4;j++)if(word[R[j][x]]===null){word[R[j][x]]=[...word[x],j];Q0.push(R[j][x])}let sigma=[2,1,0,3],diagram=word.map(w=>w.reduce((x,j)=>R[sigma[j]][x],0));ck(new Set(diagram).size===N&&R.every((a,j)=>a.every((x,i)=>diagram[x]===R[sigma[j]][diagram[i]])),"diagram automorphism");let out=[];
for(let m of [1,2,3,13,15]){
let valid=s=>{if(!s)return true;let todo=s;while(todo){let c=todo&-todo;for(let i=0;i<4;i++)if(c>>i&1)for(let j=0;j<4;j++)if(s>>j&1&&near(i,j))c|=1<<j;if(!(c&m))return false;todo&=~c}return true};
let F=I(4).map(d=>I(15).filter(s=>pop(s)===d&&valid(s)).flatMap(s=>{let extra=0;for(let j=0;j<4;j++)if(!(m>>j&1)&&!(s>>j&1)&&I(4).every(i=>!(s>>i&1)||!near(i,j)))extra|=1<<j;return P[s|extra].B.map((b,i)=>({s,mask:s|extra,b,i}))}));
let maps=F.map(a=>{let map=I(N).map(()=>[]);a.forEach((f,i)=>f.b.forEach(x=>map[x].push(i)));return map}),inc=F.map((a,d)=>F.map((b,e)=>a.map(f=>new Set(f.b.flatMap(x=>maps[e][x]).filter(j=>d<e?(f.s & F[e][j].s)===f.s:d>e?(f.s & F[e][j].s)===F[e][j].s:true)))));
let trans=0,diamond=0;for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)for(let c=b+1;c<4;c++)for(let x=0;x<F[a].length;x++)for(let y of inc[a][b][x])for(let z of inc[b][c][y])if(!inc[a][c][x].has(z))trans++;
for(let d=0;d<4;d++)for(let x of d===0?[-1]:I(F[d-1].length))for(let z of d===3?[-1]:I(F[d+1].length)){if(x!==-1&&z!==-1&&!inc[d-1][d+1][x].has(z))continue;let n=I(F[d].length).filter(y=>(x===-1||inc[d-1][d][x].has(y))&&(z===-1||inc[d+1][d][z].has(y))).length;if(n!==2)diamond++}
let flags=[];for(let i=0;i<F[0].length;i++)for(let j of inc[0][1][i])for(let k of inc[1][2][j])if(inc[0][2][i].has(k))for(let l of inc[2][3][k])if(inc[0][3][i].has(l)&&inc[1][3][j].has(l))flags.push([i,j,k,l]);
let C=I(4).map(d=>{let map=new Map();for(let f of flags)for(let s=1;s<16;s++)if(pop(s)===d+1){let t=I(4).filter(i=>s>>i&1).map(i=>i+":"+f[i]);map.set(t.join(),t)}return [...map.values()]});
let ranks=[0];for(let d=1;d<4;d++){let ix=new Map(C[d-1].map((t,i)=>[t.join(),i]));ranks.push(rank(C[d].map(t=>t.reduce((s,_,i)=>s^(1n<<BigInt(ix.get(t.filter((_,j)=>i!==j).join()))),0n))))}ranks.push(0);
let classes=F.flatMap((a,d)=>[...new Set(a.map(x=>x.s))].map(s=>({d,s,ids:I(a.length).filter(i=>a[i].s===s)}))),table=classes.map(a=>classes.map(b=>a.d===b.d?(a===b?a.ids.length:0):b.ids.filter(i=>inc[a.d][b.d][a.ids[0]].has(i)).length));
let local=[];for(let d of [0,3])for(let i of I(F[d].length)){let fs=flags.filter(f=>f[d]===i),C=I(3).map(k=>{let map=new Map();for(let f of fs)for(let s=1;s<16;s++)if(!(s>>d&1)&&pop(s)===k+1){let t=I(4).filter(j=>s>>j&1).map(j=>j+":"+f[j]);map.set(t.join(),t)}return [...map.values()]});let chi=C.reduce((s,a,i)=>s+(-1)**i*a.length,0);local.push({d,i,chi})}
let loc={};for(let a of local){let k=[a.d,a.chi].join();loc[k]=(loc[k]||0)+1}
let adj=flags.map(()=>[]);for(let d=0;d<4;d++){let g=new Map();flags.forEach((f,i)=>{let k=f.filter((_,j)=>j!==d).join();if(!g.has(k))g.set(k,[]);g.get(k).push(i)});for(let a of g.values())for(let x of a)for(let y of a)if(x!==y)adj[x].push([y,d])}
let disconnected=0;for(let mask=0;mask<15;mask++){let g=new Map();flags.forEach((f,i)=>{let k=f.filter((_,j)=>mask>>j&1).join();if(!g.has(k))g.set(k,[]);g.get(k).push(i)});for(let a of g.values()){let S=new Set([a[0]]),Q=[a[0]];for(let x of Q)for(let [y,d] of adj[x])if(!(mask>>d&1)&&!S.has(y)){S.add(y);Q.push(y)}if(S.size!==a.length)disconnected++}}

let n=flags.length,rr=I(4).map(d=>adj.map(a=>a.find(([_,j])=>j===d)[0])),parent=Array(n).fill(-1),pc=Array(n).fill(-1),q=[0];parent[0]=0;for(let v of q)for(let j=0;j<4;j++){let w=rr[j][v];if(parent[w]<0){parent[w]=v;pc[w]=j;q.push(w)}}
let aut=[],images=new Set(),sing=local.filter(x=>x.chi===1),singIndex=new Map(sing.map((x,i)=>[x.d+":"+x.i,i])),singAction=[];
for(let t=0;t<n;t++){let p=new Int32Array(n);p[0]=t;for(let v of q.slice(1))p[v]=rr[pc[v]][p[parent[v]]];let good=true;for(let j=0;j<4&&good;j++)for(let i=0;i<n;i++)if(p[rr[j][i]]!==rr[j][p[i]]){good=false;break}if(!good)continue;aut.push(t);let a=sing.map(x=>{let f=flags.findIndex(f=>f[x.d]===x.i);return singIndex.get(x.d+":"+flags[p[f]][x.d])});ck(a.every(x=>x!==undefined),"sing action");singAction.push(a);images.add(a.join())}
let singOrbits=[],singSeen=new Set();for(let i=0;i<sing.length;i++)if(!singSeen.has(i)){let a=[...new Set(singAction.map(p=>p[i]))];a.forEach(x=>singSeen.add(x));singOrbits.push(a.map(j=>[sing[j].d,sing[j].i]))}
let diagOK=I(4).every(i=>((m>>i)&1)===((m>>sigma[i])&1)),diagImage=null;
if(diagOK){let sm=s=>I(4).reduce((v,i)=>v|((s>>i&1)<<sigma[i]),0),map=F.map((a,d)=>a.map(f=>F[d].findIndex(g=>g.s===sm(f.s)&&g.b.includes(diagram[f.b[0]]))));ck(map.every(a=>a.every(x=>x>=0)&&new Set(a).size===a.length),"diagram face permutation");for(let d=0;d<4;d++)for(let e=d+1;e<4;e++)for(let i=0;i<F[d].length;i++)for(let j of inc[d][e][i])ck(inc[d][e][map[d][i]].has(map[e][j]),"diagram incidence");diagImage=sing.map(x=>singIndex.get(x.d+":"+map[x.d][x.i]))}
out.push({automorphismOrder:aut.length,singularActionOrder:images.size,singularOrbits:singOrbits,diagramSymmetry:diagOK,diagramSingularPermutation:diagImage,active:m,f:F.map(a=>a.length),flags:flags.length,trans,diamond,disconnected,orderComplex:C.map(a=>a.length),betti2:C.map((a,d)=>a.length-ranks[d]-ranks[d+1]),chi:C.reduce((s,a,i)=>s+(-1)**i*a.length,0),localLinks:loc,classes:classes.map(a=>[a.d,a.s,a.ids.length]),table})}
return {group:G.length,operations:out};
}
console.log(JSON.stringify(verify(),null,2));
