"use strict";
const calc=function calc(){
 const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a),f=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]},add=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]),neg=a=>f(-a[0],a[1]),inv=a=>f(a[1],a[0]),sum=a=>a.reduce(add,f(0)),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(+(i===j)))),mm=(a,b)=>a.map(r=>b[0].map((_,j)=>sum(r.map((x,i)=>mul(x,b[i][j]))))),tr=a=>a[0].map((_,i)=>a.map(r=>r[i])),plus=(a,b)=>a.map((r,i)=>r.map((x,j)=>add(x,b[i][j]))),sc=(a,c)=>a.map(r=>r.map(x=>mul(x,c))),minus=(a,b)=>plus(a,sc(b,f(-1))),same=(a,b)=>a.every((r,i)=>r.every((x,j)=>eq(x,b[i][j]))),I=eye(5),diag=a=>I.map((r,i)=>r.map(x=>mul(x,f(a[i]))));
 function inverse(a){let n=a.length,A=a.map((r,i)=>r.concat(eye(n)[i]));for(let i=0;i<n;i++){let j=A.findIndex((r,k)=>k>=i&&r[i][0]);if(j<0)throw Error("singular");[A[i],A[j]]=[A[j],A[i]];let u=inv(A[i][i]);A[i]=A[i].map(x=>mul(x,u));for(let j=0;j<n;j++)if(j!==i){let u=A[j][i];A[j]=A[j].map((x,k)=>add(x,neg(mul(u,A[i][k]))))}}return A.map(r=>r.slice(n))}
 const Q=diag([-1,-1,1,1,1]),pairs=[];let signs=[];for(let m=0;m<32;m++){let a=Array.from({length:5},(_,i)=>m>>i&1?-1:1);if(a.reduce((a,b)=>a*b,1)===1)signs.push(diag(a))}
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){let A=I.map(r=>r.map(()=>f(0)));A[i][j]=f(1);A[j][i]=f(-1);if(!signs.some(g=>same(mm(g,mm(A,g)),sc(A,f(-1)))&&same(mm(g,mm(Q,g)),Q)))throw Error("fixed direction");pairs.push([i,j])}
 // General rational skew generators and noncommuting Cayley loops.
 let A=I.map(r=>r.map(()=>f(0))),B=I.map(r=>r.map(()=>f(0)));A[0][1]=f(1,3);A[1][0]=f(-1,3);A[2][4]=f(1,5);A[4][2]=f(-1,5);B[1][2]=f(2,7);B[2][1]=f(-2,7);B[0][3]=f(1,4);B[3][0]=f(-1,4);
 const cay=a=>mm(plus(I,a),inverse(minus(I,a))),icay=h=>mm(minus(h,I),inverse(plus(h,I)));
 let H=cay(A),K=cay(B),AB=mm(H,K),R=icay(AB);
 for(let a of [H,K,AB])if(!same(mm(a,tr(a)),I))throw Error("orthogonal");
 if(!same(icay(H),A)||!same(icay(K),B)||!same(cay(R),AB)||same(mm(H,K),mm(K,H)))throw Error("Cayley");
 let formula=mm(inverse(minus(I,A)),mm(plus(A,B),mm(inverse(plus(I,mm(A,B))),minus(I,A))));if(!same(formula,R))throw Error("composition");
 let g=cay(sc(A,f(2)));if(!same(icay(mm(g,mm(AB,tr(g)))),mm(g,mm(R,tr(g)))))throw Error("equivariant");
 let barrier=[];for(let d of [.1,.2,.4,1,2,3,3.13]){let b=-2*Math.log(Math.cos(d/2));barrier.push({theta:d,skewAmplitude:Math.sin(d),cayleyAmplitude:Math.tan(d/2),barrierSquared:b*b})}
 return {SO5InvolutionFixedDirections:0,centralizerSignMatrices:signs.length,skewDirectionsChecked:pairs.length,noncommutingCayleyComposition:true,exactEquivariance:true,barrier,scope:"No globally faithful conjugation-equivariant map SO5->so5 at involutions, algebraic centralizer proof. Cayley is faithful only on admissible chart H+I invertible. Barrier squared is quartic near identity and excludes singular chart boundary, not a proof of nonlinear displacement symmetry or unique gravity dynamics."}
};
console.log(JSON.stringify(calc(),null,2));
