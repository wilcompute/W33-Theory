const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_hidden_graph_recoupling/projective_graph_results.json","analysis/2026-12-10_toe_projective_vacuum_defects/projective_lift_results.json"];
function verify(d){
 const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},P=JSON.parse(d[0]).edgeToConjugatePair,g=JSON.parse(d[1]).outerPermutation,stars=R(57).map(i=>R(171).filter(j=>P[j].edge.split(",").includes(String(i)))),opp=stars.map(a=>a.map(i=>g[i])),inc=stars.map(a=>opp.map(b=>a.some(i=>b.includes(i)))),edges=[],ix=new Map(),adj=R(114).map(()=>[]);
 for(let i of R(57))for(let j of R(57))if(inc[i][j]){let k=edges.length+1;edges.push([i,57+j]);ix.set(i+","+j,k);adj[i].push([57+j,k]);adj[57+j].push([i,k])}
 let queue=[0],seen=new Set(queue),tree=new Set();for(let i of queue)for(let [j,k] of adj[i])if(!seen.has(j)){seen.add(j);queue.push(j);tree.add(k)}ck(seen.size===114&&tree.size===113,"tree");
 function reduce(w){let a=[];for(let x of w)if(x){if(a.at(-1)===-x)a.pop();else a.push(x)}while(a.length>1&&a[0]===-a.at(-1)){a.shift();a.pop()}return a}
 let rel=[];for(let i of R(57))for(let j of R(i)){let L=R(57).filter(k=>inc[i][k]&&inc[j][k]);for(let a of R(L.length))for(let b of R(a)){let u=ix.get(i+","+L[a]),v=ix.get(j+","+L[a]),w=ix.get(j+","+L[b]),z=ix.get(i+","+L[b]);rel.push(reduce([u,-v,w,-z].filter(x=>!tree.has(Math.abs(x)))))}}
 let allRelCount=rel.length,gens=new Set(R(684).map(i=>i+1).filter(i=>!tree.has(i))),steps=[],inv=w=>w.slice().reverse().map(x=>-x);
 // Tietze eliminate a generator appearing exactly once in a shortest available relation.
 while(gens.size){let best=null;for(let [j,w] of rel.entries()){if(!w.length)continue;if(best&&w.length>best.w.length)continue;let hist={};for(let x of w)hist[Math.abs(x)]=(hist[Math.abs(x)]||0)+1;let i=w.findIndex(x=>hist[Math.abs(x)]===1);if(i>=0&&(!best||w.length<best.w.length))best={j,w,i};if(best?.w.length===1)break}if(!best)break;
 let {j,w,i}=best,x=w[i],t=w.slice(i+1).concat(w.slice(0,i)),replacement=x>0?inv(t):t,a=Math.abs(x);ck(!replacement.some(y=>Math.abs(y)===a),"elimination");steps.push({generator:a,relationLength:w.length,replacement});gens.delete(a);
 rel=rel.filter((_,k)=>k!==j).map(w=>reduce(w.flatMap(y=>y===a?replacement:y===-a?inv(replacement):[y]))).filter(w=>w.length);
 if(rel.some(w=>w.length>100000))throw Error("word growth");
 }
 let hist={};for(let x of steps)hist[x.relationLength]=(hist[x.relationLength]||0)+1;
 return {spanningTreeEdges:[...tree],initialGenerators:571,initialRelations:allRelCount,eliminated:steps.length,remainingGenerators:[...gens],remainingRelators:rel,eliminationLengths:hist,steps,simplyConnected:gens.size===0};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
