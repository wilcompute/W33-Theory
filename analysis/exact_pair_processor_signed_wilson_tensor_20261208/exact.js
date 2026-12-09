function exact(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let N=8,words=[];for(let i=0;i<N;i++)words.push(R(N).map(j=>j===i?2:0));for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)words.push(R(N).map(k=>+(k===i||k===j)));
let vecs=[[1,-1,0,0],[0,0,1,-1]].map(a=>a.map(x=>x/Math.sqrt(2))),code=vecs.flatMap(a=>vecs.map(b=>words.map(w=>{let i=w.slice(0,4).indexOf(1),j=w.slice(4).indexOf(1);return i<0||j<0?0:a[i]*b[j]})));
let pairs=[[2,6],[2,7],[3,6],[3,7]],cups=pairs.map(([i,j])=>words.map(a=>a.every((v,k)=>k===i||k===j||v===0)&&a[i]+a[j]===2?(a[i]===1?-1:1)/Math.sqrt(3):0)),res=0;
for(let i=0;i<4;i++){let v=code[i],h=v.map((_,k)=>sum(cups.map(u=>dot(u,v)*u[k])));res=Math.max(res,...h.map((x,k)=>Math.abs(x-(i===3?v[k]/3:0))))}
let sw=(i,j,v)=>v.map((_,k)=>v[k===i?j:k===j?i:k]),hx=v=>R(4).map(k=>sw(0,2,v)[k]+sw(1,3,v)[k]-sw(0,3,v)[k]-sw(1,2,v)[k]),hz=v=>R(4).map(k=>sw(0,1,v)[k]-sw(2,3,v)[k]);let sx=0,sz=0;for(let i=0;i<2;i++){sx=Math.max(sx,...hx(vecs[i]).map((x,k)=>Math.abs(x-2*vecs[1-i][k])));sz=Math.max(sz,...hz(vecs[i]).map((x,k)=>Math.abs(x-(i?2:-2)*vecs[i][k])))}
assert(Math.max(res,sx,sz)<1e-12);
// all pair singlets internal annihilate code; symmetric pair exchange penalty selects 2 of 3 highest states.
let mod=x=>(x%3+3)%3,pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))].map(x=>x.split("").map(Number)),adj=(a,b)=>mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])===0;
let cycles=[];for(let a=0;a<40;a++)for(let b=a+1;b<40;b++)for(let c=b+1;c<40;c++)for(let d=c+1;d<40;d++){let q=[a,b,c,d];for(let j=1;j<4;j++){let p=[q[0],q[j]],r=q.filter(x=>!p.includes(x));if(p.every(i=>r.every(k=>adj(pts[i],pts[k]))))cycles.push({p:p.map(i=>pts[i].join("")),r:r.map(i=>pts[i].join(""))})}}
return {crossProjectorResidual:res,singleXResidual:sx,singleZResidual:sz,logicalCZTime:3*Math.PI,physicalWeight2Dimension:words.length,W33K22Count:cycles.length,W33example:cycles[0]}
}
console.log(JSON.stringify(exact(),null,2));
