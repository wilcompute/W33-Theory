const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const norm=a=>Math.sqrt(dot(a,a));
const unit=a=>a.map(x=>x/norm(a));
function eig(A){let n=A.length,V=Array.from({length:n},(_,i)=>Float64Array.from({length:n},(_,j)=>+(i===j)));
for(let it=0;it<80;it++){let mx=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let a=A[p][q];mx=Math.max(mx,Math.abs(a));if(Math.abs(a)<1e-14)continue;let z=(A[q][q]-A[p][p])/(2*a),u=Math.sign(z||1)/(Math.abs(z)+Math.hypot(1,z)),c=1/Math.hypot(1,u),s=c*u;
A[p][p]-=u*a;A[q][q]+=u*a;A[p][q]=A[q][p]=0;
for(let k=0;k<n;k++){if(k!==p&&k!==q){let x=A[k][p],y=A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y;}let x=V[k][p],y=V[k][q];V[k][p]=c*x-s*y;V[k][q]=s*x+c*y;}}
if(mx<1e-12)break;}return Array.from({length:n},(_,j)=>({e:A[j][j],v:Float64Array.from(V,r=>r[j])})).sort((a,b)=>a.e-b.e);}
function lanczos(H,b,m=110){let Q=[unit(b)],d=[],sub=[],last=0;for(let k=0;k<m;k++){let z=H(Q[k]);d.push(dot(z,Q[k]));for(let j=0;j<=k;j++){let w=dot(z,Q[j]);for(let i=0;i<z.length;i++)z[i]-=w*Q[j][i];}for(let j=0;j<=k;j++){let w=dot(z,Q[j]);for(let i=0;i<z.length;i++)z[i]-=w*Q[j][i];}last=norm(z);if(last<1e-11||k===m-1)break;sub.push(last);Q.push(z.map(x=>x/last));}
let A=d.map((x,i)=>Float64Array.from(d,(_,j)=>i===j?x:Math.abs(i-j)===1?sub[Math.min(i,j)]:0));return eig(A).map(o=>({...o,w:o.v[0]**2,res:Math.abs(o.v.at(-1)*last),lift:()=>Float64Array.from(b,(_,i)=>Q.reduce((s,q,j)=>s+q[i]*o.v[j],0))}));}



function displacement(N,z){let f=[1];for(let i=1;i<N;i++)f.push(f[i-1]*i);let D=Array.from({length:N},()=>new Float64Array(N));for(let m=0;m<N;m++)for(let n=0;n<N;n++){let a=0;for(let k=0;k<=Math.min(m,n);k++)a+=Math.pow(-1,n-k)*Math.pow(z,m+n-2*k)/(f[m-k]*f[n-k]*f[k]);D[m][n]=Math.exp(-z*z/2)*Math.sqrt(f[m]*f[n])*a;}return D;}
function comparator(x,N,kap=30,sign=-1,coul=true){let g=Math.sqrt(2/(3*kap)),r=x*x*Math.sqrt(6/kap),U=2*x*x/kap,om=2*r,z=Math.sqrt(g/12),D=displacement(N,z),I=Array.from({length:N},(_,i)=>Float64Array.from({length:N},(_,j)=>+(i===j))),DT=D.map((_,i)=>Float64Array.from(D,row=>row[i]));
let orientation=[[0,1,-1,0],[-1,0,1,0],[1,-1,0,0],[0,0,0,0]],matrix=s=>s===0?I:s===1?D:DT;
function solve(pair){let nv=pair?16:4,dim=nv*N,rows=Array.from({length:nv},()=>[]),pot=[];
for(let a=0;a<4;a++)for(let b=0;b<(pair?4:1);b++){let i=pair?a*4+b:a;pot.push(coul?(pair?(sign===-1?(a===b?0:U/5):(a===b?4*U/5:3*U/5)):U/5):0);for(let v=0;v<4;v++){if(v!==a)rows[i].push([pair?v*4+b:v,matrix(orientation[v][a])]);if(pair&&v!==b)rows[i].push([a*4+v,matrix(sign*orientation[v][b])]);}}
function H(w){let out=new Float64Array(dim);for(let i=0;i<nv;i++)for(let m=0;m<N;m++){let y=(pot[i]+om*m)*w[i*N+m];for(let [j,A] of rows[i])for(let n=0;n<N;n++)y-=A[m][n]*w[j*N+n];out[i*N+m]=y;}return out;}
let seed=Float64Array.from({length:dim},(_,i)=>i%N===0?1:0),ev=lanczos(H,seed,Math.min(160,dim)),ground=ev[0],v=unit(ground.lift()),res=norm(H(v).map((y,i)=>y-ground.e*v[i]));
let number=v.reduce((s,y,i)=>s+y*y*(i%N),0),edge=v.reduce((s,y,i)=>s+y*y*+(i%N>=N-2),0),same=pair?v.reduce((s,y,i)=>{let j=Math.floor(i/N);return s+y*y*+(Math.floor(j/4)===j%4)},0):null;
let lower=null,cholres=null;if(!pair){let A=Array.from({length:dim},(_,j)=>H(Float64Array.from({length:dim},(_,i)=>+(i===j))));let l=ground.e-1e-8,L=Array.from({length:dim},()=>new Float64Array(dim));for(let i=0;i<dim;i++)for(let j=0;j<=i;j++){let y=A[i][j]-(i===j?l:0);for(let k=0;k<j;k++)y-=L[i][k]*L[j][k];L[i][j]=i===j?Math.sqrt(y):y/L[j][j];if(!Number.isFinite(L[i][j]))throw Error("indefinite single threshold");}cholres=Math.max(...A.map((row,i)=>row.reduce((s,x,j)=>s+Math.abs(x-(i===j?l:0)-dot(L[i],L[j])),0)));lower=l-cholres;}return {E:ground.e,res,number,edge,same,lower,cholres};}
let q=solve(false),p=solve(true);return {x,N,kap,sign,coul,om,U,q,p,binding:2*q.E-p.E,staticAttraction:U/5};}

console.log(JSON.stringify({base:[comparator(.1,12),comparator(.1,24),comparator(.05,24),comparator(.05,40)],controls:[comparator(.1,24,30,1,true),comparator(.1,24,30,-1,false),comparator(.1,24,30,1,false)]},null,2));

