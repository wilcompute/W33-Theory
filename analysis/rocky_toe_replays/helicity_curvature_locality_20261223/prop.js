
const A=(x,m='assert')=>{if(!x)throw Error(m)};
const mod=(x,n)=>(x%n+n)%n;
function make(p,q=p,free=false){
 const v=[],ids=new Map();
 for(let x=0;x<q;x++)for(let y=0;y<q;y++)for(let l=0;l<(free?1:p+1);l++)if(free||(l===p?y%p===0:mod(x+l*y,p)===0)){ids.set([x,y,l].join(','),v.length);v.push([x,y,l])}
 let adj=v.map(([x,y,l])=>{let b=new Set();for(let [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]])for(let k=0;k<(free?1:p+1);k++)if(free||k!==l){let j=ids.get([mod(x+dx,q),mod(y+dy,q),k].join(','));if(j!==undefined)b.add(j)}return [...b]});
 A(adj.every((r,i)=>r.length>0&&r.every(j=>adj[j].includes(i))));
 return {p,q,free,v,adj}
}
function analyzed(g){
 let {v,adj}=g,N=v.length,D=adj.map(x=>x.length),maxD=Math.max(...D),minD=Math.min(...D),edges=D.reduce((a,b)=>a+b)/2,diam=0,loads=new Map();
 for(let i=0;i<N;i++){let dist=Array(N).fill(-1),par=Array(N).fill(-1),q=[i];dist[i]=0;for(let k=0;k<q.length;k++)for(let j of adj[q[k]])if(dist[j]<0){dist[j]=dist[q[k]]+1;par[j]=q[k];q.push(j)}A(q.length===N);diam=Math.max(diam,...dist);for(let t=0;t<N;t++)for(let j=t;j!==i;j=par[j]){let k=j<par[j]?j+','+par[j]:par[j]+','+j;loads.set(k,(loads.get(k)||0)+dist[t])}}
 let maxLoad=Math.max(...loads.values()),lower=Math.max(4/(N*diam),2*N/maxLoad);
 let f=v.map((z,i)=>Math.sin(123.4567*i)+Math.cos(34.5678*i)),z;
 function normalize(a){let mean=a.reduce((a,b)=>a+b)/N,norm=0;for(let i=0;i<N;i++){a[i]-=mean;norm+=a[i]*a[i]}norm=Math.sqrt(norm);return a.map(x=>x/norm)}
 f=normalize(f);
 for(let t=0;t<30000;t++){z=f.map((x,i)=>x*(1-D[i]/(2*maxD))+adj[i].reduce((a,j)=>a+f[j],0)/(2*maxD));f=normalize(z)}
 let Lf=f.map((x,i)=>D[i]*x-adj[i].reduce((a,j)=>a+f[j],0)),rq=f.reduce((a,x,i)=>a+x*Lf[i],0),res=Math.hypot(...Lf.map((x,i)=>x-rq*f[i]));A(rq>=lower-1e-10);
 return {p:g.p,q:g.q,N,edges,diam,minD,maxD,maxLoad,gapLower:lower,gapRayleighUpper:rq,gapResidual:res}
}
let data=[],graphs=[make(2,8),make(3,3,true),make(5),make(19)];
for(let g of graphs)data.push(analyzed(g));
function bright(g,Delta,sign){
 let {p,v,adj}=g;A(g.q===p&&!g.free);
 let O=v.flatMap((z,i)=>z[0]===0&&z[1]===0?[i]:[]),B=v.flatMap((z,i)=>z[0]||z[1]?[i]:[]),idx=new Map(B.map((v,i)=>[v,i])),ba=B.map(i=>adj[i].filter(j=>idx.has(j)).map(j=>idx.get(j)));
 let u=O.map(i=>+adj[i].some(j=>v[j][0]!==0)),w=O.map(i=>+adj[i].some(j=>v[j][1]!==0)),wgt=u.map((x,i)=>x+sign*w[i]),norm=Math.hypot(...wgt);wgt=wgt.map(x=>x/norm);
 let z=B.map(i=>adj[i].filter(j=>O.includes(j)).reduce((s,j)=>s+wgt[O.indexOf(j)],0)),normZ=z.reduce((a,b)=>a+b*b,0),eig=sign===1?4*p-2:2;A(Math.abs(normZ-eig)<1e-10);
 function response(e){let a=Delta+e,x=z.map(t=>t/a),sum=x.reduce((s,t,i)=>s+t*z[i],0);for(let r=0;r<240;r++){x=ba.map(v=>v.reduce((s,j)=>s+x[j],0)/a);sum+=x.reduce((s,t,i)=>s+t*z[i],0)}return sum}
 let lo=0,hi=eig/(Delta-4);for(let t=0;t<70;t++){let m=(lo+hi)/2;if(response(m)>m)lo=m;else hi=m}let e=(lo+hi)/2,lower=2*eig/(Math.sqrt((Delta+4)**2+4*eig)+Delta+4),upper=2*eig/(Math.sqrt((Delta-4)**2+4*eig)+Delta-4);A(e>=lower-1e-12&&e<=upper+1e-12);
 return {p,Delta,sign,eig,negativeEnergy:-e,epsilonLower:lower,epsilonUpper:upper,residual:Math.abs(e-response(e))}
}
let brightRows=[];for(let g of graphs.slice(2))for(let D of [5,10,20,100])for(let sign of [1,-1])brightRows.push(bright(g,D,sign));
const ps=[2,5,19],sizes=[3,6,20],N=27360;let blocks=[];for(let mask=0;mask<8;mask++){let m=144,k=1;for(let i=0;i<3;i++)if(mask>>i&1)k*=sizes[i];else m*=ps[i]*ps[i]-1;blocks.push({active:ps.filter((_,i)=>mask>>i&1),labels:m,allowed:k,dimension:m*k})}
A(blocks.reduce((a,b)=>a+b.dimension,0)===360*N);console.log(JSON.stringify({data,brightRows,blocks,physicalDimension:360*N,overlapSimultaneouslyFrozen:360*N-144*360,productGapLower:Math.min(...data.map(x=>x.gapLower)),productGapRayleighUpper:Math.min(...data.map(x=>x.gapRayleighUpper))},null,2));
