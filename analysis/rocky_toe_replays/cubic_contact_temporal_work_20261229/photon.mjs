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

const result=[integrated(8),integrated(16),integrated(24)];
const z=result.at(-1).out;
const vals=[z[0],z[2]].map(a=>[30,100,300].map(k=>info(a.J,a.P,k)));
const alpha=Math.sqrt(2/90)/(8*Math.PI),ir=[.1,.5,.9,.99].map(b=>{let A=alpha/Math.PI*(Math.log((1+b)/(1-b))/b-2);return {beta:b,alpha,A,decadesForHalfOverlap:Math.log10(2)/A,overlapAt1e12:Math.pow(1e-12,A)};});
console.log(JSON.stringify({result,vals,ir},null,2));

