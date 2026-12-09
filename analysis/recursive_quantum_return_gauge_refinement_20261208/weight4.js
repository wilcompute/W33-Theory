// node weight4.js > weight4_results.json
function weight4(){
const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,assert=(x,m)=>{if(!x)throw Error(m||"assert")};
let pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))].map(x=>x.split("").map(Number)),adj=pts.map((a,i)=>R(40).map(j=>i!==j&&mod(a[0]*pts[j][2]+a[1]*pts[j][3]-a[2]*pts[j][0]-a[3]*pts[j][1])===0));
let m=new Map(),n=0;for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)m.set("d"+i+","+j,n++);for(let i=0;i<40;i++)for(let j=0;j<40;j++)for(let k=j+1;k<40;k++)if(i!==j&&i!==k&&!adj[j][k])m.set("s"+i+","+j+","+k,n++);assert(n===21300);
const d=(i,j)=>1n<<BigInt(m.get("d"+Math.min(i,j)+","+Math.max(i,j))),s=(i,j,k)=>adj[j][k]?d(i,j)^d(i,k):1n<<BigInt(m.get("s"+i+","+Math.min(j,k)+","+Math.max(j,k)));
let B=new Map(),rows=0,ops=0,ind=0;
for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)for(let k=j+1;k<40;k++)for(let l=k+1;l<40;l++){let a=[i,j,k,l],eq=[];for(let u=0;u<4;u++)for(let v=u+1;v<4;v++)if(adj[a[u]][a[v]]){let [p,q]=a.filter((_,w)=>w!==u&&w!==v);eq.push(s(a[u],p,q)^s(a[v],p,q))}if(!eq.length){ind++;continue}for(let r of eq.slice(1)){rows++;r^=eq[0];while(r){let b=r&-r,old=B.get(b);if(old===undefined){B.set(b,r);break}r^=old;ops++}}}
return {field:2,remainingVariables:n,independentQuadruples:ind,rows,rank:B.size,upperWeight4:n+ind-B.size,operations:ops}
}
console.log(JSON.stringify(weight4(),null,2));
