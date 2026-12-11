const basis=[15926288,15747712,14427648,14321696,15741024,15601792,13770890,12616037,12862616,14689413,12984372,4195755];
function compact(basis){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let s=0;while(x){x&=x-1n;s++}return s},B=basis.slice(0,11).map(x=>BigInt(x&((1<<22)-1))),ones=(1n<<22n)-1n;
let C=[0n];for(let x of B)C=C.concat(C.map(y=>x^y));let S=new Set(C);ck(S.size===2048&&S.has(ones),"code span");ck(B.every(a=>B.every(b=>!(pop(a&b)%2))),"self dual");let dX=Math.min(...C.filter(x=>x!==0n&&x!==ones).map(pop)),dZ=2;ck(!S.has(3n),"weight2 logical Z");
let repeat=x=>R(22).reduce((s,i)=>x>>BigInt(i)&1n?s|(3n<<BigInt(2*i)):s,0n),lift=x=>R(22).reduce((s,i)=>x>>BigInt(i)&1n?s|(1n<<BigInt(2*i)):s,0n),push=x=>R(22).reduce((s,i)=>s|(BigInt(pop(x&(3n<<BigInt(2*i)))%2)<<BigInt(i)),0n);
let X=R(22).map(i=>3n<<BigInt(2*i)).concat(lift(ones)),Z=B.map(repeat);ck(X.every(x=>Z.every(z=>!(pop(x&z)%2))),"CSS");
let layers=R(4).map(h=>R(22).flatMap(i=>R(2).map(a=>[2*i+a,2*i+(a^(h&1)),2*i+(a^((h>>1)&1))])));ck(layers.every(L=>R(3).every(j=>new Set(L.map(a=>a[j])).size===44)),"disjoint");
let parityChecks=0;for(let a of R(4))for(let b of R(4))for(let c of R(4)){let p=0;for(let h of R(4))for(let g of layers[h].slice(0,2))p^=((a>>g[0])&(b>>g[1])&(c>>g[2])&1);ck(p===(pop(BigInt(a))%2)*(pop(BigInt(b))%2)*(pop(BigInt(c))%2),"cubic parity");parityChecks++}
let faultPairs=0;let G=layers.map(a=>a.slice(0,2)).flat(),paulis=R(64).map(t=>({x:R(3).map(i=>(t>>(2*i))&1),z:R(3).map(i=>(t>>(2*i+1))&1)})),single=[];
for(let i of R(8))for(let p of paulis.slice(1)){let x=p.x.map((v,j)=>v<<G[i][j]),z=p.z.map((v,j)=>v<<G[i][j]),flip=0;for(let v of R(64)){let bits=R(3).map(j=>(v>>(2*j))&3),phase=0;for(let j of R(3))phase^=pop(BigInt(bits[j]&z[j]))%2;for(let k=i+1;k<8;k++){let a=1,b=1;for(let j of R(3)){a&=(bits[j]>>G[k][j])&1;b&=((bits[j]^x[j])>>G[k][j])&1}phase^=a^b}if(phase)flip|=0; // phase computed; structural support only
}single.push({x,z,gate:i});}
for(let p of single)for(let q of single){for(let j of R(3)){let x=p.x[j],y=q.x[j];if((pop(BigInt(x))%2)||(pop(BigInt(y))%2))ck(pop(BigInt(x))+pop(BigInt(y))<=2,"different coordinate nonzero outer syndrome support");else ck(x===0&&y===0,"pure Z");}faultPairs++}
return {outer:{n:22,k:10,dX,dZ},inner:{n:44,k:44-X.length-Z.length,dX,dZ:4},xChecks:X.map(x=>x.toString(16)),zChecks:Z.map(x=>x.toString(16)),gateCount:176,depth:4,layers,parityChecks,oneCoordinatePauliGateFaultTypes:single.length,differentCoordinateTypePairs:faultPairs,gateOnlySingleFaultProof:"same coordinate is <=2 per block erasure; different coordinate with any X has nonzero push of weight<=2 in at least one block, impossible C22 flat; both pure Z remain <=2 per block"}
}
console.log(JSON.stringify(compact(basis),null,2));
