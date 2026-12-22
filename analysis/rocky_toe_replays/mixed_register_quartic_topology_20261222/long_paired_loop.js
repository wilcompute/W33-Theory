console.log(JSON.stringify((()=>{
// Minimal paired-hop word order when a five-edge qutrit loop is matched
// onto three oriented ququart edges with multiplicities 2,2,1.
const mod=(x,m)=>(x%m+m)%m,groups=[0,0,1,1,2];
let best=Array.from({length:4},()=>Array(3).fill(Infinity)),wit=Array.from({length:4},()=>Array(3).fill(null)),checks=0;
for(let b=0;b<3;b++){let opts=Array.from({length:12},(_,i)=>i-6).filter(x=>mod(x,3)===b);
function go(v){if(v.length<groups.length){for(let x of opts)go([...v,x]);return;}checks++;let s=[0,0,0];v.forEach((x,i)=>s[groups[i]]+=x);if(!s.every(x=>mod(x,4)===mod(s[0],4)))return;let a=mod(s[0],4),cost=v.reduce((z,x)=>z+Math.abs(x),0);if(cost<best[a][b]){best[a][b]=cost;wit[a][b]=v;}}
go([]);}
if(best[2][1]!==6||best[1][1]!==11||best[3][1]!==11)throw Error('order');
return {best,wit,checks};
})(),null,2));
