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
function contribution(k,rs){const {A}=mat(k),e=eig(A).filter(x=>x.e>1e-14),z=D.map(a=>k.reduce((s,x,j)=>s+((a>>j)&1)*x,0)),lap=2*z.reduce((s,x)=>s+1-Math.cos(x),0),F=e.map(o=>{let sig=Math.sqrt(o.e),b=[0,1,2].map(i=>V.reduce((s,d,j)=>s+d[i]*Math.cos(z[j]/2)*o.v[j],0));return [sig,dot(b,b)/3];});return rs.map(r=>F.reduce((s,[sig,w])=>s+w/(sig*(lap+r*sig)),0));}
function integrate(L,rs,R=.45,Nrad=120,Nang=80){let out=rs.map(()=>0),inner=rs.map(()=>0),start=1e-7,dr=Math.log(R/start)/Nrad;
for(let i=0;i<L;i++)for(let j=0;j<L;j++)for(let l=0;l<L;l++){let k=[i,j,l].map(x=>2*Math.PI*(x>L/2?x-L:x)/L),q=[(k[0]+k[1])/2,(k[0]+k[2])/2,-(k[1]+k[2])/2];if(norm(q)<R)continue;let f=contribution(k,rs);out=out.map((x,j)=>x+f[j]/L**3);}
for(let ri=0;ri<Nrad;ri++){let r=start*Math.exp((ri+.5)*dr);for(let a=0;a<Nang;a++){let z=1-2*(a+.5)/Nang,phi=a*Math.PI*(3-Math.sqrt(5)),q=[r*Math.sqrt(1-z*z)*Math.cos(phi),r*Math.sqrt(1-z*z)*Math.sin(phi),r*z],k=B.map(b=>dot(b,q));let f=contribution(k,rs),w=2*r**3*dr/(Math.PI**2*Nang);inner=inner.map((x,j)=>x+w*f[j]);}}
return {L,R,rs,inner,outer:out,total:out.map((x,j)=>x+inner[j])};}

function contact(L,S,m2){const C=S*(S+1),n=L**3,D=Array.from({length:7},(_,i)=>i+1),id=(a,b,c)=>((a+L)%L*L+(b+L)%L)*L+(c+L)%L,xyz=u=>[Math.floor(u/L**2),Math.floor(u/L)%L,u%L],edges=[],adj=Array.from({length:n},()=>[]);for(let u=0;u<n;u++){let a=xyz(u);for(let d of D){let v=id(...a.map((x,j)=>x+((d>>j)&1))),j=edges.length;edges.push([u,v]);adj[u].push([v,j,1]);adj[v].push([u,j,-1]);}}
const costs=q=>Math.abs(q)===0?0:Math.abs(q)===1?1:m2;
let rows=[];for(let v=1;v<n;v++){let parent=new Map([[0,null]]),queue=[0];for(let i=0;i<queue.length;i++){let u=queue[i];for(let a of adj[u])if(!parent.has(a[0])){parent.set(a[0],[u,a[1],a[2]]);queue.push(a[0]);}}let E=new Float64Array(edges.length),u=v,len=0;while(u!==0){let [p,k,s]=parent.get(u);E[k]=s;u=p;len++;}let q=new Float64Array(n);q[0]=-1;q[v]=1;let sum=0;for(let j=0;j<edges.length;j++){let [a,b]=edges[j];for(let s of [-1,1]){if(Math.abs(E[j]+s)>S)continue;let e=costs(q[a]-s)+costs(q[b]+s)-costs(q[a])-costs(q[b]);if(e!==0)sum-=(1-E[j]*(E[j]+s)/C)/e;}}rows.push({v,len,adj:adj[0].some(a=>a[0]===v),shift:sum});}return {L,S,m2,adj:rows.filter(x=>x.adj),other:rows.filter(x=>!x.adj)};}

console.log(JSON.stringify({curvature:[integrate(24,[.1,.01,.001,.0001]),integrate(32,[.1,.01,.001,.0001])],contact:[contact(3,1000000,4),contact(3,20,4),contact(3,1000000,8),contact(3,1000000,2)]},null,2));

