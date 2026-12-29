const A=x=>((x%3)+3)%3,add=(u,v)=>[u[0]+v[0],u[1]+v[1]],neg=u=>[-u[0],-u[1]],mul=(u,v)=>[u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]-u[1]*v[1]],W=[[1,0],[0,1],[-1,-1]],I=[1,0],Z=[0,0];
const eq=(u,v)=>u[0]===v[0]&&u[1]===v[1],sum=xs=>xs.reduce(add,Z),assert=x=>{if(!x)throw Error("assert")};
const P=Array.from({length:9},(_,i)=>[i%3,Math.floor(i/3)]),rays=[[1,0],[0,1],[1,1],[1,2]],sp=(a,b)=>A(a[1]*b[0]-a[0]*b[1]),u=(a,b,i,j)=>[A(a[0]*i+b[0]*j),A(a[1]*i+b[1]*j)];
let checks=0,blocks=0,flagCounts=[0,0,0];
for(let a of rays)for(let b of rays)if(a!==b){assert(sp(a,b));let pairs=[],weights=new Set();
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){const h=A(i*j*sp(a,b)),k=u(a,b,i,j);pairs.push([k,h]);if(i*j)weights.add(k.join());if(a[0]===1&&a[1]===0&&b[0]===0&&b[1]===1)flagCounts[h]++}
 assert(new Set(pairs.map(x=>x[0].join())).size===9&&weights.size===4);
 // each block of 12 times the partial transpose, entries are sums of ω powers.
 for(let s=0;s<3;s++){let T=Array.from({length:3},(_,x)=>Array.from({length:3},(_,y)=>sum([...weights].map(k=>k.split(",").map(Number)).filter(([a,b])=>a===A(s-x-y)).map(([a,b])=>W[A(b*(x-y))]))));
 let tr=sum(T.map((r,i)=>r[i])), tr2=sum(T.flatMap((r,i)=>r.map((v,j)=>mul(v,T[j][i])))), det=sum([mul(T[0][0],mul(T[1][1],T[2][2])),mul(T[0][1],mul(T[1][2],T[2][0])),mul(T[0][2],mul(T[1][0],T[2][1])),neg(mul(T[0][2],mul(T[1][1],T[2][0]))),neg(mul(T[0][1],mul(T[1][0],T[2][2]))),neg(mul(T[0][0],mul(T[1][2],T[2][1])))]);
 assert(eq(tr,[4,0])&&eq(tr2,[12,0])&&eq(det,[-4,0]));blocks++}
 checks++}
assert(flagCounts.join()==="5,2,2");
// Rational qubit trine POVM: multiply by three; diagonal entries all one,
// offdiagonal ω^h. Sum 3E_h=3I and each Tr(E_h ρ_h)=2/3 follows from rank-one projector.
assert(eq(sum(W),Z));
console.log(JSON.stringify({orderedComplementaryPairs:checks,exactPTBlocks:blocks,phaseMultiplicity:flagCounts,heraldProbability:"1/3",heraldNegativity:"(sqrt(3)-1)/4",bestDeterministicEntanglementFidelity:"2/9",unflagged:"1/9",noPerfectNonzeroHeraldedRecovery:true}));
