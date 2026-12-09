function processor(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),assert=(x,m)=>{if(!x)throw Error(m||"assert")},dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),mod=x=>(x%3+3)%3;
let p=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))],v=p.map(x=>x.split("").map(Number)),adj=v.map((a,i)=>v.map((b,j)=>i!==j&&mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])===0)),N=40;
let clique=[];for(let a=0;a<N&&!clique.length;a++)for(let b=a+1;b<N&&!clique.length;b++)for(let c=b+1;c<N&&!clique.length;c++)for(let d=c+1;d<N&&!clique.length;d++){let q=[a,b,c,d];if(q.every((x,i)=>q.slice(i+1).every(y=>adj[x][y])))clique=q}assert(clique.length===4);
let H=(a,q)=>R(8).map(i=>(a[i&~(1<<q)]+(i>>q&1?-1:1)*a[i|1<<q])/Math.sqrt(2)),CZ=(a,q,r)=>a.map((x,i)=>(i>>q&1)&&(i>>r&1)?-x:x),Z=(a,q)=>a.map((x,i)=>i>>q&1?-x:x),gates=[];
let CNOT=(q,r)=>gates.push(["H",r],["CZ",q,r],["H",r]);CNOT(0,2);CNOT(1,2);gates.push(["Z",2]);CNOT(1,2);CNOT(0,2);
let T=gates.length,apply=(a,g)=>g[0]==="H"?H(a,g[1]):g[0]==="CZ"?CZ(a,g[1],g[2]):Z(a,g[1]),histories=[],err=0;
for(let i=0;i<4;i++){let a=R(8).map(j=>+(j===i)),h=[a];for(let g of gates){a=apply(a,g);h.push(a)}err=Math.max(err,...a.map((x,j)=>Math.abs(x-(j===i?(-1)**((i&1)^(i>>1&1)):0))));histories.push(h)}
let clock=[];function bin(n,k){let a=1;for(let i=1;i<=k;i++)a=a*(n-i+1)/i;return a}let max=0;for(let t of [.1,.3,.7,1,1.4,Math.PI/2]){let prob=R(T+1).map(j=>bin(T,j)*Math.sin(t)**(2*j)*Math.cos(t)**(2*(T-j)));max=Math.max(max,Math.abs(sum(prob)-1));clock.push({t,probFinish:prob[T]})}
let route=[];function routing(tokens){let pos=R(N),seq=[],fixed=new Set();for(let i=0;i<tokens.length;i++){let target=clique[i],start=pos.indexOf(tokens[i]),queue=[start],prev=new Map([[start,-1]]);for(let j=0;j<queue.length&&!prev.has(target);j++)for(let k=0;k<N;k++)if(adj[queue[j]][k]&&!fixed.has(k)&&!prev.has(k)){prev.set(k,queue[j]);queue.push(k)}assert(prev.has(target));let path=[target];while(path.at(-1)!==start)path.push(prev.get(path.at(-1)));path.reverse();for(let j=1;j<path.length;j++){let a=path[j-1],b=path[j];[pos[a],pos[b]]=[pos[b],pos[a]];seq.push([a,b])}fixed.add(target)}assert(tokens.every((x,i)=>pos[clique[i]]===x));for(let [a,b] of seq.slice().reverse())[pos[a],pos[b]]=[pos[b],pos[a]];assert(pos.every((x,i)=>x===i));return seq}
for(let g of gates){let tokens=g[0]==="CZ"?[4*g[1]+2,4*g[1]+3,4*g[2]+2,4*g[2]+3]:R(4).map(i=>4*g[1]+i),seq=routing(tokens);route.push({gate:g,swaps:seq.length,edges:seq.map(([a,b])=>[p[a],p[b]])})}
assert(err<1e-12&&max<1e-12&&12+2*(T+1)===40);
return {clockSteps:T,clockLevels:T+1,physicalQutrits:12+2*(T+1),routeClique:clique.map(i=>p[i]),route,totalRoutingSwaps:2*sum(route.map(x=>x.swaps)),parityReturnResidual:err,clockNormalizationResidual:max,clock,maxClockCoupling:Math.max(...R(T).map(i=>Math.sqrt((i+1)*(T-i))))}
}
console.log(JSON.stringify(processor(),null,2));
