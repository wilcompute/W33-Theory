const mod=(x,M)=>((x%M)+M)%M,mat=(n,b,c,d)=>Array.from({length:2*n},(_,t)=>{let i=t%n,s=t<n?1:-1,h=t<n?c:d,r=Array(2*n).fill(0);r[(i+b)%n]++;r[(i+h)%n]--;r[n+i]+=s;r[n+(i+h)%n]-=s;return r});
function inv(a,M){let x=1;while(mod(a*x,M)!==1)x++;return x}
function profile(H,p,e){let M=p**e;H=H.map(r=>r.map(x=>mod(x,M)));let n=H.length,k=0,out=[],q=0;
while(k<n&&q<e){let pi=-1,pj=-1;outer:for(let i=k;i<n;i++)for(let j=k;j<n;j++)if(H[i][j]%p){pi=i;pj=j;break outer}if(pi<0){q++;M/=p;for(let i=k;i<n;i++)for(let j=k;j<n;j++)H[i][j]/=p;continue}
[H[k],H[pi]]=[H[pi],H[k]];for(let i=k;i<n;i++)[H[i][k],H[i][pj]]=[H[i][pj],H[i][k]];
let a=inv(H[k][k],M);for(let i=k+1;i<n;i++){if(!H[i][k])continue;let f=mod(H[i][k]*a,M);for(let j=k;j<n;j++)H[i][j]=mod(H[i][j]-f*H[k][j],M)}out.push(q);k++}
return [...out,...Array(n-k).fill(e)]}
const A=x=>{if(!x)throw Error("check")};let checks=[];for(let s=1;s<=5;s++){let n=3**s,counts={};for(let t of profile(mat(n,4,3,6),3,s+2))counts[t]=(counts[t]||0)+1;const expected=s===1?{0:2,[s+2]:4}:{0:2*n-6,[s-1]:2,[s+2]:4};A(JSON.stringify(counts)===JSON.stringify(expected));checks.push({s,n,counts})}
function parts(n,max=n){if(!n)return [[]];let out=[];for(let k=Math.min(n,max);k>=1;k--)for(let r of parts(n-k,k))out.push([k,...r]);return out}
let partitionChecks=[];for(let d=1;d<=10;d++){let P=parts(d),sig=new Set(P.map(p=>Array.from({length:d},(_,i)=>p.reduce((a,b)=>a+Math.min(i+1,b),0)).join(",")));A(sig.size===P.length);partitionChecks.push({d,partitions:P.length})}
function countRaw(M,plus,minus){let n=3,dt=0;for(let a0=0;a0<M;a0++)for(let a1=0;a1<M;a1++)for(let a2=0;a2<M;a2++)for(let j0=0;j0<M;j0++)for(let j1=0;j1<M;j1++)for(let j2=0;j2<M;j2++){let a=[a0,a1,a2],j=[j0,j1,j2];if(a.every((_,i)=>mod(a[(i+4)%n]+j[i]-a[(i+3)%n]-j[(i+3)%n],M)===0&&mod(a[(i+4)%n]-j[i]-a[(i+6)%n]+j[(i+6)%n],M)===0))dt++}A(dt===M**4);return dt}
let raw=[3,9].map(M=>({M,count:countRaw(M)}));console.log(JSON.stringify({checks,partitionChecks,raw,rankSameWitness:{cyclicSplitA:[3,1],B:[2,2],q3ExponentA:2,q3ExponentB:2,q9ExponentA:3,q9ExponentB:4,normalizedRatio:"1/9"}}));
