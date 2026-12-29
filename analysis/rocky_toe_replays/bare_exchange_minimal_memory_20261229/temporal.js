const mod=x=>((x%3)+3)%3,v=(n,d)=>Array.from({length:d},(_,i)=>Math.floor(n/3**i)%3),sp=(a,b)=>mod(a.reduce((s,x,i)=>s+(i%2===0?x*b[i+1]-a[i+1]*b[i]:0),0)),rank2=(a,b)=>a.every(i=>!i)?(b.some(Boolean)?1:0):b.every(i=>!i)?1:[1,2].some(j=>a.every((x,i)=>mod(x*j)===b[i]))?1:2,assert=x=>{if(!x)throw Error("check")};
let C=[0,0,0],byRank=Array.from({length:5},()=>[0,0,0]),rows=[],checks=0;for(let k=0;k<3;k++){let K=[1,36,24][k],d=4-2*k,W=Array.from({length:3**d},(_,i)=>v(i,d)),B=Array.from({length:9},(_,i)=>v(i,2));
for(let t=0;t<3;t++){let counts=[0,0,0];if(t===0)counts[0]=1;if(t===1)for(let w of W)for(let b of B)counts[w.some(Boolean)?1:0]+=4;
if(t===2)for(let w of W)for(let z of W)for(let b of B)for(let c of B){checks++;if(mod(sp(w,z)+sp(b,c))===2){let m=rank2(w,z),e=Number(sp(w,z)!==0);assert(m>=2*e);counts[m-e]++}}
counts=counts.map(x=>x*K*3**(k+t));rows.push({k,t,counts});for(let i=0;i<3;i++){C[i]+=counts[i];byRank[k+t][i]+=counts[i]}}}assert(C.reduce((a,b)=>a+b)===3875689);
function generators(N,e,c,k,l,side){let out=[],M=e+c,n=side===0?N+M:M+N;let L=side===0?0:M,R=side===0?N:0,local=side===0?k:l;
function pauli(...q){let s=Array(2*n).fill(0);for(let [i,j,a] of q)s[2*i+j]=a;return s}
for(let i=0;i<e;i++){out.push(pauli([L+i,0,1],[R+i,0,1]));out.push(pauli([side===0?L+i:R+i,1,1],[side===0?R+i:L+i,1,2]));}
for(let i=e;i<M;i++)out.push(pauli([side===0?L+i:R+i,1,1],[side===0?R+i:L+i,1,2]));
for(let i=0;i<local;i++)out.push(pauli([L+M+i,1,1]));
return out}
function span(rows,n){let res=[Array(n).fill(0)];for(let r of rows)res=res.flatMap(x=>[0,1,2].map(i=>add(x,r,i)));return res}
const add=(a,b,j=1)=>a.map((x,i)=>mod(x+j*b[i])),key=x=>x.join("");
let linkChecks=0;
for(let e=0;e<=2;e++)for(let c=0;c<=2-e;c++)for(let k=0;k<=2-e-c;k++)for(let l=0;l<=2-e-c;l++){let M=e+c,P=span(generators(2,e,c,k,l,0),4+2*M),Q=span(generators(2,e,c,k,l,1),4+2*M),R=new Set();
for(let a of P)for(let b of Q)if(a.slice(4).every((x,j)=>mod((j%2===0?-1:1)*x+b[j])===0))R.add(key([...a.slice(0,4),...b.slice(2*M)]));
let T=[];function put(v){let x=Array(8).fill(0);for(let [i,j,a] of v)x[2*i+j]=a;T.push(x)}
for(let i=0;i<e;i++){put([[i,0,1],[2+i,0,1]]);put([[i,1,1],[2+i,1,2]])}
for(let i=e;i<M;i++)put([[i,1,1],[2+i,1,2]])
for(let i=0;i<k;i++)put([[M+i,1,1]]);for(let i=0;i<l;i++)put([[2+M+i,1,1]]);
let expected=span(T,8).map(key);assert(expected.length===R.size&&expected.every(x=>R.has(x)));linkChecks++}
console.log(JSON.stringify({checks,linkChecks,C,byRank,rows}));
