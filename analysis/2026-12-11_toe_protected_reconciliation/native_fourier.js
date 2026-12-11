const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_protected_reconciliation/full_quadratic_image_results.json","analysis/2026-12-11_toe_native_tensor_exchange/native_tensor_results.json","analysis/2026-12-11_toe_reconciliation_hamiltonian/reconciliation_results.json"];
function verify(d){
const [Q,F,C]=d,R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},bit=i=>1n<<BigInt(i),rows=Q.nativeFormRows.map(s=>BigInt("0x"+s)),mon=R(36).flatMap(i=>R(i).map(j=>[i,j])),par=x=>{let z=0;while(x){x&=x-1n;z^=1}return z};
function polar(q){let a=Array(36).fill(0n);for(let [k,[i,j]] of mon.entries())if(q&bit(36+k)){a[i]|=bit(j);a[j]|=bit(i)}return a}
function elim(a){let p=new Map();for(let x of a){while(x){let k=x.toString(2).length-1;if(p.has(k))x^=p.get(k);else{p.set(k,x);break}}}return p.size}
let total=rows.reduce((s,x)=>s^x,0n),best=0,q=0n,chosen=[],remaining=R(171),profile=[];while(remaining.length&&best<36){let k=-1,r=best;for(let i of remaining){let a=elim(polar(q^rows[i]));if(a>r){r=a;k=i;if(r===Math.min(36,best+8))break}}if(k<0)break;q^=rows[k];best=r;chosen.push(k);remaining=remaining.filter(i=>i!==k);profile.push(r)}
ck(best===36,"nondegenerate");let B=polar(q),aug=B.map((x,i)=>x|bit(36+i));for(let j of R(36)){let k=aug.findIndex((x,i)=>i>=j&&Boolean(x&bit(j)));ck(k>=0,"invert");[aug[j],aug[k]]=[aug[k],aug[j]];for(let i of R(36))if(i!==j&&aug[i]&bit(j))aug[i]^=aug[j]}
let inv=aug.map(x=>x>>36n);ck(B.every((x,i)=>inv.reduce((s,y,j)=>x&bit(j)?s^y:s,0n)===bit(i)),"inverse");
// The local cross coupling for polar determinant is a product of CZ gates between local coordinates; count four field pairings.
const mul=(a,b)=>{let z=(b&1?a:0)^(b&2?a<<1:0);return z&4?z^7:z},trace=x=>x^mul(x,x),lp=R(8).map(i=>R(8).map(j=>{let a=i>>1,b=j>>1;return (a+b===3)?trace(mul(1<<(i&1),1<<(j&1))):0})),localCZ=lp.reduce((s,r)=>s+r.reduce((a,b)=>a+b,0),0);
let check=0;for(let i of R(36))for(let j of R(36)){ck(par(B[i]&bit(j))===par(B[j]&bit(i)),"sym");check++}
let logicalCols=C.binaryColumns.map(s=>BigInt("0x"+s)),Sspan=elim(logicalCols),gram=R(36).map(i=>logicalCols.reduce((s,x)=>x&bit(i)?s^x:s,0n));
return {symmetricAllCarrierPolarRank:elim(polar(total)),symmetricAllCarrierQuadraticANF:total.toString(16),selectedCarriers:chosen,rankProfile:profile,nondegeneratePolar:B.map(x=>x.toString(16)),inversePolar:inv.map(x=>x.toString(16)),localCrossCZCount:localCZ,totalCrossCZCount:localCZ*chosen.length,logicalSingleBitPhaseSpan:Sspan,naiveBinaryPairingRank:elim(gram),basisSymmetryChecks:check,teleportation:"Prepare second encoded |+>^36, apply bilinear phase (-1)^(x^T B y), measure all first-code physical bits in X basis. Outcome m induces logical character G^T m. Correct output by known X translation B^-1 G^T m to obtain Fourier transform F_B. All operations supplied but no generic logical Hadamard required; basis change B yields standard logical Fourier."};
}
console.log(JSON.stringify(verify(paths.map(p=>JSON.parse(fs.readFileSync(path.join(__dirname,'../..',p),'utf8')))),null,2));
