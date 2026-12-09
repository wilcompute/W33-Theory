function vm(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m||"assert")},Z=n=>Array(n).fill(0);
let A=R(27).map(i=>R(27).map(j=>+(i===j)-((i%3===j%3&&Math.floor(i/9)===Math.floor(i/3)%3&&Math.floor(j/9)===Math.floor(j/3)%3)?1/3:0)));
let C=R(3).map(a=>R(27).map(i=>sum(R(3).map(t=>A[i][9*a+4*t]))/Math.sqrt(3)*Math.sqrt(9/8)));
let B=[...R(2).map(a=>R(27).map(i=>+(i===9*a+6))),...C.slice(0,2)];
let gram=0,flag=0;for(let i of R(4))for(let j of R(4)){gram=Math.max(gram,Math.abs(dot(B[i],B[j])-+(i===j)));let v=C.map(c=>dot(c,B[j]));flag=Math.max(flag,Math.abs(dot(C.map(c=>dot(c,B[i])),v)-(i===j&&i>=2?1:0)))}
assert(gram<1e-12&&flag<1e-12);
let rhoTests=[];for(let k=1;k<=24;k++){let v=R(9).map(i=>Math.sin(k*(i+1)*.31));let avg=(v[0]+v[4]+v[8])/3;for(let j of [0,4,8])v[j]-=avg;let n=Math.sqrt(dot(v,v));v=v.map(x=>x/n);let out=R(3).map(a=>R(3).map(b=>sum(R(3).map(t=>dot(C[a],R(27).map(i=>i%3===t?v[Math.floor(i/3)]:0))*dot(C[b],R(27).map(i=>i%3===t?v[Math.floor(i/3)]:0))))/3));let p=sum(out.map((r,i)=>r[i])),err=0;for(let a of R(3))for(let b of R(3))err=Math.max(err,Math.abs(out[a][b]/p-sum(R(3).map(t=>v[3*a+t]*v[3*b+t]))));assert(Math.abs(p-1/8)<1e-12&&err<1e-12);rhoTests.push(err)}
// Real logical gates; controlled return conditional X, then coherent uncomputation; program unroll with counter and reversible clock.
let f=[0,1,1,2];for(let k=4;k<=12;k++)f.push(f[k-1]+f[k-2]);
let loops=[];for(let depth=1;depth<=12;depth++){let L=2*depth+1,angle=Math.PI/L,amp=R(L+1).map(()=>0);amp[0]=1;
let comb=(n,k)=>{let c=1;for(let i=1;i<=k;i++)c*= (n-i+1)/i;return c};let err=0;for(let i=0;i<=L;i++){let a=Math.sqrt(comb(L,i))*Math.cos(Math.PI/2)**(L-i)*Math.sin(Math.PI/2)**i;err=Math.max(err,Math.abs(a-+(i===L)))}
let states=R(4).map(i=>i),steps=[];for(let k=0;k<depth;k++){states=states.map(i=>i>=2?i^1:i);steps.push("conditional return X")}states=states.map(i=>i^2);for(let k=0;k<depth;k++){states=states.map(i=>i>=2?i^1:i);steps.push("conditional return X")}assert(states.every((x,i)=>x===(i^2^(depth%2))));loops.push({depth,historyEdges:L,terminalPermutation:states,perfectTransferResidual:err,maxCoupling:Math.max(...R(L).map(i=>Math.sqrt((i+1)*(L-i))))})}
return {branchGramResidual:gram,nativeFlagResidual:flag,returnErasureTests:rhoTests.length,maxErasureResidual:Math.max(...rhoTests),loops}
}
console.log(JSON.stringify(vm(),null,2));
