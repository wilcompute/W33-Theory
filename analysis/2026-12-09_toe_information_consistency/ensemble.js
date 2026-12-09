function ensemble(){
const ck=(x,m)=>{if(!x)throw Error(m)},states=[{w:1/3,v:[1,0]},{w:1/3,v:[.5,Math.sqrt(3)/2]},{w:1/3,v:[.5,-Math.sqrt(3)/2]}],rho=Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>states.reduce((s,{w,v})=>s+w*v[i]*v[j],0)));ck(rho.every((r,i)=>r.every((x,j)=>Math.abs(x-Number(i===j)/2)<1e-15)),"same state");
let rows=[];for(let r of [.5,1,1.5,2,2.5,3,4,6]){let p=x=>x**(r/2)/(x**(r/2)+(1-x)**(r/2)),a=.5,b=states.reduce((s,{w,v})=>s+w*p(v[0]**2),0);ck((Math.abs(a-b)<1e-12)===(r===2),"ensemble");rows.push({exponent:r,orthogonal:a,nonorthogonal:b,difference:b-a});}
 // local purification steering: POVM effects 2 w |v><v| transpose equal real.
 const effects=states.map(({w,v})=>v.map(a=>v.map(b=>2*w*a*b)));let sum=effects.reduce((A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])),[[0,0],[0,0]]);ck(sum.every((r,i)=>r.every((x,j)=>Math.abs(x-Number(i===j))<1e-15)),"POVM");
 // stronger functional uniqueness from ensemble preparation equivalence, diagonal mixtures of real ± pure states.
 let checks=0;for(let a=1;a<40;a++)for(let b=a+1;b<=40;b++){let p=a/b,mixture=[{w:p,v:[1,0]},{w:1-p,v:[0,1]}],symmetric=[{w:.5,v:[Math.sqrt(p),Math.sqrt(1-p)]},{w:.5,v:[Math.sqrt(p),-Math.sqrt(1-p)]}];const R=S=>S[0].v.map((_,i)=>S[0].v.map((_,j)=>S.reduce((s,{w,v})=>s+w*v[i]*v[j],0)));let A=R(mixture),B=R(symmetric);ck(A.every((r,i)=>r.every((x,j)=>Math.abs(x-B[i][j])<1e-15)),"ensemble equality");checks++;}
 return {rho,POVM:effects,rows,diagonalEnsembleChecks:checks,proof:"if p_Z for pure state depends only on squared modulus x, diagonal mixture of eigenstates gives x by affine mixing and certainty on eigenstates, symmetric pure-state decomposition of same density matrix gives f(x). preparation equivalence forces f(x)=x. Entangled steering realizes both ensembles under ordinary quantum measurement; alternative Bob rule alone enables signaling. Does not establish all assumptions independently."};
}
console.log(JSON.stringify(ensemble(),null,2));
