const C=require('../data/toe_20261130_signed_e6_cubic.json'),R=require('../data/toe_20261201_susy_amax_consistency.json');
function run(C,R){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,v)=>s+v,0),dot=(a,b)=>sum(a.map((v,i)=>v*b[i])),ok=(v,m)=>{if(!v)throw Error(m)},gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const W=C.weights,dir=[2,2,2,-3,-3,0,0,0],lam=W.map(w=>dot(w,dir)/2);ok(lam.every(Number.isInteger),"eigenvalues");
const powers=[2,5,6],gr=powers.map(p=>{let v=I(8).map(i=>p*sum(W.map((w,j)=>w[i]*lam[j]**(p-1))));return [...v.slice(0,5),sum(v.slice(5))]});
let coeff=null;for(let i=0;i<6&&!coeff;i++)for(let j=i+1;j<6&&!coeff;j++){let [a,b,c]=gr.map(r=>r[i]),[d,e,f]=gr.map(r=>r[j]),z=[b*f-c*e,c*d-a*f,a*e-b*d];if(z.some(Boolean)){let g=z.reduce(gcd,0);coeff=z.map(v=>v/g);if(coeff.at(-1)<0)coeff=coeff.map(v=>-v)}}
ok(I(6).every(i=>sum(coeff.map((v,j)=>v*gr[j][i]))===0),"exact gradient");
const poly2=l=>sum(powers.map((p,i)=>coeff[i]*p*(p-1)*l**(p-2))),lev=[...new Set(lam)].sort((a,b)=>a-b);
let H=I(27).map(()=>I(27).map(()=>I(27).map(()=>0)));for(let {t,sign} of C.triples)for(let i of t){let [j,k]=t.filter(x=>x!==i);H[i][j][k]=H[i][k][j]=sign}
let matter=[10,11].map(i=>{let active=I(27).filter(j=>H[i][j].some(Boolean)),free=I(27).filter(j=>!active.includes(j));ok(active.length===10,"mass rank");let count={};for(let j of free)count[lam[j]]=(count[lam[j]]||0)+1;return {Higgs:i,massive:active,massless:free,hypercharge6Y:count}});
let r=R.R;let operators=[["Tr A²",2*r[6]],["Tr A⁵",5*r[6]],["Tr A⁶",6*r[6]],["H_A³",3*r[2]],["H_A² H_B",2*r[2]+r[4]],["H_A H_B²",r[2]+2*r[4]],["H_B³",3*r[4]],["Hbar_A³",3*r[3]],["Hbar_B³",3*r[5]],["Hbar_A A² H_A",r[3]+2*r[6]+r[2]],["Hbar_B A² H_B",r[5]+2*r[6]+r[4]],["(Hbar_A H_B)²",2*(r[3]+r[4])],["(Hbar_B H_A)²",2*(r[5]+r[2])]].map(([name,R])=>({name,R,dimension:1.5*R,RGexponent:3-1.5*R}));
return {powers,coeff,gradients:gr,eigenvalues:lev,polySecondDerivative:lev.map(l=>poly2(l)),matter,operators,scope:"Exact integer critical adjoint trace combination at supplied E6 Cartan alignment, and massless matter hypercharge multiplicities. Operator dimensions conditional on prior SCFT and operators nonzero in chiral ring, no claim irrelevant operators arise on UV-complete trajectory."}}
console.log(JSON.stringify(run(C,R),null,2));
