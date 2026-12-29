const A=x=>{if(!x)throw Error("check")},mod=x=>((x%3)+3)%3,v=(n,d)=>Array.from({length:d},(_,i)=>Math.floor(n/3**i)%3),sp=(a,b)=>mod(a.reduce((s,x,i)=>s+(i%2===0?x*b[i+1]-a[i+1]*b[i]:0),0));
let c=[1n],tab=[];for(let j=0;j<5;j++){let next=Array(c.length+2).fill(0n);for(let k=0;k<c.length;k++){let d=4*j-2*k+2,p=3n**BigInt(d),g=[1n,4n*p,(p-1n)*p/3n];for(let t=0;t<=2;t++)next[k+t]+=c[k]*g[t]*3n**BigInt(t)}c=next;tab.push({N:j+1,ranks:c.map(String),total:String(c.reduce((x,y)=>x+y))})}
A(tab[0].total==="325"&&tab[1].total==="3875689")
let checked=0;for(let d of [2,4,6,8,10]){let n=3**d;for(let u of [v(1,d),v(n-1,d),v(Math.floor(n/7),d).map((x,i)=>i===0?1:x)]){let t=0;for(let i=0;i<n;i++){if(sp(u,v(i,d))===2)t++;checked++}A(t===n/3)}}
const rank=(rows,dim)=>{let H=rows.map(x=>x.slice()),r=0;for(let i=0;i<dim&&r<H.length;i++){let j=H.findIndex((x,j)=>j>=r&&x[i]);if(j<0)continue;[H[r],H[j]]=[H[j],H[r]];if(H[r][i]===2)H[r]=H[r].map(x=>mod(2*x));for(let q=0;q<H.length;q++)if(q!==r&&H[q][i]){let t=H[q][i];H[q]=H[q].map((x,k)=>mod(x-t*H[r][k]))}r++}return r};
const reports=[];let witnesses=0;
for(let N=2;N<=8;N++)for(let hybrid of [false,true]){let S=[],pairs=Math.floor(N/2);
function put(entries){let x=Array(4*N).fill(0);for(let [i,j,a] of entries)x[4*i+j]=a;S.push(x)}
for(let i=0;i<pairs;i++){let j=N-1-i,copy=!hybrid||i%2===0;if(copy){put([[i,0,1],[i,2,1],[j,0,1],[j,2,1]]);put([[i,1,1],[i,3,2],[j,1,1],[j,3,2]])}else{put([[i,0,1],[j,2,1]]);put([[i,1,1],[j,3,2]]);put([[i,3,1]])}}
A(S.every(a=>S.every(b=>sp(a,b)===0)));
// Causality: no vector with all output coords from time i onward zero
// can have any input coords from i onward nonzero; check rank of projections.
for(let j=0;j<N;j++){let Y=S.map(s=>s.slice(4*j).filter((_,i)=>i%4>=2)),XY=S.map(s=>s.slice(4*j));A(rank(Y,2*(N-j))===rank(XY,4*(N-j)))}
let profile=[];for(let j=1;j<N;j++){let L=S.map(s=>s.slice(0,4*j)),R=S.map(s=>s.slice(4*j));let k=S.length-rank(R,4*(N-j)),l=S.length-rank(L,4*j),m=S.length-k-l,G=L.map(a=>L.map(b=>sp(a,b))),e=rank(G,S.length)/2,c=m-2*e;
let cross=0,ec=0;for(let i=0;i<pairs;i++)if(i<j&&N-1-i>=j){cross++;if(hybrid&&i%2!==0)ec++}A(e===ec&&c===2*(cross-ec));profile.push({e,c,D:3**(e+c)})}
reports.push({N,hybrid,profile});witnesses++}
console.log(JSON.stringify({tab,checked,witnesses,reports}));
