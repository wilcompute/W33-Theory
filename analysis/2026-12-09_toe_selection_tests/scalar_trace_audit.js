function scalarAudit(){
const ck=(x,m)=>{if(!x)throw Error(m)},pop=x=>{let n=0;for(;x;x&=x-1)n++;return n;},rows=[];
for(let k=1;k<=5;k++){let S=Array.from({length:1024},(_,x)=>x).filter(x=>pop(x)===k),id=new Map(S.map((x,i)=>[x,i])),d=S.length,G=[];
for(let i=0;i<10;i++)for(let j=i+1;j<10;j++){let A=S.map(s=>{if(((s>>i)^(s>>j))%2===0)return null;let sign=(-1)**pop(s&(((1<<j)-1)^((1<<(i+1))-1)))*(s>>j&1?1:-1);return [id.get(s^(1<<i)^(1<<j)),sign];});G.push(A);}
let diagonal=S.map((s,i)=>G.reduce((v,A)=>v+(A[i]?1:0),0));ck(diagonal.every(x=>x===k*(10-k)),"Casimir");let T2=G[0].filter(Boolean).length;ck(G.every(A=>A.filter(Boolean).length===T2),"trace");
let total=0;for(let A of G)for(let B of G)for(let i=0;i<d;i++){let u=B[i]&&A[B[i][0]],v=A[i]&&B[A[i][0]],a=u?u[1]*B[i][1]:0,b=v?v[1]*A[i][1]:0;total+=a*a+b*b+(u&&v&&u[0]===v[0]?2*a*b:0);}
let C=k*(10-k)/2,T=T2/2;ck(total===16*d*C*(C-2),"symmetrized trace");let an=2*(d+8),bn=12*C,dn=6*(T*C+2*C*(C-2));let discNumerator=bn*bn*(d+2)-4*an*dn;rows.push({k,d,C,T,symTraceUnscaled:total,discriminantNumerator:discNumerator,discriminantDenominator:d+2,excludedNoYukawa:discNumerator<0});}
return {rows,proof:"Independent explicit exterior-power vector generators J_ij on Λ^k R10, signed sparse permutations, normalized generators J_ij/√2. Casimir and Dynkin trace exact; summed Frobenius norm of anticommutators unscaled =16 d C(C−CA/4), checked all 45² generator pairs per k. Integer discriminant numerator for angular quartic beta bound. Λ^4 is real210, Λ^3 real120; Λ^5 real252 complexifies to 126+bar126, and Yukawa exclusion does not apply to 120/126 if allowed interactions are present. 54 and770 not independently constructed here. This confirms group-theory inputs, not full multiloop beta."};
}
console.log(JSON.stringify(scalarAudit(),null,2));
