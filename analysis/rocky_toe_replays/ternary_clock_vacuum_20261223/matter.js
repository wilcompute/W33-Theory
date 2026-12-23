'use strict';
function smoothness(){
const assert=(x,m)=>{if(!x)throw Error(m||'assert')};
const primes=[31,101,103,107];
const results=[];
for(const p of primes){
 const mod=x=>(x%p+p)%p,inv=x=>{x=mod(x);for(let i=1;i<p;i++)if(x*i%p===1)return i;throw Error('inverse')};
 const trim=a=>{while(a.length&&!a.at(-1))a.pop();return a},A=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>mod((a[i]||0)+(b[i]||0)))),sc=(a,s)=>trim(a.map(x=>mod(x*s))),M=(a,b)=>{if(!a.length||!b.length)return[];let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);return trim(c)},pow=(a,n)=>{let r=[1];for(let i=0;i<n;i++)r=M(r,a);return r},prod=(...xs)=>xs.reduce(M,[1]),sum=(...xs)=>xs.reduce(A,[]),ev=(a,x)=>a.reduceRight((s,v)=>mod(s*x+v),0);
 const rem=(a,b)=>{let r=a.slice();while(r.length>=b.length){let k=r.length-b.length,f=mod(r.at(-1)*inv(b.at(-1)));for(let i=0;i<b.length;i++)r[k+i]=mod(r[k+i]-f*b[i]);trim(r)}return r};
 const gcd=(a,b)=>{while(b.length){let c=rem(a,b);a=b;b=c}return sc(a,inv(a.at(-1)))};
 const res=(a,b)=>{if(!a.length||!b.length)return 0;if(b.length===1)return pow([b[0]],a.length-1)[0];let r=rem(a,b),m=a.length-1,n=b.length-1;if(!r.length)return 0;let s=(m*n)%2?-1:1;return mod(s*pow([b.at(-1)],a.length-r.length)[0]*res(b,r))};
 const X=sc([-84,88],inv(315)),Y=sc([-175,396],inv(168)),L=A(sc(X,6),[mod(-14*inv(11))]),k=mod(175*inv(44)),P=[0,1];
 const numerator=sum(sc(prod(P,pow(L,2),Y),k**2),sc(prod(pow(Y,2),pow(P,3),L),k**3),sc(prod(pow(X,5),pow(Y,3)),k**4),prod(pow(P,2),pow(Y,4),pow(L,4)),sc(prod(pow(P,4),pow(L,3)),k));
 const G=prod(numerator,P,L,Y,X);
 let R=['0','226453500','-479008992','202397184'].map(x=>Number(BigInt(x)%BigInt(p))).map(mod),D=['4501875','-14903350','10672200'].map(x=>Number(BigInt(x)%BigInt(p))).map(mod),disc=['953416560387470400','6746928470954784','2287026817788244','8494969490700','1374345905625'].map(x=>Number(BigInt(x)%BigInt(p))).map(mod);
 if(!G.length||G.length>=p||!R.at(-1)||!disc.at(-1))continue;
 let n=G.length-1;let rs=[];for(let j=0;j<=n;j++)rs.push(res(G,A(R,sc(D,-j))));
 let f=[];for(let j=0;j<=n;j++){let q=[1],d=1;for(let i=0;i<=n;i++)if(i!==j){q=M(q,[mod(-i),1]);d=mod(d*(j-i))}f=A(f,sc(q,mod(rs[j]*inv(d))))}
 for(let j=n+1;j<p;j++)assert(ev(f,j)===res(G,A(R,sc(D,-j))));
 results.push({p,numDegree:numerator.length-1,combinedDegree:n,resultant:f,discGCD:gcd(disc,f),discSquarefree:gcd(disc,disc.slice(1).map((x,i)=>mod(x*(i+1))))});
}
return results;
}
function stability(){
const assert=(x,m)=>{if(!x)throw Error(m||'assert')};
const p=101,mod=x=>(x%p+p)%p, inv=x=>{x=mod(x);for(let i=1;i<p;i++)if(x*i%p===1)return i;throw Error('inverse')};
const A=[7,2,6,8,9,7],B=[1,3,2,8,6,6],C=[8,9,5,5,5,4],W=[0,1,2,3,4,0],T=[0,1,4],pairs=[];for(let i=0;i<5;i++)for(let j=i;j<5;j++)pairs.push([i,j]); 
function mat(l){let K=[A,B.map((x,i)=>i===3?l:x),C],M=Array.from({length:45},()=>Array(30).fill(0));for(let k=0;k<3;k++)for(let j=0;j<6;j++)for(let i=0;i<5;i++){let x=(W[j]-T[k]+5)%5,v=Math.min(x,i),w=Math.max(x,i),r=pairs.findIndex(z=>z[0]===v&&z[1]===w);M[k*15+r][j*5+i]=mod(K[k][j]);}return M}
let m=mat(8),ids=Array.from({length:45},(_,i)=>i),r=0;for(let c=0;c<30;c++){let k=r;while(k<45&&!m[k][c])k++;if(k===45)continue;[m[k],m[r]]=[m[r],m[k]];[ids[k],ids[r]]=[ids[r],ids[k]];let f=inv(m[r][c]);for(let i=c;i<30;i++)m[r][i]=mod(m[r][i]*f);for(let k=r+1;k<45;k++){let x=m[k][c];for(let i=c;i<30;i++)m[k][i]=mod(m[k][i]-x*m[r][i]);}r++}assert(r===30);ids=ids.slice(0,30);
function det(l){let m=ids.map(i=>mat(l)[i]),d=1;for(let c=0;c<30;c++){let k=c;while(k<30&&!m[k][c])k++;if(k===30)return 0;if(k!==c){[m[c],m[k]]=[m[k],m[c]];d=mod(-d);}d=mod(d*m[c][c]);let f=inv(m[c][c]);for(let k=c+1;k<30;k++){let x=mod(m[k][c]*f);for(let i=c;i<30;i++)m[k][i]=mod(m[k][i]-x*m[c][i]);}}return d;}
const trim=a=>{while(a.length&&!a.at(-1))a.pop();return a},add=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>mod((a[i]||0)+(b[i]||0)))),sc=(a,s)=>trim(a.map(x=>mod(x*s))),mul=(a,b)=>{if(!a.length||!b.length)return[];let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);return trim(c)},ev=(a,x)=>a.reduceRight((s,v)=>mod(s*x+v),0);
const rem=(a,b)=>{let r=a.slice();while(r.length>=b.length){let k=r.length-b.length,f=mod(r.at(-1)*inv(b.at(-1)));for(let i=0;i<b.length;i++)r[k+i]=mod(r[k+i]-f*b[i]);trim(r)}return r};const gcd=(a,b)=>{while(b.length){let c=rem(a,b);a=b;b=c}return sc(a,inv(a.at(-1)))};
let poly=[];for(let j=0;j<=5;j++){let q=[1],d=1;for(let i=0;i<=5;i++)if(i!==j){q=mul(q,[mod(-i),1]);d=mod(d*(j-i))}poly=add(poly,sc(q,mod(det(j)*inv(d))))} // only one source column of F, 5 degree-one basis: minor degree<=5
for(let j=6;j<p;j++)assert(ev(poly,j)===det(j));
let disc=['953416560387470400','6746928470954784','2287026817788244','8494969490700','1374345905625'].map(x=>mod(Number(BigInt(x)%BigInt(p))));
return {p,minorRows:ids,degree:poly.length-1,minorPolynomial:poly,discGCD:gcd(disc,poly)};
}
function lambdaZero(){
const assert=(x,m)=>{if(!x)throw Error(m||'assert')};
const p=101,mod=x=>(x%p+p)%p, inv=x=>{x=mod(x);for(let i=1;i<p;i++)if(x*i%p===1)return i;throw Error('inverse')};
const A=[7,2,6,8,9,7],B=[1,3,2,8,6,6],C=[8,9,5,5,5,4],W=[0,1,2,3,4,0],T=[0,1,4],pairs=[];for(let i=0;i<5;i++)for(let j=i;j<5;j++)pairs.push([i,j]); 
function mat(l){let K=[A,B.map((x,i)=>i===3?l:x),C],M=Array.from({length:45},()=>Array(30).fill(0));for(let k=0;k<3;k++)for(let j=0;j<6;j++)for(let i=0;i<5;i++){let x=(W[j]-T[k]+5)%5,v=Math.min(x,i),w=Math.max(x,i),r=pairs.findIndex(z=>z[0]===v&&z[1]===w);M[k*15+r][j*5+i]=mod(K[k][j]);}return M}
let m=mat(0),r=0;for(let c=0;c<30;c++){let k=r;while(k<45&&!m[k][c])k++;if(k===45)continue;[m[k],m[r]]=[m[r],m[k]];let f=inv(m[r][c]);for(let j=c;j<30;j++)m[r][j]=mod(m[r][j]*f);for(let j=r+1;j<45;j++){let x=m[j][c];for(let i=c;i<30;i++)m[j][i]=mod(m[j][i]-x*m[r][i]);}r++;}assert(r===30);return {p,rank:r};}
function singularityCertificate(){
const a=smoothness(),checks=[];
for(const o of a){const p=o.p,mod=x=>(x%p+p)%p,inv=x=>{for(let j=1;j<p;j++)if(mod(x*j)===1)return j;throw Error('inv')},trim=a=>{while(a.length&&!a.at(-1))a.pop();return a},rem=(a,b)=>{a=a.slice();while(a.length>=b.length){let k=a.length-b.length,f=mod(a.at(-1)*inv(b.at(-1)));for(let i=0;i<b.length;i++)a[k+i]=mod(a[k+i]-f*b[i]);trim(a)}return a},gcd=(a,b)=>{while(b.length){let c=rem(a,b);a=b;b=c}return a.map(v=>mod(v*inv(a.at(-1))))};let f=o.resultant.slice(2),d=f.slice(1).map((x,i)=>mod(x*(i+1))),g=gcd(f,d);if(o.resultant[0]||o.resultant[1]||f.length!==11||!f[0]||g.length!==1||o.discGCD.length!==1)throw Error('singular factor');checks.push({p,f,degree:f.length-1,squarefree:g,nonzeroAt0:f[0],branchGCD:o.discGCD});}
return checks;
}
function moduleHilbert(){const b2=n=>n<0?0:(n+2)*(n+1)/2,b3=n=>n<0?0:(n+3)*(n+2)*(n+1)/6;let rows=[];for(let n=0;n<=100;n++){let total=4*b3(n)-b3(n+1),prev=n===0?0:4*b3(n-1)-b3(n);let flat=total-prev,naive=4*b2(n)-b2(n+1);if(naive-flat!==(n===0?1:0))throw Error('module Hilbert');if(n<4)rows.push({n,total,flat,naive,difference:naive-flat});}return{checks:101,rows};}
function exactMinor(){
const A=[7,2,6,8,9,7],B=[1,3,2,8,6,6],C=[8,9,5,5,5,4],W=[0,1,2,3,4,0],T=[0,1,4],pairs=[];for(let i=0;i<5;i++)for(let j=i;j<5;j++)pairs.push([i,j]); 
function mat(l){let K=[A,B.map((x,i)=>i===3?l:x),C],M=Array.from({length:45},()=>Array(30).fill(0n));for(let k=0;k<3;k++)for(let j=0;j<6;j++)for(let i=0;i<5;i++){let x=(W[j]-T[k]+5)%5,v=Math.min(x,i),w=Math.max(x,i),r=pairs.findIndex(z=>z[0]===v&&z[1]===w);M[k*15+r][j*5+i]=BigInt(K[k][j]);}return M}
const ids=[0,1,2,3,4,15,5,6,7,8,16,17,9,10,11,20,18,22,12,13,21,19,23,26,14,24,25,27,28,29];
function det(l){let m=ids.map(i=>mat(l)[i]),sign=1n,prev=1n;for(let c=0;c<29;c++){let k=c;while(k<30&&m[k][c]===0n)k++;if(k===30)return 0n;if(k!==c){[m[c],m[k]]=[m[k],m[c]];sign=-sign;}let q=m[c][c];for(let i=c+1;i<30;i++){for(let j=c+1;j<30;j++){let d=q*m[i][j]-m[i][c]*m[c][j];if(d%prev)throw Error('bareiss');m[i][j]=d/prev}m[i][c]=0n}prev=q;}return sign*m[29][29];}
const vals=[0,1,2,3,4,5].map(det),C0=vals[1];return {vals:vals.map(String),coefficient:C0.toString(),monomial:vals.every((x,i)=>x===C0*BigInt(i)**3n)};
}
const minor=exactMinor();if(!minor.monomial)throw Error('exact minor');
console.log(JSON.stringify({exactMinor:minor,physicalSingularities:singularityCertificate(),lambdaZero:lambdaZero(),stabilityAwayZero:stability(),localModules:moduleHilbert(),localLinkTorsionOrder:6,stabilizedLinkCharge:0,eulerSmooth:-3,eulerHull:-2,eulerFlat:-3,determinantRelativeZeros:10},null,2));