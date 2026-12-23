const A=require('node:assert/strict');
// Exact rational angular certificate; all monomials total degree <=8.
const den=[107520n,200704n,716800n,313600n],num=[1693n,2187n,2187n,4041n],D=15052800n,weights=num.map((n,i)=>n*(D/den[i]));
const keys=["0,0,9","1,4,8","4,4,7","3,6,6"],P=[];for(let x=-9;x<=9;x++)for(let y=-9;y<=9;y++)for(let z=-9;z<=9;z++)if(x*x+y*y+z*z===81){let k=keys.indexOf([x,y,z].map(Math.abs).sort((a,b)=>a-b).join(","));P.push({p:[BigInt(x),BigInt(y),BigInt(z)],w:weights[k]})}
const df=n=>n<=1?1n:BigInt(n)*df(n-2);let good=0,bad=0;for(let a=0;a<=10;a++)for(let b=0;b<=10-a;b++)for(let c=0;c<=10-a-b;c++){let e=[a,b,c],n=a+b+c,v=P.reduce((s,{p,w})=>s+w*p.reduce((v,x,i)=>v*x**BigInt(e[i]),1n),0n),rhs=e.some(x=>x%2)?0n:D*9n**BigInt(n)*e.reduce((s,x)=>s*df(x-1),1n);if(v*df(n+1)!==rhs){A.equal(n,10);bad++}else good++}A.equal(good,265);A.equal(bad,21);console.log(JSON.stringify({good,bad}));

console.log(JSON.stringify((()=>{const sum=a=>a.reduce((s,x)=>s+x,0), dot=(a,b)=>sum(a.map((v,i)=>v*b[i]));
function shell(R){
 const P=[],W=[],wt3={'0,0,3':52,'1,2,2':27},wt9={'0,0,9':1693/107520,'1,4,8':2187/200704,'3,6,6':4041/313600,'4,4,7':2187/716800},wt=R===3?wt3:wt9;
 for(let x=-R;x<=R;x++)for(let y=-R;y<=R;y++)for(let z=-R;z<=R;z++)if(x*x+y*y+z*z===R*R){let p=[x,y,z];P.push(p);W.push(wt[p.map(Math.abs).sort((a,b)=>a-b).join(',')]);}
 const N=P.length,Z=sum(W);A(Math.abs(Z-1)<1e-12);A(W.every(x=>x>0));let momentChecks=0;
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){A(Math.abs(3*sum(P.map((p,a)=>W[a]*p[i]*p[j]))-Z*R*R*+(i===j))<1e-9);momentChecks++;
 for(let k=0;k<3;k++)for(let l=0;l<3;l++){A(Math.abs(15*sum(P.map((p,a)=>W[a]*p[i]*p[j]*p[k]*p[l]))-Z*R**4*(+(i===j&&k===l)+ +(i===k&&j===l)+ +(i===l&&j===k)))<1e-8);momentChecks++}}
 const groups=new Map;
 for(let i=0;i<N;i++)for(let j=i;j<N;j++){let key=P[i].map((x,k)=>x+P[j][k]).join(',');if(!groups.has(key))groups.set(key,[]);groups.get(key).push([i,j])}
 const channels=new Map; const reactions=[], H=Array.from({length:N},()=>Array(N).fill(0));
 for(let G of groups.values())for(let a=0;a<G.length;a++)for(let b=a+1;b<G.length;b++){let v=Array(N).fill(0);for(let i of G[a])v[i]++;for(let i of G[b])v[i]--;A.equal(sum(v),0);for(let k=0;k<3;k++)A.equal(dot(v,P.map(p=>p[k])),0);let supp=v.map((x,i)=>x?i:-1).filter(i=>i!==-1);A.equal(supp.length,4);let w=supp.reduce((z,i)=>z*W[i],1);
 let aa=G[a],bb=G[b],key=dot(P[aa[0]],P[aa[1]]);if(!channels.has(key))channels.set(key,Array.from({length:N},()=>Array(N).fill(0)));let h=channels.get(key);for(let i of supp)for(let j of supp){H[i][j]+=w*v[i]*v[j];h[i][j]+=w*v[i]*v[j]}
 reactions.push(v)}
 function rank(M,p=1009){let m=M.map(v=>v.map(x=>(x%p+p)%p)),r=0;for(let c=0;c<N&&r<m.length;c++){let h=-1;for(let i=r;i<m.length;i++)if(m[i][c]){h=i;break}if(h<0)continue;[m[h],m[r]]=[m[r],m[h]];let a=m[r][c],z=1;while(a*z%p!==1)z++;for(let j=c;j<N;j++)m[r][j]=m[r][j]*z%p;for(let i=r+1;i<m.length;i++){let z=m[i][c];if(z)for(let j=c;j<N;j++)m[i][j]=(m[i][j]-z*m[r][j]+p*p)%p}r++}return r}
 let K=[P.map(()=>1),...Array.from({length:3},(_,k)=>P.map(p=>p[k]))];
 if(R===3)K.push(...Array.from({length:3},(_,k)=>P.map(p=>Math.abs(p[k])%2?Math.sign(p[k]):0)));
 A(reactions.every(v=>K.every(k=>dot(v,k)===0)));A.equal(rank(K),K.length);A.equal(rank(reactions),N-K.length);
const S=[P.map(p=>p[0]*p[1]/R**2),P.map(p=>(p[0]**2-p[1]**2)/(2*R**2))]; function solve(A,b){let m=A.map((v,i)=>v.concat(b[i]));for(let j=0;j<N;j++){let k=j;for(let i=j+1;i<N;i++)if(Math.abs(m[i][j])>Math.abs(m[k][j]))k=i;[m[k],m[j]]=[m[j],m[k]];let d=m[j][j];A2(Math.abs(d)>1e-10);for(let i=j+1;i<N;i++){let a=m[i][j]/d;for(let k=j;k<=N;k++)m[i][k]-=a*m[j][k]}}let x=Array(N).fill(0);for(let j=N-1;j>=0;j--){let t=m[j][N];for(let k=j+1;k<N;k++)t-=m[j][k]*x[k];x[j]=t/m[j][j]}return x}const A2=A;

function measure(M){let scale=Math.max(...M.map((r,i)=>r[i]/W[i])), B=M.map(r=>r.map(x=>x/scale));for(let k of K){let norm=dot(k,k);for(let i=0;i<N;i++)for(let j=0;j<N;j++)B[i][j]+=k[i]*k[j]/norm}let out=S.map(s=>{let x=solve(B,s.map((v,i)=>v*W[i]));return sum(x.map((v,i)=>v*s[i]*W[i]))/Z});return {eta:out,ratio:out[1]/out[0],L:M.map((r,i)=>r.map(x=>x/W[i]/scale))}}

let make=t=>H.map((r,i)=>r.map((x,j)=>x+t*channels.get(-16)[i][j])), lo=0,hi=100;
for(let j=0;j<45;j++){let mid=(lo+hi)/2;if(measure(make(mid)).ratio<1)lo=mid;else hi=mid;}
let t=(lo+hi)/2, {eta,ratio,L}=measure(make(t));let mul=(x,y)=>sum(x.map((v,i)=>W[i]*v*y[i]))/Z;
let exps=[];for(let a=0;a<=10;a++)for(let b=0;b<=10-a;b++)for(let c=0;c<=10-a-b;c++)exps.push([a,b,c]);let df=n=>n<=1?1:n*df(n-2);
let errors={};for(let e of exps){let n=sum(e),v=sum(P.map((p,i)=>W[i]*p.reduce((z,x,j)=>z*(x/R)**e[j],1)))/Z,exact=e.some(x=>x%2)?0:e.reduce((s,x)=>s*df(x-1),1)/df(n+1);errors[n]=Math.max(errors[n]||0,Math.abs(v-exact))}
let kernel=(p,u)=>sum(S[p].map((v,i)=>W[i]*v*v*Math.cos(u*P[i][2]/R)))/Z;
function evol(k,n,source,obs,time=12){let mu=P.map(p=>dot(p,n)/R),sparse=L.map(r=>r.map((v,j)=>[j,v]).filter(([j,v])=>v!==0));let x=source.concat(P.map(()=>0)),dt=.03;
function der(x){let y=Array(2*N).fill(0);for(let i=0;i<N;i++){let r=0,h=0;for(let [j,v] of sparse[i]){r+=v*x[j];h+=v*x[N+j]}y[i]=-r+k*mu[i]*x[i+N];y[i+N]=-h-k*mu[i]*x[i]}return y}
let add=(a,b,c)=>a.map((v,i)=>v+c*b[i]);for(let jj=0;jj<Math.round(time/dt);jj++){let a=der(x),b=der(add(x,a,dt/2)),c=der(add(x,b,dt/2)),d=der(add(x,c,dt));x=x.map((v,i)=>v+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6)}return mul(x.slice(0,N),obs)/mul(source,obs)}
let out=[];for(let k of [.1,.5,1]){let n1=[0,0,1],n2=[1/Math.sqrt(3),1/Math.sqrt(3),1/Math.sqrt(3)],p1=P.map(p=>p[0]/R),p2=P.map(p=>(p[0]-p[1])/(Math.sqrt(2)*R)),one=P.map(()=>1);out.push({k,scalarAxis:evol(k,n1,one,one),scalarDiagonal:evol(k,n2,one,one),shearAxis:evol(k,n1,p1,p1),shearDiagonal:evol(k,n2,p2,p2),tensorCross:evol(k,n1,S[0],S[0]),tensorPlus:evol(k,n1,S[1],S[1])})}
return {t,eta,ratio,errors,base:measure(H).ratio,rank:rank(reactions),reactions:reactions.length,kernels:[1,3,6].map(u=>[u,kernel(0,u),kernel(1,u)]),out};}return shell(9);})(),null,2));
