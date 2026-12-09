function representation(){
const C=(n,k)=>{if(k<0||k>n||n<0)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a},R=n=>Array.from({length:n},(_,i)=>i),gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a,add=([a,b],[c,d])=>{let x=a*d+b*c,y=b*d,g=gcd(x,y);return [x/g,y/g]},assert=(x,m)=>{if(!x)throw Error(m||"assert")};
function ev(N,k,j){let f=[0n,1n],den=1n,num=1n;for(let r=0;r<=k-j;r++){if(r){num*=-2n*BigInt(r);den*=BigInt(2*(N-k)+r+1)}let v=C(k-j,k-r-j)*C(N-(k-r)-j,r);f=add(f,[num*v,den])}return f}
let spectra=[];for(let N of [10,20,40])for(let k=1;k<=Math.min(7,N/2);k++){let vals=R(k+1).map(j=>ev(N,k,j));assert(vals.every(x=>x[0]>=0n));spectra.push({N,k,eigenvalues:vals.map(x=>x.join("/")),zeroIndices:R(k+1).filter(j=>!vals[j][0]),minPositive:Math.min(...vals.filter(x=>x[0]).map(x=>Number(x[0])/Number(x[1])))})}
let counts=[1,40,540,3240,9450,13824,10080,2880],N=40;
// If only j=0 zero, restriction to proper subsets injective; if other j zero leave uncertified.
let lower=[1,40,580,3820,13270];for(let k=5;k<=7;k++){let row=spectra.find(x=>x.N===40&&x.k===k);if(row.zeroIndices.every(j=>j===0))lower.push(lower.at(-1)+counts[k]);else break}
let total=2*lower.slice(0,-1).reduce((a,b)=>a+b,0)+(81-2*(lower.length-1))*lower.at(-1);
return {spectra,lowerWeightBounds:lower,fullLower:total}
}
console.log(JSON.stringify(representation(),null,2));
