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


const D=Array.from({length:7},(_,i)=>i+1),rows=[];for(let a of D)for(let b of D)if((a&b)===0)rows.push([a-1,b-1,(a|b)-1]);
function mat(k){let z=D.map(a=>k.reduce((s,x,j)=>s+((a>>j)&1)*x,0)),A=Array.from({length:7},()=>new Float64Array(7));for(let [a,b,c] of rows){let ix=[a,b,c],phase=[z[a]/2,z[a]+z[b]/2,z[c]/2],s=[1,1,-1];for(let i=0;i<3;i++)for(let j=0;j<3;j++)A[ix[i]][ix[j]]+=s[i]*s[j]*Math.cos(phase[i]-phase[j]);}return {A,d:z.map(x=>2*Math.sin(x/2))};}
function integrated(L){let w=Array(7).fill(0),P=Array(7).fill(0),ac=Array(7).fill(0),opt=Array(7).fill(0),mx=0,ward=0;
for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let l=0;l<L;l++){let k=[i,j,l].map(x=>2*Math.PI*(x>L/2?x-L:x)/L),{A,d}=mat(k),A0=A.map(v=>v.slice()),e=eig(A),pos=e.filter(x=>x.e>1e-9);ward=Math.max(ward,norm(Float64Array.from(A0,row=>dot(row,d))));if(i+j+l!==0&&pos.length!==6)throw Error('rank');if(i+j+l!==0)mx=Math.max(mx,Math.abs(e[0].e));for(let h=0;h<pos.length;h++){let q=pos[h],s=Math.sqrt(q.e);for(let f=0;f<7;f++){let a=q.v[f]**2;P[f]+=a;w[f]+=a/s;if(h<2&&i+j+l!==0)ac[f]+=a/s;else opt[f]+=a/s;}}}
let v=L**3,out=w.map((x,i)=>({d:D[i],P:P[i]/v,J:x/v,soft:ac[i]/v,opt:opt[i]/v}));return {L,mx,ward,traceP:P.reduce((s,x)=>s+x,0)/v,out};}
function info(J,P,kap){let g=Math.sqrt(2/(3*kap)),N=g*J/2,Z=Math.exp(-N/2),pe=(1-Math.sqrt(1-Z*Z))/2,I=1+pe*Math.log2(pe)+(1-pe)*Math.log2(1-pe);return {kap,N,Z,prob:Z*Z,pe,I,EoverU:P/2};}


const B=[[1,1,1],[1,-1,-1],[-1,1,-1]],V=D.map(d=>[0,1,2].map(i=>B.reduce((s,b,j)=>s+((d>>j)&1)*b[i],0)));

function fft(re,im,n,inv){for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}}for(let len=2;len<=n;len*=2){let ang=(inv?2:-2)*Math.PI/len,ca=Math.cos(ang),sa=Math.sin(ang);for(let i=0;i<n;i+=len){let c=1,s=0;for(let j=0;j<len/2;j++){let u=i+j,v=u+len/2,x=re[v]*c-im[v]*s,y=re[v]*s+im[v]*c;re[v]=re[u]-x;im[v]=im[u]-y;re[u]+=x;im[u]+=y;let z=c*ca-s*sa;s=s*ca+c*sa;c=z;}}}if(inv)for(let i=0;i<n;i++){re[i]/=n;im[i]/=n;}}
function greenFFT(L){let V=L**3,re=new Float64Array(V),im=new Float64Array(V),co=Float64Array.from({length:L},(_,i)=>Math.cos(2*Math.PI*i/L));for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let k=0;k<L;k++)if(i+j+k!==0)re[(i*L+j)*L+k]=1/(2*(7-co[i]-co[j]-co[k]-co[(i+j)%L]-co[(i+k)%L]-co[(j+k)%L]-co[(i+j+k)%L]));let a=new Float64Array(L),b=new Float64Array(L);for(let axis=0;axis<3;axis++){let s=L**axis;for(let i=0;i<V;i++)if(Math.floor(i/s)%L===0){for(let j=0;j<L;j++){a[j]=re[i+j*s];b[j]=im[i+j*s];}fft(a,b,L,true);for(let j=0;j<L;j++){re[i+j*s]=a[j];im[i+j*s]=b[j];}}}return re;}

function pathEnsemble(L,M=128,g=Math.sqrt(2/90)){
let V=L**3,G=greenFFT(L),bits=D.map(a=>[a&1,(a>>1)&1,(a>>2)&1]),id=a=>a.reduce((s,x)=>s*L+(x%L+L)%L,0),xyz=r=>[Math.floor(r/L**2),Math.floor(r/L)%L,r%L],source=[0,0,0],sink=[L/2,0,0],phi=Float64Array.from({length:V},(_,r)=>G[r]-G[id(xyz(r).map((x,i)=>x-sink[i]))]);let rng=123456789,rand=()=>((rng=(Math.imul(rng,1664525)+1013904223)>>>0)/2**32);
function path(){let v=id(sink),out=[];for(let count=0;v!==0;count++){if(count>V)throw Error("flow cycle");let x=xyz(v),z=[];for(let e=0;e<7;e++)for(let s of [-1,1]){let y=x.map((a,j)=>a+s*bits[e][j]),w=id(y),q=phi[w]-phi[v];if(q>1e-13)z.push({w,q,base:s===1?v:w,e,s});}let Q=z.reduce((s,x)=>s+x.q,0),r=rand()*Q,a=z.at(-1);for(let v of z){r-=v.q;if(r<=0){a=v;break;}}out.push(a);v=a.w;}return out;}
let pairs=Array.from({length:M},()=>{let a=path(),b=path(),c=new Map;for(let x of a)c.set(x.base*7+x.e,x.s);for(let x of b)c.set(x.base*7+x.e,(c.get(x.base*7+x.e)||0)-x.s);let dotp=0,ma=new Map(a.map(x=>[x.base*7+x.e,x.s]));for(let x of b)dotp+=(ma.get(x.base*7+x.e)||0)*x.s;return {a:a.length,b:b.length,inter:dotp,delta:[...c].filter(x=>x[1]).map(([k,s])=>({x:xyz(Math.floor(k/7)),e:k%7,s})),var:0};});
let C=Float64Array.from({length:2*L},(_,i)=>Math.cos(Math.PI*i/L)),S=Float64Array.from({length:2*L},(_,i)=>Math.sin(Math.PI*i/L));for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let k=0;k<L;k++){let q=[i,j,k].map(x=>x>L/2?x-L:x),theta=q.map(x=>2*Math.PI*x/L),ev=eig(mat(theta).A).filter(o=>o.e>1e-9);
let J=Array.from({length:7},()=>new Float64Array(7));for(let o of ev){let w=1/Math.sqrt(o.e);for(let a=0;a<7;a++)for(let b=0;b<7;b++)J[a][b]+=w*o.v[a]*o.v[b];}
for(let p of pairs){let re=new Float64Array(7),im=new Float64Array(7);for(let v of p.delta){let a=(2*dot(q,v.x)+dot(q,bits[v.e]))%(2*L);a=(a+2*L)%(2*L);re[v.e]+=v.s*C[a];im[v.e]+=v.s*S[a];}let w=0;for(let a=0;a<7;a++)for(let b=0;b<7;b++)w+=J[a][b]*(re[a]*re[b]+im[a]*im[b]);p.var+=w/V;}}
let den=0,num=0,len=0,inter=0;for(let p of pairs){let O=Math.exp(-g*p.var/4);den+=O;num+=O*p.inter;len+=(p.a+p.b)/2;inter+=p.inter;}return {L,M,g,den:den/M,weightedIntersection:num/den,energyOverU:num/(2*den),pathLen:len/M,unweightedIntersection:inter/M,idealEnergyOverU:G[0]-G[id(sink)],meanVar:pairs.reduce((s,p)=>s+p.var,0)/M};}

console.log(JSON.stringify([pathEnsemble(8,256),pathEnsemble(16,128)],null,2));

