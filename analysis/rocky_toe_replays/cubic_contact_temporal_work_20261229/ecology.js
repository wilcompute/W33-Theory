function run(){
const beta=1,p=1/(1+Math.exp(beta)),E=2;
function logbin(n){let a=[0];for(let i=1;i<=n;i++)a.push(a[i-1]+Math.log(n-i+1)-Math.log(i));return a;}
function calc(n,D,r,keep=false){let lb=logbin(n),mass=0,success=0;for(let m=0;m<=n;m++){let w=Math.exp(lb[m]+m*Math.log(p)+(n-m)*Math.log(1-p));mass+=w;if(m>=E)success+=w*Math.min(1,Math.exp(lb[m-E]-lb[m])*(keep?1:D/r));}if(Math.abs(mass-1)>1e-10)throw Error('normalization');success=Math.max(0,Math.min(1,success/mass));let ent=success===0||success===1?0:-success*Math.log(success)-(1-success)*Math.log1p(-success);return {n,D,r,keep,success,F:2*success-ent,limit:Math.min(1,(keep?1:D/r)*Math.exp(-2))};}
const scenarios=[[3,3],[9,3],[9,1],[81,1]];
let analytic=[];for(let n of [4,8,16,32,64,128,256,512,1024,4096])for(let [D,r] of scenarios)for(let keep of [false,true])analytic.push(calc(n,D,r,keep));
function brute(n,D,r,keep){let N=2**n,pop=m=>m.toString(2).replace(/0/g,'').length;let sz=2*D*N,perm=Array.from({length:sz},(_,i)=>i),enc=(a,b,c)=>(a*D+b)*N+c,energy=i=>E*Math.floor(i/(D*N))+pop(i%N);
 for(let m=0;m<=n+E;m++){let u=[],v=[];for(let b=0;b<D;b++)for(let c=0;c<N;c++){let s=pop(c);if(b<r&&s===m)u.push(enc(0,b,c));if((!keep||b<r)&&s+E===m)v.push(enc(1,b,c));}for(let i=0;i<Math.min(u.length,v.length);i++){perm[u[i]]=v[i];perm[v[i]]=u[i];}}
 let prob=0;for(let i=0;i<sz;i++){if(perm[perm[i]]!==i||energy(i)!==energy(perm[i]))throw Error('inverse/energy');if(i<r*N&&perm[i]>=D*N){let m=pop(i%N);prob+=p**m*(1-p)**(n-m)/r;}}let target=calc(n,D,r,keep).success;if(Math.abs(target-prob)>1e-12)throw Error('rank optimum');return {n,D,r,keep,states:sz,prob};}
let enumeration=[];for(let n=2;n<=6;n++)for(let [D,r] of scenarios.slice(0,3))for(let keep of [false,true])enumeration.push(brute(n,D,r,keep));
return {analytic,enumeration};}
console.log(JSON.stringify(run(),null,2));
