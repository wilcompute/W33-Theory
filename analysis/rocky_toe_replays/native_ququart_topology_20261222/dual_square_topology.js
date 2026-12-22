console.log(JSON.stringify((()=>{
// Ternary zero-character Lagrangian rays and exact Bargmann phases in Z[omega].
const add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c-b*d],conj=([a,b])=>[a-b,-b],pow=[[1,0],[0,1],[-1,-1]],mod=x=>(x%3+3)%3,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function rays(n){let d=2*n,D=3**n,output=[];
function piv(a,k){if(!k)return [a];let res=[];for(let x=(a.at(-1)??-1)+1;x<=d-k;x++)res.push(...piv([...a,x],k-1));return res;}
const sp=(u,v)=>mod(dot(u.slice(0,n),v.slice(n))-dot(u.slice(n),v.slice(0,n)));
for(let ps of piv([],n)){const B=ps.map(p=>Array.from({length:d},(_,j)=>+(p===j))),free=[];for(let i=0;i<n;i++)for(let j=ps[i]+1;j<d;j++)if(!ps.includes(j))free.push([i,j]);
for(let k=0;k<3**free.length;k++){let x=k;for(let [i,j] of free){B[i][j]=x%3;x=Math.floor(x/3)}if(!B.every((u,i)=>B.slice(i+1).every(v=>sp(u,v)===0)))continue;
let V=Array.from({length:D},()=>[0,0]);for(let k=0;k<D;k++){let x=k,c=B.map(()=>{let a=x%3;x=Math.floor(x/3);return a});let w=Array.from({length:d},(_,j)=>mod(B.reduce((s,row,i)=>s+c[i]*row[j],0)));let a=w.slice(0,n),b=w.slice(n),z=a.reduce((s,x,i)=>s+x*3**i,0);V[z]=add(V[z],pow[mod(2*dot(a,b))]);}
let norm=V.reduce((s,[a,b])=>s+a*a+b*b-a*b,0);if(!norm)throw Error("zero ray");output.push({V,norm});
}}
return output;}

const V=rays(2),N=V.length,G=V.map(v=>V.map(w=>v.V.reduce((s,x,i)=>add(s,mul(conj(x),w.V[i])),[0,0])));
const adj=(a,b)=>{if(a===b)return false;let [x,y]=G[a][b];return 3*(x*x+y*y-x*y)===V[a].norm*V[b].norm;};

function presentation(adj,N,G){const edges=[],idx=new Map();for(let a=0;a<N;a++)for(let b=a+1;b<N;b++)if(adj(a,b)){idx.set(a+","+b,edges.length);edges.push([a,b]);}
const visited=new Set([0]),tree=new Set(),q=[0];for(let a of q)for(let b=0;b<N;b++)if(adj(a,b)&&!visited.has(b)){visited.add(b);q.push(b);tree.add(idx.get(Math.min(a,b)+","+Math.max(a,b)));}
if(tree.size!==39)throw Error("tree");
let cols=new Map(edges.map((_,i)=>i).filter(i=>!tree.has(i)).map((e,i)=>[e,i])),rows=[],words=[],neg=0,pos=0;
for(let a=0;a<N;a++)for(let c=a+1;c<N;c++)if(!adj(a,c)){
let ns=Array.from({length:N},(_,i)=>i).filter(i=>adj(a,i)&&adj(c,i));
for(let i=0;i<ns.length;i++)for(let j=i+1;j<ns.length;j++){let b=ns[i],d=ns[j];if(adj(b,d)||a>b||a>d)continue;
if(G){let z=mul(mul(G[a][b],G[b][c]),mul(G[c][d],G[d][a]));if(z[1]!==0||!z[0])throw Error('phase');if(z[0]<0)neg++;else pos++;}else pos++;
let row=new Map();for(let [u,v] of [[a,b],[b,c],[c,d],[d,a]]){let e=idx.get(Math.min(u,v)+","+Math.max(u,v));if(cols.has(e))row.set(cols.get(e),u<v?1n:-1n);}
rows.push(row); words.push([[a,b],[b,c],[c,d],[d,a]].flatMap(([u,v])=>{let e=idx.get(Math.min(u,v)+','+Math.max(u,v));return cols.has(e)?[(cols.get(e)+1)*(u<v?1:-1)]:[];}));
}}
if(rows.length!==1620||edges.length!==240)throw Error("counts");

const inv=w=>w.slice().reverse().map(x=>-x),reduce=w=>{let t=[];for(let x of w){if(t.at(-1)===-x)t.pop();else t.push(x);}while(t.length>1&&t[0]===-t.at(-1))t=t.slice(1,-1);return t;};
let rel=words.map(reduce).filter(w=>w.length),elim=[],peak=0;
while(true){let bi=-1,ix=-1,best=Infinity;for(let i=0;i<rel.length;i++){let w=rel[i];if(w.length>=best)continue;let c=new Map();for(let x of w)c.set(Math.abs(x),(c.get(Math.abs(x))??0)+1);let j=w.findIndex(x=>c.get(Math.abs(x))===1);if(j>=0){bi=i;ix=j;best=w.length;}}
if(bi<0)break;let w=rel[bi],a=w[ix],g=Math.abs(a),r=w.slice(ix+1).concat(w.slice(0,ix));let replacement=a>0?inv(r):r,rev=inv(replacement);rel.splice(bi,1);const set=new Map();for(let w of rel){let q=reduce(w.flatMap(x=>x===g?replacement:x===-g?rev:[x]));if(q.length){if(q.length>10000)throw Error("too long");peak=Math.max(peak,q.length);set.set(q.join(','),q);}}rel=[...set.values()];elim.push(g);}
return {squares:pos+neg,negative:neg,generators:cols.size,eliminated:elim.length,remaining:[...new Set(rel.flatMap(w=>w.map(Math.abs)))],relators:rel,peak};
}
const points=[];for(let i=0;i<4;i++)for(let j=0;j<3**(3-i);j++){let a=Array(4).fill(0),x=j;a[i]=1;for(let k=i+1;k<4;k++){a[k]=x%3;x=Math.floor(x/3);}points.push(a);}
const P=(i,j)=>i!==j&&mod(dot(points[i].slice(0,2),points[j].slice(2))-dot(points[i].slice(2),points[j].slice(0,2)))===0;
const dual=presentation(adj,N,G),primal=presentation(P,points.length,null);
if(dual.eliminated!==200||primal.eliminated!==200||dual.relators.some(r=>r.length!==4)||primal.relators.some(r=>r.length!==2)||dual.negative!==0)throw Error("topology");
const phase=([a,b])=>b===0?(a>0?0:2):2*a===b?(b>0?1:3):(()=>{throw Error('not fourth root')})();
let triple=[0,0,0,0],edgePhase=[0,0,0,0],squares=0;for(let a=0;a<N;a++)for(let b=a+1;b<N;b++)if(adj(a,b)){edgePhase[phase(G[a][b])]++;for(let c=b+1;c<N;c++)if(adj(b,c)&&adj(c,a)){let s=(phase(G[a][b])+phase(G[b][c])+phase(G[c][a]))%4;triple[s]++;}}
if(triple[0]||triple[2]||triple[1]+triple[3]!==160)throw Error('triangle character');

// Enumerate the 40 tetrahedral cliques and show primitive phase support minimum.
const stars=new Map();
for(let a=0;a<N;a++)for(let b=a+1;b<N;b++)if(adj(a,b))for(let c=b+1;c<N;c++)if(adj(a,c)&&adj(b,c)){
 let v=[a,b,c,...Array.from({length:N},(_,i)=>i).filter(i=>adj(a,i)&&adj(b,i)&&adj(c,i))].sort((x,y)=>x-y);
 if(v.length!==4)throw Error('clique');stars.set(v.join(),v);
}
if(stars.size!==40)throw Error('star count');
let edgeOpposition=0;for(let v of stars.values())for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
 let a=v[i],b=v[j],other=v.filter(x=>x!==a&&x!==b),t=x=>(phase(G[a][b])+phase(G[b][x])+phase(G[x][a]))%4;
 if((t(other[0])+t(other[1]))%4!==0||t(other[0])%2!==1)throw Error('face orientation');edgeOpposition++;
}
if(edgePhase[1]+edgePhase[2]+edgePhase[3]!==120)throw Error('upper support');
const modp=x=>(x%101+101)%101,invp=x=>{for(let y=1;y<101;y++)if(x*y%101===1)return y;throw Error('not invertible');};
let B=[...stars.values()].map(v=>Array.from({length:N},(_,i)=>+v.includes(i))),A=B.map(r=>[...r]),piv=[],r=0;
for(let j=0;j<N;j++){let i=A.findIndex((v,k)=>k>=r&&v[j]);if(i<0)continue;[A[r],A[i]]=[A[i],A[r]];let q=invp(A[r][j]);A[r]=A[r].map(x=>x*q%101);for(let k=0;k<N;k++)if(k!==r){let c=A[k][j];if(c)A[k]=A[k].map((x,l)=>modp(x-c*A[r][l]));}piv.push(j);r++;}
let free=Array.from({length:N},(_,i)=>i).filter(i=>!piv.includes(i)),balanced=0,exampleColor=null;
for(let mask=0;mask<1<<free.length;mask++){let y=Array(N).fill(0);free.forEach((j,i)=>y[j]=mask>>i&1?1:-1);let ok=true;for(let i=0;i<piv.length;i++){let v=modp(-free.reduce((s,j)=>s+A[i][j]*y[j],0));if(v!==1&&v!==100){ok=false;break}y[piv[i]]=v===1?1:-1;}
if(ok&&B.every(row=>row.reduce((s,b,i)=>s+b*y[i],0)===0)){balanced++;if(!exampleColor)exampleColor=y;}
}
return {dual:{...dual,edgePhase,trianglePhase:triple,edgeOpposition,primitiveMinSupport:120,balancedBinaryGaugeAssignments:balanced,binaryMinimumSupport:balanced?80:null,starRank:r,exampleColor},primal:{...primal,negative:null},logicalGroundDimensions:[2,3,4,6,8,12].map(q=>({q,primal:q%2===0?2:1,dual:q%4===0?4:q%2===0?2:1}))};
})(),null,2));
