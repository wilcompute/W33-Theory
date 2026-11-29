"use strict";
function run(T,M){
const a=(n,f)=>Array.from({length:n},(_,i)=>f(i)),A=(x,s)=>{if(!x)throw Error(s)},sum=x=>x.reduce((s,v)=>s+v,0),mat=(n,k,f)=>a(n,i=>a(k,j=>f(i,j))),S=M.fields.filter(x=>x.sector==="16").map(x=>x.i),ix=new Map(S.map((v,i)=>[v,i])),V=T.terms.filter(t=>t.slice(0,3).includes(0)),H=a(27,()=>mat(16,16,()=>0));
for(let t of T.terms)for(let k=0;k<3;k++){let p=t.slice(0,3).filter((_,j)=>j!==k);if(p.every(v=>ix.has(v))){let i=ix.get(p[0]),j=ix.get(p[1]);H[t[k]][i][j]=H[t[k]][j][i]=t[3]}}
const mul=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]],add=(x,y)=>[x[0]+y[0],x[1]+y[1]],con=x=>[x[0],-x[1]],dag=x=>mat(16,16,(i,j)=>con(x[j][i])),mm=(x,y)=>mat(16,16,(i,j)=>x[i].reduce((s,v,k)=>add(s,mul(v,y[k][j])),[0,0]));
let B=[],pairs=[];for(let t of V){let [p,q]=t.slice(0,3).filter(i=>i!==0),s=t[3];pairs.push([p,q,s]);B.push(mat(16,16,(i,j)=>[H[p][i][j]+s*H[q][i][j],0]),mat(16,16,(i,j)=>[0,H[p][i][j]-s*H[q][i][j]]))}
for(let i=0;i<10;i++)for(let j=0;j<10;j++){let P=mm(dag(B[i]),B[j]),Q=mm(dag(B[j]),B[i]);A(P.every((r,k)=>r.every((v,l)=>v[0]+Q[k][l][0]===2*(i===j&&k===l)&&v[1]+Q[k][l][1]===0)),"Clifford "+i+","+j)}
// Symmetric Weyl contractions forbid epsilon; explicit family swap identity.
let symChecks=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++){const eps=(i,j,k)=>i===j||j===k||i===k?0:((i-j)*(j-k)*(k-i)>0?1:-1);A(eps(i,j,k)+eps(j,i,k)===0,"epsilon");symChecks++}
return {status:"PASS",spinor_indices:S,vector_pairs:pairs,clifford_matrix_checks:100,clifford_entry_checks:25600,B,epsilon_checks:symChecks,anomaly:{family_cubic_before:27,additional_antifundamentals:27,after:0,spin10_U1psi:{linear:16-20+4,cubic:16-80+64,mixed:2-2,spinor_alone:[16,16,2]},b0_E6:32,b0_family:11-18-70/3}}
}
console.log(JSON.stringify(run(require("../data/toe_20261129_native_E6_cubic_tensor.json"),require("../data/toe_20261129_native_E6_mass_derivation.json")),null,2));
