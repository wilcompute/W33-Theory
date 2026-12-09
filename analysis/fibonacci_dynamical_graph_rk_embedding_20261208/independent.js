// node independent.js > independent_results.json
function independent(){
const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))].map(x=>x.split("").map(Number)),adj=pts.map((a,i)=>R(40).reduce((m,j)=>i!==j&&mod(a[0]*pts[j][2]+a[1]*pts[j][3]-a[2]*pts[j][0]-a[3]*pts[j][1])===0?m|(1n<<BigInt(j)):m,0n)),counts=Array(41).fill(0n);let maxSet=[],calls=0;function go(mask,set){calls++;if(!mask){counts[set.length]++;if(set.length>maxSet.length)maxSet=set.slice();return}let bit=mask&(-mask),i=0;while((1n<<BigInt(i))!==bit)i++;go(mask^bit,set);go((mask^bit)&~adj[i],[...set,i])}go((1n<<40n)-1n,[]);return {counts:counts.slice(0,maxSet.length+1).map(String),total:counts.reduce((a,b)=>a+b,0n).toString(),maxIndependentSet:maxSet.map(i=>pts[i].join("")),calls}
}
console.log(JSON.stringify(independent(),null,2));
