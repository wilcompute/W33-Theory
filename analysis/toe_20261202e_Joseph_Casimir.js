"use strict";
const calc=function calc(){
 const D=[78,8,162],M=[[-72,0,-108],[0,-18,-162],[-52,-8,-120]],mv=v=>M.map(r=>r.reduce((s,x,i)=>s+x*v[i],0));
 const eig=[[-180,[1,1,1]],[-36,[-3,9,1]],[6,[-36,-27,56/3]]];
 // obtain Cartan eigenvector via linear solve directly: (-78)a-108c=0 => a=-18c/13, b=-27c/4.
 const vectors=[{omega:-60,v:[1,1,1]},{omega:-12,v:[-3,9,1]},{omega:2,v:[-72,-351,52]}];
 for(const {omega,v} of vectors)if(mv(v).some((x,i)=>x!==3*omega*v[i]))throw Error("eigen");
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(D[i]*M[i][j]!==D[j]*M[j][i])throw Error("symmetry");
 // E6 and A2 Casimir of charged reps from trace indices, normalized root lengths 2.
 const c6= (60-24)*78/162,c3=(60-6)*8/162;
 if(c6!==52/3||c3!==8/3)throw Error("index");
 const c8=-240,cA=(0-c8)/8;
 // Harish-Chandra C2 of sl3 weight a,b: (2/3)(a²+b²+ab+3a+3b).
 const reps=[];for(let a=0;a<=12;a++)for(let b=0;b<=12;b++)if(2*(a*a+b*b+a*b+3*a+3*b)===3*cA)reps.push({a,b,dimension:(a+1)*(b+1)*(a+b+2)/2,cubicNumerator:(a-b)*(2*a+b+3)*(a+2*b+3)});
 // symmetric degree Hilbert counts classical nilcone 8 vars mod deg2,3
 const bin=(n,k)=>{if(n<k)return 0;let z=1;for(let i=1;i<=k;i++)z=z*(n-i+1)/i;return z};
 const h=Array.from({length:9},(_,n)=>bin(n+7,7)-bin(n+5,7)-bin(n+4,7)+bin(n+2,7));
 return {dimensions:D,omega_times3:M,eigenvectors:vectors,chargedCasimirs:[c6,c3],Joseph_relation:"-3 C6+9 C3+Cm=0",Casimir_relation:"C8=4 C6-8 C3",Joseph_C8:c8,reduced_C3:cA,dominant_integral_candidates:reps,nilcone_Hilbert:h,scope:"Necessary quadratic relation in nonzero ordinary quantum Hamiltonian reduction; no flatness, generation, cubic central character or nonvanishing proof."}
};
console.log(JSON.stringify(calc(),null,2));
