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
const DD=Array.from({length:7},(_,i)=>i+1),rows=[];for(let a of DD)for(let b of DD)if((a&b)===0)rows.push([a-1,b-1,(a|b)-1]);
function mat(k){let z=DD.map(a=>k.reduce((s,x,j)=>s+((a>>j)&1)*x,0)),A=Array.from({length:7},()=>new Float64Array(7));for(let [a,b,c] of rows){let ix=[a,b,c],phase=[z[a]/2,z[a]+z[b]/2,z[c]/2],s=[1,1,-1];for(let i=0;i<3;i++)for(let j=0;j<3;j++)A[ix[i]][ix[j]]+=s[i]*s[j]*Math.cos(phase[i]-phase[j]);}return {A,d:z.map(x=>2*Math.sin(x/2))};}
const Patch=[[0,0,0],[1,0,0],[1,1,0],[1,1,1]],D=Array.from({length:7},(_,i)=>[i+1&1,(i+1>>1)&1,(i+1>>2)&1]),sub=(a,b)=>a.map((x,i)=>x-b[i]),co=[[2,0],[0,1],[0,0],[0,-1],[-2,0],[0,-1],[0,0],[0,1]],mod=x=>(x%8+8)%8;
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;}
function plus(a,b){let n=a[0]*b[1]+b[0]*a[1],d=a[1]*b[1],g=gcd(n,d);if(d<0n)g=-g;return [n/g,d/g];}
function exact8(){let out=[];for(let a of Patch)for(let b of Patch){let d=sub(a,b),s=[0n,1n],t=[0n,1n];for(let i=0;i<8;i++)for(let j=1;j<8;j+=2)for(let k=0;k<8;k++){let q=[i,j,k],aa=14,bb=0;for(let v of D){let[a,b]=co[mod(dot(q,v))];aa-=a;bb-=b;}let [u,v]=co[mod(dot(q,d))],den=BigInt((aa*aa-2*bb*bb)*512);s=plus(s,[BigInt(u*aa-2*v*bb),den]);t=plus(t,[BigInt(v*aa-u*bb),den]);}
let val=Number(s[0])/Number(s[1])+Math.SQRT2*Number(t[0])/Number(t[1]),lo=[14142135623730950n,10000000000000000n],hi=[14142135623730951n,10000000000000000n],r=t[0]>=0n?lo:hi,lb=plus(s,[t[0]*r[0],t[1]*r[1]]);
if(lb[0]<=0n)throw Error('nonpositive exact difference');out.push({d,s:s.map(String),t:t.map(String),val,lower:Number(lb[0])/Number(lb[1])});}return out;}
function green(L){let c=Float64Array.from({length:L},(_,i)=>Math.cos(2*Math.PI*i/L)),out=Array.from({length:16},()=>0),same=out.slice(),far=out.slice(),zero=0;for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let k=0;k<L;k++){if(i+j+k===0)continue;let q=[i,j,k],lap=2*(7-D.reduce((s,d)=>s+c[dot(q,d)%L],0)),w=1/lap/L**3;zero+=w;for(let a=0;a<4;a++)for(let b=0;b<4;b++){let d=sub(Patch[a],Patch[b]),v=dot(q,d),x=c[(v%L+L)%L],y=c[((v-j*L/2)%L+L)%L];same[a*4+b]+=w*x;far[a*4+b]+=w*y;out[a*4+b]+=w*(x-y);}}return {L,zero,same,far,out,min:Math.min(...out),max:Math.max(...out)};}

function specPair(L,x,N,sign=-1,coul=true){const k=[2*Math.PI/L,0,0],{A:matr}=mat(k),m=eig(matr).find(o=>o.e>1e-8),sig=Math.sqrt(m.e),g=Math.sqrt(2/90),U=2*x*x/30,om=x*x*Math.sqrt(6/30)*sig,gr=green(L),edges=Array.from({length:4},()=>[]),lambda=[];
for(let a=0;a<4;a++)for(let b=0;b<4;b++)if(a!==b){let l=Math.min(a,b),h=Math.max(a,b),d=sub(Patch[h],Patch[l]),idx=d.reduce((s,x,j)=>s+x*2**j,0)-1,mid=Patch[h].map((x,j)=>(x+Patch[l][j])/2),z=Math.sqrt(g/(sig*L**3))*m.v[idx]*Math.cos(dot(k,mid))*(a<b?1:-1);edges[a][b]=displacement(N,z);lambda.push(z);}
function solve(which){let dim=16*N,rows=Array.from({length:16},()=>[]),pot=gr[which].map(G=>coul?U*(gr.zero+sign*G):0);
for(let a=0;a<4;a++)for(let b=0;b<4;b++){let i=a*4+b;for(let v=0;v<4;v++){if(v!==a)rows[i].push([v*4+b,edges[v][a]]);if(v!==b)rows[i].push([a*4+v,sign===1?edges[v][b]:edges[b][v]]);}}
function H(w){let out=new Float64Array(dim);for(let i=0;i<16;i++)for(let m=0;m<N;m++){let y=(pot[i]+om*m)*w[i*N+m];for(let [j,A] of rows[i])for(let n=0;n<N;n++)y-=A[m][n]*w[j*N+n];out[i*N+m]=y;}return out;}
let seed=Float64Array.from({length:dim},(_,i)=>i%N===0?1:0),ev=lanczos(H,seed,Math.min(130,dim))[0],v=unit(ev.lift()),res=norm(H(v).map((y,i)=>y-ev.e*v[i]));return {E:ev.e,res,Nph:v.reduce((s,y,i)=>s+y*y*(i%N),0),same:v.reduce((s,y,i)=>{let j=Math.floor(i/N);return s+y*y*+(Math.floor(j/4)===j%4)},0)};}
let near=solve("same"),far=solve("far");return {L,x,N,sign,coul,sig,U,om,maxLambda:Math.max(...lambda.map(Math.abs)),near,far,diff:far.E-near.E,diffU:(far.E-near.E)/U};}

console.log(JSON.stringify({exact:exact8(),grids:[green(8),green(16),green(32)],spectra:[specPair(8,.05,12),specPair(8,.05,12,1),specPair(8,.05,12,-1,false)]},null,2));

