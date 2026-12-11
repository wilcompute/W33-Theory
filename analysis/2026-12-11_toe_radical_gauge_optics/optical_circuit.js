const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-11_toe_exchange_phase_dynamics/witt_factorization_results.json","analysis/2026-12-11_toe_orientation_scalar_dynamics/recoupling_blocks_results.json","analysis/2026-12-10_toe_projective_vacuum_defects/transported_recoupling_results.json"];
function verify(d){
const F=JSON.parse(d[0]),B=JSON.parse(d[1]),A=JSON.parse(d[2]),R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%8+8)%8,pop=x=>(x&1)+((x>>1)&1),perms=a=>a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(y=>[x,...y])):[[]],Ps=perms(R(4)),W=R(4).map(i=>R(4).map(j=>4*(pop(i&j)%2)));
function decomp(H){for(let p of Ps)for(let q of Ps){let a=R(4).map(i=>mod(H[i][0]-W[p[i]][q[0]])),b=R(4).map(j=>mod(H[0][j]-W[p[0]][q[j]]-a[0]));if(R(4).every(i=>R(4).every(j=>mod(a[i]+W[p[i]][q[j]]+b[j])===H[i][j])))return {p,q,a,b}}throw Error("not Walsh")}
let ds=F.factorization.map(f=>({col:f.columnHadamards.map(x=>decomp(x.H)),row:f.rowHadamards.map(x=>decomp(x.H))}));
const z=p=>[Math.cos(p*Math.PI/4),Math.sin(p*Math.PI/4)],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],scale=(a,s)=>a.map(x=>x*s),norm=a=>a[0]**2+a[1]**2;
let c=B.components.filter(x=>x.rows.length===12)[0],f=F.factorization[0],target=c.rows.map(i=>c.cols.map(j=>{let e=A.F[i].find(x=>x.j===j);return e?e.c.reduce((s,v,k)=>add(s,scale(z(k),v/Math.sqrt(e.den))),[0,0]):[0,0]}));
let ops=[];
function emitH(modes,H){let t=decomp(H);ops.push({kind:"phase",modes,phases:t.b});ops.push({kind:"perm",modes,map:t.q});for(let bit of [1,2]){let pairs=R(4).filter(i=>!(i&bit)).map(i=>[modes[i],modes[i^bit]]);ops.push({kind:"hadamard",pairs})}ops.push({kind:"perm",modes,map:R(4).map(i=>t.p.indexOf(i))});ops.push({kind:"phase",modes,phases:t.a})}
// From U R = L† M, R† acts first; each column H is original (not conjugated).
for(let x of f.columnHadamards)emitH(x.cols,x.H);
let map=R(12).map(j=>f.monomial.findIndex(x=>x.j===j));ops.push({kind:"perm",modes:R(12),map});ops.push({kind:"phase",modes:R(12),phases:f.monomial.map(x=>{let k=x.a.findIndex(Boolean);return k+(x.a[k]<0?4:0)})});
// L† is transpose of stored H (L used conjugate H on rows).
for(let x of f.rowHadamards)emitH(x.rows,R(4).map(i=>R(4).map(j=>x.H[j][i])));
function apply(input,eta=1,balanced=false){let x=input.map(a=>a.slice());for(let o of ops){if(o.kind==="phase"){o.modes.forEach((i,j)=>x[i]=mul(x[i],z(o.phases[j])))}else if(o.kind==="perm"){let y=o.modes.map(i=>x[i]);o.map.forEach((j,i)=>x[o.modes[j]]=y[i])}else{let seen=new Set();for(let [i,j] of o.pairs){let a=x[i],b=x[j];x[i]=scale(add(a,b),Math.sqrt(eta/2));x[j]=scale(add(a,scale(b,-1)),Math.sqrt(eta/2));seen.add(i);seen.add(j)}if(balanced){} }}
return x}
let U=R(12).map(j=>apply(R(12).map(i=>[Number(i===j),0]))),err=Math.max(...R(12).flatMap(i=>R(12).map(j=>Math.sqrt(norm(add(U[j][i],scale(target[i][j],-1)))))));ck(err<1e-12,"circuit");
let loss=[0,.1,.2,.5,1].map(db=>{let eta=10**(-db/10),cases=R(12).map(j=>{let y=apply(R(12).map(i=>[Number(i===j),0]),eta),p=y.reduce((s,x)=>s+norm(x),0),a=y.reduce((s,x,i)=>add(s,mul([target[i][j][0],-target[i][j][1]],x)),[0,0]);return {p,f: norm(a)/p}});return {db,minimumSurvival:Math.min(...cases.map(x=>x.p)),meanSurvival:cases.reduce((s,x)=>s+x.p,0)/12,minimumConditionalFidelity:Math.min(...cases.map(x=>x.f)),balancedSurvival:eta**4}});
return {walshEquivalentHadamards:ds.length*4,allDecompositions:ds,representativeCircuit:ops,balancedBeamSplitters:ops.filter(x=>x.kind==="hadamard").reduce((s,x)=>s+x.pairs.length,0),parallelMixingDepth:4,maxMatrixError:err,loss};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
