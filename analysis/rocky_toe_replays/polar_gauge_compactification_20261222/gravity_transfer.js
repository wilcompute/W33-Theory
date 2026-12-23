// Shell Boltzmann collision + tensor response replay. Run: node gravity.js
const A=require('node:assert/strict');
const sum=a=>a.reduce((s,x)=>s+x,0), dot=(a,b)=>sum(a.map((v,i)=>v*b[i]));
function shell(R){
 const P=[],W=[],wt3={'0,0,3':52,'1,2,2':27},wt9={'0,0,9':12,'1,4,8':11,'3,6,6':7,'4,4,7':8},wt=R===3?wt3:wt9;
 for(let x=-R;x<=R;x++)for(let y=-R;y<=R;y++)for(let z=-R;z<=R;z++)if(x*x+y*y+z*z===R*R){let p=[x,y,z];P.push(p);W.push(wt[p.map(Math.abs).sort((a,b)=>a-b).join(',')]);}
 const N=P.length,Z=sum(W);A.equal(Z,960);A(W.every(x=>x>0));let momentChecks=0;
 for(let i=0;i<3;i++)for(let j=0;j<3;j++){A.equal(3*sum(P.map((p,a)=>W[a]*p[i]*p[j])),Z*R*R*+(i===j));momentChecks++;
 for(let k=0;k<3;k++)for(let l=0;l<3;l++){A.equal(15*sum(P.map((p,a)=>W[a]*p[i]*p[j]*p[k]*p[l])),Z*R**4*(+(i===j&&k===l)+ +(i===k&&j===l)+ +(i===l&&j===k)));momentChecks++}}
 const groups=new Map;
 for(let i=0;i<N;i++)for(let j=i;j<N;j++){let key=P[i].map((x,k)=>x+P[j][k]).join(',');if(!groups.has(key))groups.set(key,[]);groups.get(key).push([i,j])}
 const reactions=[], H=Array.from({length:N},()=>Array(N).fill(0));
 for(let G of groups.values())for(let a=0;a<G.length;a++)for(let b=a+1;b<G.length;b++){let v=Array(N).fill(0);for(let i of G[a])v[i]++;for(let i of G[b])v[i]--;A.equal(sum(v),0);for(let k=0;k<3;k++)A.equal(dot(v,P.map(p=>p[k])),0);let supp=v.map((x,i)=>x?i:-1).filter(i=>i!==-1);A.equal(supp.length,4);let w=supp.reduce((z,i)=>z*W[i],1);
 for(let i of supp)for(let j of supp)H[i][j]+=w*v[i]*v[j];
 reactions.push(v)}
 function rank(M,p=1009){let m=M.map(v=>v.map(x=>(x%p+p)%p)),r=0;for(let c=0;c<N&&r<m.length;c++){let h=-1;for(let i=r;i<m.length;i++)if(m[i][c]){h=i;break}if(h<0)continue;[m[h],m[r]]=[m[r],m[h]];let a=m[r][c],z=1;while(a*z%p!==1)z++;for(let j=c;j<N;j++)m[r][j]=m[r][j]*z%p;for(let i=r+1;i<m.length;i++){let z=m[i][c];if(z)for(let j=c;j<N;j++)m[i][j]=(m[i][j]-z*m[r][j]+p*p)%p}r++}return r}
 let K=[P.map(()=>1),...Array.from({length:3},(_,k)=>P.map(p=>p[k]))];
 if(R===3)K.push(...Array.from({length:3},(_,k)=>P.map(p=>Math.abs(p[k])%2?Math.sign(p[k]):0)));
 A(reactions.every(v=>K.every(k=>dot(v,k)===0)));A.equal(rank(K),K.length);A.equal(rank(reactions),N-K.length);
 const scale=Math.max(...H.map((r,i)=>r[i]/W[i])),L=H.map((r,i)=>r.map(x=>x/W[i]/scale));
 const S=[P.map(p=>p[0]*p[1]/R**2),P.map(p=>(p[0]**2-p[1]**2)/(2*R**2))],mu=P.map(p=>p[2]/R);
 for(let s of S){A(Math.abs(sum(s.map((v,i)=>W[i]*v*v))/Z-1/15)<1e-14);A(K.every(k=>Math.abs(dot(k,s.map((v,i)=>v*W[i])))<1e-8))}
 function solve(A,b){let m=A.map((v,i)=>v.concat(b[i]));for(let j=0;j<N;j++){let k=j;for(let i=j+1;i<N;i++)if(Math.abs(m[i][j])>Math.abs(m[k][j]))k=i;[m[k],m[j]]=[m[j],m[k]];let d=m[j][j];A2(Math.abs(d)>1e-10);for(let i=j+1;i<N;i++){let a=m[i][j]/d;for(let k=j;k<=N;k++)m[i][k]-=a*m[j][k]}}let x=Array(N).fill(0);for(let j=N-1;j>=0;j--){let t=m[j][N];for(let k=j+1;k<N;k++)t-=m[j][k]*x[k];x[j]=t/m[j][j]}return x}const A2=A;
 const viscosity=S.map(s=>{let A=H.map(r=>r.map(x=>x/scale));for(let k of K){let norm=dot(k,k);for(let i=0;i<N;i++)for(let j=0;j<N;j++)A[i][j]+=k[i]*k[j]/norm}
 let x=solve(A,s.map((v,i)=>v*W[i]));A2(Math.max(...L.map((r,i)=>Math.abs(dot(r,x)-s[i])))<1e-9);return sum(x.map((v,i)=>v*s[i]*W[i]))/Z});
 const kernel=(p,u)=>sum(S[p].map((v,i)=>W[i]*v*v*Math.cos(u*mu[i])))/Z;
 // tensor with collision normalization max diagonal=1, gamma in inverse wave-time; supplied kinetic closure.
 let sparse=L.map(r=>r.map((v,j)=>[j,v]).filter(([j,v])=>v!==0));
 function run(pol,G,dt,end=32){let s=S[pol],f=.405,ac=-1/(6+24*f/15),t=.05,x=[1+ac*t*t,2*ac*t,...s.map(v=>v*ac*t*t),...s.map(()=>0)];
 function der(t,x){let y=Array(x.length).fill(0);y[0]=x[1];let stress=0;for(let i=0;i<N;i++)stress+=W[i]*s[i]*x[2+i]/Z;
 y[1]=-2/t*x[1]-x[0]-24*f/t**2*stress;
 for(let i=0;i<N;i++){let a=0,b=0;if(G)for(let [j,v] of sparse[i]){a+=v*x[2+j];b+=v*x[2+N+j]}y[2+i]=s[i]*x[1]+mu[i]*x[2+N+i]-G*a;y[2+N+i]=-mu[i]*x[2+i]-G*b}return y}
 function add(x,y,h){return x.map((v,i)=>v+h*y[i])}
 while(t<end-1e-10){let h=Math.min(dt,end-t),a=der(t,x),b=der(t+h/2,add(x,a,h/2)),c=der(t+h/2,add(x,b,h/2)),d=der(t+h,add(x,c,h));x=x.map((v,i)=>v+h/6*(a[i]+2*b[i]+2*c[i]+d[i]));t+=h}
 return Math.hypot(t*x[0],x[0]+t*x[1]);}
 let transfers=[];for(let G of [0,.5,2])for(let p=0;p<2;p++){let a=run(p,G,.025),b=run(p,G,.0125);A(Math.abs(a-b)<1e-4);transfers.push({G,pol:p,amplitude:b,dtError:Math.abs(a-b)})}
 return {R,N,Z,momentChecks,groups:groups.size,reactions:reactions.length,rank:rank(reactions),invariants:K.length,maxDiag:scale,viscosity,ratio:viscosity[1]/viscosity[0],kernel6pi:S.map((_,p)=>kernel(p,6*Math.PI)),kernel3pi:S.map((_,p)=>kernel(p,3*Math.PI)),transfers};
}
console.log(JSON.stringify([shell(3),shell(9)],null,2));