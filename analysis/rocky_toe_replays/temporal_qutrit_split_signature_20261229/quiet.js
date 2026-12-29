// Exact modular local check, with i=16 mod 257 and singlet projectors divided by two.
const p=257,mod=x=>(x%p+p)%p,inv=x=>{for(let a=1;a<p;a++)if(mod(x*a)==1)return a;throw Error("zero")};
const bits=i=>[3,2,1,0].map(k=>(i>>k)&1);
const idx=a=>a.reduce((s,v)=>2*s+v,0);
const J=[[4,5,7],[11,13,17],[19,23,29]],s=[[[0,1],[1,0]],[[0,-16],[16,0]],[[1,0],[0,-1]]];
const make=f=>Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>mod(f(bits(i),bits(j)))));
const E=make((a,b)=>a[0]===b[0]&&a[3]===b[3]?J.reduce((z,row,i)=>z+row.reduce((v,h,j)=>v+h*s[i][a[1]][b[1]]*s[j][a[2]][b[2]],0),0):0);
const I=make((a,b)=>+(idx(a)===idx(b)));
function P(k){return make((a,b)=>{let c=b.slice();[c[k],c[k+1]]=[c[k+1],c[k]];return inv(2)*(+(idx(a)===idx(b))-(idx(a)===idx(c)))})}
const rows=[];
function edge(a,b,M){for(let i=0;i<16;i++){let r=Array(48).fill(0);for(let j=0;j<16;j++)r[16*a+j]=mod(-M[i][j]);r[16*b+i]=1;rows.push(r)}}
function test(a,M){for(let i=0;i<16;i++){let r=Array(48).fill(0);for(let j=0;j<16;j++)r[16*a+j]=M[i][j];rows.push(r)}}
edge(0,1,E);edge(1,2,P(0));for(let k=0;k<3;k++)test(0,P(k));test(2,P(2));
function rank(A){A=A.map(x=>x.slice());let l=0;for(let j=0;j<A[0].length;j++){let m=A.findIndex((a,k)=>k>=l&&a[j]);if(m<0)continue;[A[l],A[m]]=[A[m],A[l]];let t=inv(A[l][j]);for(let k=j;k<A[l].length;k++)A[l][k]=mod(A[l][k]*t);for(let i=l+1;i<A.length;i++){let a=A[i][j];if(a)for(let k=j;k<A[i].length;k++)A[i][k]=mod(A[i][k]-a*A[l][k])}l++}return l}
if(rank(rows)!==44)throw Error('rank mismatch');console.log({constraintRows:rows.length,hilbert:48,rank:rank(rows),kernel:48-rank(rows)});

// Distinct roots check via polynomial gcd modulo 257 (leading coeff nonzero).
function trim(a){while(a.length&&a[a.length-1]===0)a.pop();return a}
function rem(a,b){a=a.slice();while(a.length>=b.length&&a.length){let n=a.length-b.length,c=mod(a[a.length-1]*inv(b[b.length-1]));for(let j=0;j<b.length;j++)a[n+j]=mod(a[n+j]-c*b[j]);trim(a)}return a}
let f=[mod(-9+16*16),mod(-52-80*16),82,mod(52-80*16),mod(-9-16*16)],fd=f.slice(1).map((x,i)=>mod(x*(i+1)));
let a=f,b=fd;while(b.length)[a,b]=[b,rem(a,b)];
if(a.length!==1||f[4]===0)throw Error("quartic not square-free");
console.log("degree-four polynomial square-free modulo 257");

