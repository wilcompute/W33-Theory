function flags(){
 const mod=x=>(x%3+3)%3,H=[...Array.from({length:3},(_,i)=>Array.from({length:9},(_,j)=>+(Math.floor(j/3)===i))),[0,1,2,0,1,2,0,1,2]],l=[0,0,0,0,1,2,0,2,1],syn=v=>H.flatMap(h=>[mod(h.reduce((s,a,i)=>s+a*(v[i]%3),0)),mod(h.reduce((s,a,i)=>s+a*Math.floor(v[i]/3),0))]).join(""),log=v=>[mod(l.reduce((s,a,i)=>s+a*(v[i]%3),0)),mod(l.reduce((s,a,i)=>s+a*Math.floor(v[i]/3),0))].join(""),pairs=[];
 for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){let M=new Map();for(let a=0;a<9;a++)for(let b=0;b<9;b++){let v=Array(9).fill(0);v[i]=a;v[j]=b;let s=syn(v),r=log(v);if(M.has(s)&&M.get(s)!==r)throw Error("within");M.set(s,r)}pairs.push({i,j,M})}
 let adj=pairs.map(a=>pairs.map(b=>[...a.M].some(([s,r])=>b.M.has(s)&&b.M.get(s)!==r))),degrees=adj.map(r=>r.filter(Boolean).length),edges=degrees.reduce((a,b)=>a+b,0)/2;
 let k7=pairs.map(({i})=>Math.min(i,6));if(adj.some((r,i)=>r.some((x,j)=>x&&k7[i]===k7[j])))throw Error("Kneser color");
 // exact DSATUR feasibility with symmetry breaking
 function color(k){let c=Array(36).fill(-1),nodes=0;function dfs(used,depth){nodes++;if(depth===36)return true;let i=-1,score=-1;for(let j=0;j<36;j++)if(c[j]<0){let s=new Set(adj[j].flatMap((x,t)=>x&&c[t]>=0?[c[t]]:[])).size*100+degrees[j];if(s>score){score=s;i=j}}let ban=new Set(adj[i].flatMap((x,t)=>x&&c[t]>=0?[c[t]]:[]));for(let a=0;a<Math.min(k,used+1);a++)if(!ban.has(a)){c[i]=a;if(dfs(Math.max(used,a+1),depth+1))return true;c[i]=-1}return false}let yes=dfs(0,0);return {k,yes,nodes,colors:yes?c:null}}
 let results=[];for(let k=1;k<=7;k++){let r=color(k);results.push(r);if(r.yes)break}
 return {pairs:pairs.map(({i,j})=>[i,j]),edges,degrees,results,guaranteed7:k7,adj};
}
console.log(JSON.stringify(flags(),null,2));
