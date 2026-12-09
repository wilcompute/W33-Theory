function general(){
const R=n=>Array.from({length:n},(_,i)=>i),C=(n,k)=>{if(k<0||k>n||n<0)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a},gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a,add=([a,b],[c,d])=>{let x=a*d+b*c,y=b*d,g=gcd(x,y);return [x/g,y/g]},assert=(x,m)=>{if(!x)throw Error(m||"assert")};
function ev(N,k,j){let f=[0n,1n],den=1n,num=1n;for(let r=0;r<=k-j;r++){if(r){num*=-2n*BigInt(r);den*=BigInt(2*(N-k)+r+1)}f=add(f,[num*C(k-j,r)*C(N-k+r-j,r),den])}return f}
let tested=0;for(let N=1;N<=80;N++)for(let k=0;k<=N;k++)for(let j=0;j<=Math.min(k,N-k);j++){let [a,b]=ev(N,k,j);assert((j===0&&k%2===1)?a===0n:a>0n);tested++}
let direct=0;for(let N=2;N<=9;N++)for(let k=0;k<=N;k++){let pop=x=>{let s=0;while(x){x&=x-1;s++}return s},sets=R(1<<N).filter(x=>pop(x)===k),M=N-k,coef=[1];for(let r=1;r<=k;r++)coef.push(coef.at(-1)*(-2*r)/(2*M+1+r));let G=sets.map(a=>sets.map(b=>coef.reduce((s,v,r)=>s+v*Number(C(pop(a&b),k-r)),0)));for(let j=0;j<=Math.min(k,N-k);j++){let f=sets.map(s=>R(j).reduce((a,l)=>a*(((s>>(2*l))&1)-((s>>(2*l+1))&1)),1)),[a,b]=ev(N,k,j),lambda=Number(a)/Number(b);assert(f.some(x=>x!==0));for(let i of R(f.length)){let z=G[i].reduce((s,x,l)=>s+x*f[l],0);assert(Math.abs(z-lambda*f[i])<1e-10);direct++}}}
return {rationalSignTests:tested,directJohnsonEigenvectorChecks:direct}
}
console.log(JSON.stringify(general(),null,2));
