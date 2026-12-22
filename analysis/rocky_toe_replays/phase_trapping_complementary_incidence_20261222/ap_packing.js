console.log(JSON.stringify((()=>{
const mod=x=>(x%7+7)%7,edge=(a,b)=>[mod(a),mod(b)].sort((a,b)=>a-b).join(','),E=[],T=[];
for(let a=0;a<7;a++)for(let b=a+1;b<7;b++)E.push(edge(a,b));
for(let m=0;m<7;m++)for(let d=1;d<=3;d++){let s=[mod(m-d),m,mod(m+d)];T.push({m,d,s,e:[edge(s[0],s[1]),edge(s[1],s[2]),edge(s[0],s[2])]});}
const A=E.map(e=>T.map(t=>+t.e.includes(e))),B=Array.from({length:42},(_,i)=>i<21?A[i].flatMap((x,j)=>x?[21+j]:[]):A.flatMap((r,j)=>r[i-21]?[j]:[]));if(B.some(r=>r.length!==3))throw Error('degree');let distCounts={},girth=99;for(let i=0;i<42;i++){let d=Array(42).fill(-1),p=Array(42).fill(-1),q=[i];d[i]=0;for(let a of q)for(let b of B[a])if(d[b]<0){d[b]=d[a]+1;p[b]=a;q.push(b)}else if(p[a]!==b&&p[b]!==a)girth=Math.min(girth,d[a]+d[b]+1);let h=d.reduce((s,x)=>(s[x]=(s[x]||0)+1,s),{});const k=JSON.stringify(h);distCounts[k]=(distCounts[k]||0)+1;}
let partitions=0,near=0,nodes=0;function choose(rem,covered,sel){nodes++;near=Math.max(near,sel.length);if(covered===2**21-1){partitions++;return}for(let j=rem;j<21;j++){let mask=T[j].e.reduce((s,e)=>s|(1<<E.indexOf(e)),0);if(!(mask&covered))choose(j+1,covered|mask,[...sel,j]);}}
choose(0,0,[]);let gram=A.map(r=>A.map(s=>r.reduce((v,x,i)=>v+x*s[i],0)));let M=gram,trace=[];for(let n=1;n<=7;n++){trace.push(M.reduce((s,r,i)=>s+r[i],0));M=M.map(r=>gram.map((_,j)=>r.reduce((s,x,k)=>s+x*gram[k][j],0)));}
return {edges:E.length,triangles:T.length,girth,distCounts,partitions,maximumDisjointLoops:near,searchNodes:nodes,GramTraceMoments:trace};
})(),null,2));
