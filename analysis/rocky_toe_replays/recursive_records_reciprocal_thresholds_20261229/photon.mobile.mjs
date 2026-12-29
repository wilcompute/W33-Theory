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


function complexLanczos(H,b,m=100){let N=b.length/2,d=[],sub=[],Q=[unit(b)],last=0;for(let k=0;k<m;k++){let z=H(Q[k]);d.push(dot(z,Q[k]));for(let sweep=0;sweep<2;sweep++)for(let j=0;j<=k;j++){let a=0,b=0,q=Q[j];for(let i=0;i<N;i++){a+=q[i]*z[i]+q[i+N]*z[i+N];b+=q[i]*z[i+N]-q[i+N]*z[i];}for(let i=0;i<N;i++){z[i]-=a*q[i]-b*q[i+N];z[i+N]-=a*q[i+N]+b*q[i];}}last=norm(z);if(last<1e-12||k===m-1)break;sub.push(last);Q.push(z.map(x=>x/last));}let A=d.map((x,i)=>Float64Array.from(d,(_,j)=>i===j?x:Math.abs(i-j)===1?sub[Math.min(i,j)]:0));let g=eig(A)[0];return {E:g.e,v:unit(Float64Array.from(b,(_,i)=>Q.reduce((s,q,j)=>s+q[i]*g.v[j],0)))};}
function mobile(L,x,cut,sign=-1,coul=true,farOnly=false){let V=L**3,g=Math.sqrt(2/90),U=2*x*x/30,r=x*x*Math.sqrt(6/30),modes=[];for(let k of [[2*Math.PI/L,0,0],[0,2*Math.PI/L,0]]){let z=eig(mat(k).A).find(o=>o.e>1e-8),sig=Math.sqrt(z.e);for(let s of [1,-1])modes.push({k:k.map(x=>s*x),sig,u:z.v});}let f=[];for(let a=0;a<=cut;a++)for(let b=0;b<=cut-a;b++)for(let c=0;c<=cut-a-b;c++)for(let d=0;d<=cut-a-b-c;d++)f.push([a,b,c,d]);let nf=f.length,dim=V*nf,occ=f.map(a=>a.reduce((s,x,i)=>s+x*r*modes[i].sig,0)),moment=f.map(a=>[0,1,2].map(i=>a.reduce((s,n,j)=>s+n*modes[j].k[i],0))),CV=Float64Array.from({length:L},(_,i)=>Math.cos(2*Math.PI*i/L)),id=a=>a.reduce((s,x)=>s*L+(x%L+L)%L,0),xyz=r=>[Math.floor(r/L**2),Math.floor(r/L)%L,r%L],G=new Float64Array(V);
for(let a=0;a<L;a++)for(let b=0;b<L;b++)for(let c=0;c<L;c++){if(a+b+c===0)continue;let q=[a,b,c],w=1/(2*(7-D.reduce((s,d)=>s+CV[dot(q,d)%L],0)))/V;for(let n=0;n<V;n++)G[n]+=w*CV[dot(q,xyz(n))%L];}
let allD=D.concat(D.map(d=>d.map(x=>-x))),trans=allD.map((d,di)=>{let idx=di%7,s=di<7?1:-1;let mats=modes.map(m=>displacement(cut+1,s*Math.sqrt(g/(2*m.sig*V))*m.u[idx]));return f.map((a,i)=>f.map((b,j)=>{let v=1;for(let z=0;z<4;z++)v*=mats[z][b[z]][a[z]];return v;}));});
let forbidden=new Set([0,...allD.map(d=>id(d))]);let allowed=i=>!farOnly||!forbidden.has(Math.floor(i/nf));let row=[]; // store column-wise transitions from source
for(let rr=0;rr<V;rr++)for(let i=0;i<nf;i++){let src=rr*nf+i,q=xyz(rr),out=[];for(let d=0;d<14;d++){let dd=allD[d],r1=id(q.map((x,j)=>x-dd[j])),r2=id(q.map((x,j)=>x+dd[j]));for(let j=0;j<nf;j++){let b=trans[d][i][j];if(Math.abs(b)<1e-13)continue;let phase1=dot(dd,moment[i].map((x,k)=>(x+moment[j][k])/2)),phase2=-dot(q.map((x,k)=>x+dd[k]/2),moment[j].map((x,k)=>x-moment[i][k]));let b2=sign===1?b:trans[(d+7)%14][i][j];out.push([r1*nf+j,-b*Math.cos(phase1),-b*Math.sin(phase1)]);out.push([r2*nf+j,-b2*Math.cos(phase2),-b2*Math.sin(phase2)]);}}row.push(out);}
function H(w){let out=new Float64Array(2*dim);for(let i=0;i<dim;i++){if(!allowed(i)){out[i]+=100*w[i];out[i+dim]+=100*w[i+dim];continue;}let a=w[i],b=w[i+dim],diag=occ[i%nf]+(coul?sign*U*G[Math.floor(i/nf)]:0);out[i]+=diag*a;out[i+dim]+=diag*b;for(let [j,c,d] of row[i]){if(!allowed(j))continue;out[j]+=c*a-d*b;out[j+dim]+=d*a+c*b;}}return out;}
let seed=Float64Array.from({length:dim*2},(_,i)=>i<dim&&i%nf===0&&allowed(i)?1:0),o=complexLanczos(H,seed,110),a=o.v,res=norm(H(a).map((y,i)=>y-o.E*a[i])),pr=new Float64Array(V),num=0;
for(let i=0;i<dim;i++){let w=a[i]**2+a[i+dim]**2;pr[Math.floor(i/nf)]+=w;num+=w*f[i%nf].reduce((s,x)=>s+x,0);}return {L,x,cut,sign,coul,farOnly,dim,U,E:o.E,res,ph:num,atZero:pr[0],g:dot(pr,G),uniform:1/V,adj:allD.reduce((s,d)=>s+pr[id(d)],0),adjUniform:14/V,modeSig:modes.map(m=>m.sig)};}


for(const q of [[6,.1,1,-1,true],[6,.1,1,1,true],[6,.1,1,-1,false],[8,.1,1,-1,true],[8,.1,1,1,true],[8,.1,1,-1,false],[6,.1,2,-1,true],[6,.1,2,-1,false],[6,.1,2,1,true],[6,.1,2,1,false]])console.log(JSON.stringify(mobile(...q)));

