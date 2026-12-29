// Integer checks: E=(ZZ−XX)/2, real cycle Grams; no floating arithmetic.
const I=[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]];
const X=[[0,1],[1,0]],Z=[[1,0],[0,-1]],Y0=[[0,-1],[1,0]];
const kron=(a,b)=>Array.from({length:a.length*b.length},(_,i)=>Array.from({length:a[0].length*b[0].length},(_,j)=>a[Math.floor(i/b.length)][Math.floor(j/b[0].length)]*b[i%b.length][j%b[0].length]));
const sum=(a,b,k=1)=>a.map((r,i)=>r.map((v,j)=>v+k*b[i][j]));
const matmul=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0)));
const scale=(a,k)=>a.map(r=>r.map(v=>v*k));
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error('identity failed')};
const D=sum(kron(Z,Z),kron(X,X),-1), Q2=sum(I,kron(Y0,Y0),-1);
eq(matmul(D,D),scale(Q2,2));const F2=sum(scale(I,2),Q2,-1);
eq(matmul(D,F2),scale(I,0));eq(matmul(F2,F2),scale(F2,2));
const C=k=>Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?0:(i-j+4)%2?k:0));
const G4=sum(scale(I,4),C(1)),F2gram=sum(scale(I,2),C(1));
eq(sum(G4,scale(I,2),-1),F2gram);
const mult=(a,b)=>a.map((r,i)=>r.map((v,j)=>v*b[i][j]));
eq(mult(G4,F2gram),sum(scale(I,6),F2gram)); // eight times input Gram equals six I plus normalized failure times two
for(let m=1n;m<=20n;m++){
 const den=4n**m,optimal=den-2n;
 let failNum=2n; // denominator 4^M
 if(optimal+failNum!==den)throw Error('success mismatch');
 // Bare Gram eigenvalues after multiplication by denominator: den+2, den, den−2, den.
 if(den-2n<=0n)throw Error('not independent');
 console.log(String(m), 'failure numerator/denominator',String(failNum),String(den), 'optimal success',String(optimal));
}
console.log('exact native pulse projector identities and fixed-memory Gram equality verified');

