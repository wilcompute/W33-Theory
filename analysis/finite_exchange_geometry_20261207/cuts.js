// node cuts.js
function verifyCuts(){
const assert=(x,msg)=>{if(!x)throw Error(msg||"assertion failed")},sum=a=>a.reduce((s,x)=>s+x,0);
const graphs=[{n:3,e:[[0,1],[1,2]]},{n:3,e:[[0,1],[1,2],[2,0]]},{n:4,e:[[0,1],[1,2],[2,3],[3,0]]},{n:4,e:[[0,1],[1,2],[2,3],[3,0],[0,2]]},{n:4,e:[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]}];
let cases=[];
for(const {n,e} of graphs)for(const C of [1,2]){
 let feasible=new Set(),flows=0;function f(i,b){if(i===e.length){feasible.add(b.join(","));flows++;return}let [u,v]=e[i];for(let x=-C;x<=C;x++){b[u]+=x;b[v]-=x;f(i+1,b);b[u]-=x;b[v]+=x}}f(0,Array(n).fill(0));
 let limits=Array(n).fill(0);for(let [u,v] of e){limits[u]+=C;limits[v]+=C}
 let checked=0,allowed=0;
 function demands(i,b){if(i===n-1){let x=-sum(b);if(Math.abs(x)>limits[i])return;let a=[...b,x],pass=true;for(let s=1;s<(1<<n)-1;s++){let net=sum(a.filter((_,j)=>(s>>j)&1)),cap=C*e.filter(([u,v])=>((s>>u)^(s>>v))&1).length;if(Math.abs(net)>cap){pass=false;break}}assert(pass===feasible.has(a.join(",")));checked++;allowed+=+pass;return}for(let x=-limits[i];x<=limits[i];x++)demands(i+1,[...b,x])}demands(0,[]);
 assert(allowed===feasible.size);cases.push({vertices:n,edges:e.length,C,flows,checked,allowed});
}
return {cases,total_demands:sum(cases.map(x=>x.checked)),total_flows:sum(cases.map(x=>x.flows)),scope:"All integer balanced demands inside vertex degree bounds; symmetric integral capacity; every cut condition iff legal flux."}
}
console.log(JSON.stringify(verifyCuts(),null,2));
