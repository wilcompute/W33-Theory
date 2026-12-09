function fockCounting(){
const R=n=>Array.from({length:n},(_,i)=>i),out=[];for(let L of [2,3,4,5,6,7]){let n=2**L,T=R(n).map(a=>R(n).map(b=>R(L).reduce((z,x)=>z*BigInt(1+2**((a>>x&1)+(a>>((x+L-1)%L)&1)+(b>>x&1))),1n))),I=R(n).map(i=>R(n).map(j=>BigInt(i===j))),mul=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0n)));let p=L,A=T,B=I;while(p){if(p&1)B=mul(B,A);p>>=1;if(p)A=mul(A,A)}let D=B.reduce((s,r,i)=>s+r[i],0n);if(L===2&&D!==12643n)throw Error("dimension");out.push({L,V:2*L*L,E:3*L*L,dimension:D.toString(),entropyPerVertex:Math.log(Number(D))/(2*L*L),transfer:n})}return {out,scope:"exact dimension via vertex subset expansion and binary row transfer; no dynamics beyond L2"}
}
console.log(JSON.stringify(fockCounting(),null,2));
