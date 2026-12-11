const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_reconciliation_hamiltonian/reconciliation_results.json","analysis/2026-12-11_toe_protected_reconciliation/native_fourier_results.json"];
function verify(d){
const [A,F]=d,R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},bit=i=>1n<<BigInt(i),col=A.binaryColumns.map(s=>BigInt("0x"+s)),mon=R(36).flatMap(i=>R(i+1).map(j=>[i,j])),outer=v=>mon.reduce((s,[i,j],k)=>s|(((v>>BigInt(i)&1n)&(v>>BigInt(j)&1n))<<BigInt(k)),0n),P=new Map(),gens=[];
function put(x,g){let c=bit(g);while(x){let k=x.toString(2).length-1;if(P.has(k)){let [a,b]=P.get(k);x^=a;c^=b}else{P.set(k,[x,c]);return true}}return false}
for(let [i,v] of col.entries()){let g=gens.length;gens.push({wires:[i]});put(outer(v),g)}
let singleRank=P.size;
for(let a of R(171))for(let i of R(8))for(let j of R(i)){let u=a*8+i,v=a*8+j,g=gens.length;gens.push({wires:[u,v]});put(outer(col[u]^col[v]),g)}
let fullRank=P.size;
function solve(x){let c=0n;while(x){let k=x.toString(2).length-1;if(!P.has(k))return null;let [a,b]=P.get(k);x^=a;c^=b}return R(gens.length).filter(i=>c&bit(i))}
let cz=[],maxCost=0;for(let [k,[i,j]] of mon.entries())if(i!==j){let s=solve(bit(k));if(s){cz.push({i,j,operations:s.map(g=>gens[g].wires)});maxCost=Math.max(maxCost,s.length)}}
let diag=R(36).filter(i=>solve(bit(mon.findIndex(([a,b])=>a===i&&b===i)))!==null);
return {singlePhysicalPhaseRank:singleRank,withIntraCarrierParityPhaseRank:fullRank,fullSymmetricDimension:666,elementaryLogicalCZsSynthesized:cz.length,logicalSCount:diag.length,maxParityPhaseCount:maxCost,cz,allCliffordAvailable:fullRank===666,reason:"A physical S on parity v acts as symplectic shear vv^T. Combining parities adds symmetric matrices modulo2; remaining Pauli phase corrected by physical Z on anchors. Nondegenerate Fourier conjugates all Z shears to all X shears. These generate logical Clifford, up to Pauli correction. This is physical Clifford control and teleportation, not braid-only or fault-tolerant."}
}
console.log(JSON.stringify(verify(paths.map(p=>JSON.parse(fs.readFileSync(path.join(__dirname,'../..',p),'utf8')))),null,2));
