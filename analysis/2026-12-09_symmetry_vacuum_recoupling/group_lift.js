function group(data){
 const ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3,ip=(a,b)=>(3*a.slice(0,5).reduce((s,x,i)=>s+x*b[i],0)+a[5]*b[5])/12,key=a=>a.join(","),neg=a=>a.map(x=>mod(-x)),I=Array.from({length:16},(_,i)=>Number(i%5===0)),mul=(A,B)=>{let C=Array(16);for(let j=0;j<4;j++)for(let i=0;i<4;i++)C[4*j+i]=(A[i]*B[4*j]+A[4+i]*B[4*j+1]+A[8+i]*B[4*j+2]+A[12+i]*B[4*j+3])%3;return C;},code=a=>a.reduceRight((s,x)=>s*3+x,0),norm=a=>a.find(x=>x)===2?neg(a):a;
 const R=data.rows.map(x=>x.root),all=R.flatMap(a=>[a,a.map(x=>-x)]),pos=all.filter(a=>a.find(x=>x)>0),ps=new Set(pos.map(key)),simple=pos.filter(a=>!pos.some(b=>ps.has(key(a.map((x,i)=>x-b[i]))))),gens=simple.map(a=>data.rows.find(x=>key(x.root)===key(a)||key(x.root)===key(a.map(x=>-x))).columns.flat());
 ck(gens.length===6,"generators");
 const matrices=[I],index=new Map([[code(I),0]]),word=[null],signs={},orders={},edges=[];let liftHist={};
 for(let i=0;i<matrices.length;i++){let A=matrices[i],row=[];for(let j=0;j<6;j++){let raw=mul(A,gens[j]),N=norm(raw),k=code(N),s=raw.find(x=>x);if(!index.has(k)){index.set(k,matrices.length);matrices.push(N);word.push([i,j]);}row.push([index.get(k),s]);signs[s]=(signs[s]||0)+1;}edges.push(row);}
 ck(matrices.length===51840,"group order");
 let hist={},multipliers={};const sym=(A)=>mod(A[0]*A[10]+A[1]*A[11]-A[2]*A[8]-A[3]*A[9]);
 for(let A of matrices){let m=sym(A);multipliers[m]=(multipliers[m]||0)+1;let B=A,n=1;while(code(norm(B))!==code(I)){B=mul(B,A);n++;ck(n<=30,"order");}let l=B[0]===1?n:2*n;hist[n]=(hist[n]||0)+1;let k=n+":"+l;liftHist[k]=(liftHist[k]||0)+1;}
 // normalized section cocycle along generator edges. For each pair sampled triples exact cocycle law.
 let tests=0;const coc=(A,B)=>mul(A,B).find(x=>x),prod=(A,B)=>norm(mul(A,B));for(let i=0;i<51840;i+=7){let A=matrices[i],B=matrices[(i*17+23)%51840],C=matrices[(i*31+5)%51840];ck(mod(coc(A,B)*coc(prod(A,B),C))===mod(coc(B,C)*coc(A,prod(B,C))),"cocycle");tests++;}
 return {projectiveOrder:matrices.length,linearGroupOrder:2*matrices.length,multipliers,projectiveOrders:hist,liftOrders:liftHist,generatorEdgeSigns:signs,generatorEdges:edges.length*6,cocycleTripleChecks:tests,simple,gens,section:{matrices,word,edges}};
}
const data=require('../2026-12-09_context_triality_cartan/reflection_intertwiners_results.json');const r=group(data);delete r.section;console.log(JSON.stringify(r,null,2));
