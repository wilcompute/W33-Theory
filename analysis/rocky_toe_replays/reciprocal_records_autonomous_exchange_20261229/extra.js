const P=a=>a.length?a.flatMap((x,i)=>P(a.filter((_,j)=>i!==j)).map(p=>[x,...p])):[[]],G=P([0,1,2,3]), id=G[0], idx=new Map(G.map((p,i)=>[p.join(""),i])), M=G.map(a=>G.map(b=>idx.get(b.map(i=>a[i]).join("")))), I=M.map(row=>row.indexOf(0)), C=(a,b)=>M[M[a][b]][I[a]], rep=x=>G.map((_,g)=>x.map(a=>C(g,a)).join(",")).sort()[0], B=(x,j)=>x.map((v,i)=>i===j?C(x[j],x[j+1]):i===j+1?x[j]:v), U=(x,j)=>B(B(x,j),j), classes=G.map((_,i)=>Math.min(...G.map((_,j)=>C(j,i)))), S=new Set();
for(let a=0;a<24;a++)for(let b=0;b<24;b++)for(let c=0;c<24;c++)S.add(rep([a,b,c,I[M[M[a][b]][c]]]));
let n={};let w;
for(const s of S){const x=s.split(",").map(Number), a=U(U(x,0),1),b=U(U(x,1),0);if(a.some((v,i)=>classes[v]!==classes[x[i]]||classes[b[i]]!==classes[x[i]]))throw Error("class");let d=rep(a)!==rep(b),p=a.some((u,i)=>a.some((v,j)=>j>i&&classes[M[u][v]]!==classes[M[b[i]][b[j]]]));n[[d,p]]=(n[[d,p]]||0)+1;if(d&&!p&&!w)w=[x,a,b].map(y=>y.map(i=>G[i]));}
console.log(JSON.stringify({states:S.size,n,w}));
