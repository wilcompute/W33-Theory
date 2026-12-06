function faults(){
 const m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},ops=[];
 function macro(target,changes){let W=changes.filter(([i])=>i!==target).map(([b,s])=>({type:"SUM",a:target,b,s}));ops.push(...W.map(o=>({...o,s:-o.s})).reverse(),{type:"F",a:target,s:1},{type:"P",a:target,s:1},{type:"F",a:target,s:-1},...W)}
 for(let i=0;i<4;i++)macro(4+i,[[4+i,1],[i,1],[(i+1)%4,-1]]);macro(4,[[4,1],[5,1],[6,1],[7,1]]);for(let i=4;i<8;i++)ops.push({type:"P",a:i,s:1});
 function step(x,z,o){let a=o.a,b=o.b,s=o.s;if(o.type==="SUM"){x[b]=m(x[b]+s*x[a]);z[a]=m(z[a]-s*z[b])}else if(o.type==="F"){let y=x[a];x[a]=m(-s*z[a]);z[a]=m(s*y)}else z[a]=m(z[a]+2*s*x[a])}
 let patterns=[],map=new Map();for(let i=0;i<ops.length;i++){let o=ops[i],sites=o.type==="SUM"?[o.a,o.b]:[o.a];for(let f=1;f<9**sites.length;f++){let x=Array(8).fill(0),z=x.slice();sites.forEach((a,j)=>{let b=Math.floor(f/9**j)%9;x[a]=b%3;z[a]=Math.floor(b/3)});for(let j=i+1;j<ops.length;j++)step(x,z,ops[j]);let a=x.map((v,i)=>v+3*z[i]),k=a.join("");if(!map.has(k))map.set(k,{a,n:0});map.get(k).n++;patterns.push(a)}}
 let U=[...map.values()],n=patterns.length;ok(n===1912,"fault count");
 // CSS rows from actual level2 encoder; all equal for X and Z, logical vector norm1.
 const H=[];for(let i=0;i<3;i++)H.push(Array.from({length:9},(_,j)=>+(Math.floor(j/3)===i)));H.push([0,1,2,0,1,2,0,1,2]);let l=[0,0,0,0,1,2,0,2,1],syn=(v)=>H.flatMap(h=>[m(h.reduce((s,a,i)=>s+a*(v[i]%3),0)),m(h.reduce((s,a,i)=>s+a*Math.floor(v[i]/3),0))]).join(""),log=v=>[m(l.reduce((s,a,i)=>s+a*(v[i]%3),0)),m(l.reduce((s,a,i)=>s+a*Math.floor(v[i]/3),0))];
 const D=new Map(),put=v=>{let k=syn(v),a=log(v);if(!D.has(k))D.set(k,a)};put(Array(9).fill(0));for(let i=0;i<9;i++)for(let a=1;a<9;a++){let v=Array(9).fill(0);v[i]=a;put(v)}
 let weight2=[],degenerate=0;for(let i=0;i<9;i++)for(let j=i+1;j<9;j++)for(let a=1;a<9;a++)for(let b=1;b<9;b++){let v=Array(9).fill(0);v[i]=a;v[j]=b;put(v);weight2.push(v)}
 let hist={},pairs=0,bad=0;for(let v of weight2){let a=log(v),b=D.get(syn(v)),r=m(a[0]-b[0])+3*m(a[1]-b[1]);if(r)bad++;hist[r]=(hist[r]||0)+1}
 // per-block fault marginal, exact over all distinct physical columns. Fault type uniform, not gate-location uniform.
 let marg=Array.from({length:8},(_,i)=>Array.from({length:9},(_,a)=>patterns.filter(p=>p[i]===a).length)),rows=[],union=0,max=0;
 for(let i=0;i<8;i++){let fail=0;for(let j=0;j<9;j++)for(let k=j+1;k<9;k++)for(let a=0;a<9;a++)for(let b=0;b<9;b++){let v=Array(9).fill(0);v[j]=a;v[k]=b;let x=log(v),y=D.get(syn(v));if(x.some((z,i)=>m(z-y[i])!==0))fail+=marg[i][a]*marg[i][b]}let rate=fail/(36*n*n);union+=rate;max=Math.max(max,rate);rows.push({block:i,fail,rate})}
 // exact joint census using deterministic sample of uniform fault configurations from distinct columns.
 let seed=1837,rand=n=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Math.floor(seed/2**32*n)},samples=100000,logicalFail=0,gaussFail=0,undetectedLogical=0,phaseOnly=0;let look=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>Array.from({length:81},(_,k)=>{let v=Array(9).fill(0);v[i]=k%9;v[j]=Math.floor(k/9);let x=log(v),y=D.get(syn(v));return m(x[0]-y[0])+3*m(x[1]-y[1])})));
 for(let t=0;t<samples;t++){let i=rand(9),j=rand(8);if(j>=i)j++;let a=patterns[rand(n)],b=patterns[rand(n)],r=a.map((x,k)=>look[i][j][x+9*b[k]]),bad=r.some(Boolean),g=r.slice(0,4).some((x,k)=>m(r[4+k]%3-r[4+(k+3)%4]%3-x%3)!==0);logicalFail+=bad;gaussFail+=g;undetectedLogical+=bad&&!g;phaseOnly+=bad&&r.every(x=>x%3===0)}
 return {faultPatternsPerColumn:n,uniquePatterns:U.length,weightTwoErrors:weight2.length,weightTwoFailure:bad,weightTwoHistogram:hist,distinctColumnPairs:36*n*n,perBlock:rows,unionBound:Math.min(1,union),lowerBound:max,sample:{samples,logicalFail,gaussFail,undetectedLogical,phaseOnly}};
}
console.log(JSON.stringify(faults(),null,2));
