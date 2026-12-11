const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_phase_defect_gravity/results.json","analysis/2026-12-10_toe_orientation_quantum/geometry_results.json"];
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},par=x=>{let s=0;while(x){x&=x-1n;s^=1}return s},bit=(x,i)=>Number(x>>BigInt(i)&1n),sel=JSON.parse(d[0]).selection.find(x=>x.label==="57"),K=sel.kernelHex.map(x=>BigInt("0x"+x)),n=56,mon=R(n).map(i=>[i,i]).concat(R(n).flatMap(j=>R(j).map(i=>[i,j]))),mat=c=>{let A=Array(n).fill(0n);mon.forEach(([i,j],k)=>{if(i!==j&&bit(c,k)){A[i]|=1n<<BigInt(j);A[j]|=1n<<BigInt(i)}});return A},M=K.map(mat),act=(A,x)=>A.reduce((s,v,i)=>s|(BigInt(par(v&x))<<BigInt(i)),0n);
function elim(A){let P=new Map();for(let x of A)while(x){let k=x.toString(2).length-1;if(P.has(k))x^=P.get(k);else{P.set(k,x);break}}return P}
function kernel(A,n){let P=elim(A),free=R(n).filter(i=>!P.has(i));return free.map(j=>{let x=1n<<BigInt(j);for(let [k,v] of [...P].sort((a,b)=>a[0]-b[0]))if(par(v&x))x|=1n<<BigInt(k);ck(A.every(v=>!par(v&x)),"kernel");return x})}
let B=kernel(M[2],n),C=kernel(M[0],n);ck(B.length===36&&C.length===20&&elim(B.concat(C)).size===56,"split");
let P=B.map(x=>B.reduce((s,y,i)=>s|(BigInt(par(x&act(M[0],y)))<<BigInt(i)),0n)),Q=B.map(x=>B.reduce((s,y,i)=>s|(BigInt(par(x&act(M[1],y)))<<BigInt(i)),0n));
function inverse(A){let m=A.length,B=A.map((x,i)=>x|(1n<<BigInt(i+m)));for(let i of R(m)){let j=B.findIndex((x,j)=>j>=i&&bit(x,i));ck(j>=0,"invert");[B[j],B[i]]=[B[i],B[j]];for(let k of R(m))if(k!==i&&bit(B[k],i))B[k]^=B[i]}return B.map(x=>x>>BigInt(m))}
const m=B.length,mul=(A,B)=>A.map(x=>R(m).reduce((s,i)=>bit(x,i)?s^B[i]:s,0n)),J=mul(inverse(P),Q),J2=mul(J,J),Id=R(m).map(i=>1n<<BigInt(i)),isF4=J2.every((x,i)=>(x^J[i]^Id[i])===0n);
let J3=mul(J2,J),order3=J3.every((x,i)=>x===Id[i]);
let group=JSON.parse(d[1]).cohomology_symmetry.find(x=>x.label==="57").generators.map(g=>g.map(x=>BigInt("0x"+x))),colAct=(A,x)=>A.reduce((s,v,i)=>bit(x,i)?s^v:s,0n),Jnative=x=>{let coords=B.reduce((s,v,i)=>s|(BigInt(par(x&act(M[1],v)))<<BigInt(i)),0n),coeff=act(inverse(P),coords);return colAct(B,coeff)};
let commute=0;for(let g of group)for(let b of B){ck(Jnative(colAct(g,b))===colAct(g,Jnative(b)),"commutation");commute++}
return {dimension36:B.length,dimension20:C.length,intersection:0,isF4,order3,commutationChecks:commute,Jrows:J.map(x=>x.toString(16)),basis36:B.map(x=>x.toString(16)),basis20:C.map(x=>x.toString(16))};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
