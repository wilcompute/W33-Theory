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

function rotor(R,U,K,t,kind,restore=false){
let n=2*R+1,V=n**3,states=Array.from({length:V},(_,i)=>[Math.floor(i/n**2)-R,Math.floor(i/n)%n-R,i%n-R]),id=z=>z.some(x=>Math.abs(x)>R)?-1:((z[0]+R)*n+z[1]+R)*n+z[2]+R,edges=[[0,1],[0,2],[1,2]],loops=[[1,-1,1],[1,0,0],[0,1,0],[0,0,1]],pos=kind==='vac'?[[null,null]]:kind==='one'?[[0,null],[1,null],[2,null]]:Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]),dim=V*pos.length,sgn=kind==='same'?1:-1;
let diag=new Float64Array(dim),rows=Array.from({length:dim},()=>[]);
for(let a=0;a<pos.length;a++){let [x,y]=pos[a],q=[0,0,0];if(x!==null)q[x]++;if(y!==null)q[y]+=sgn;for(let i=0;i<V;i++){let z=states[i],dv=[0,0,0];edges.forEach(([a,b],e)=>{dv[a]-=z[e];dv[b]+=z[e]});let b=dv.map((v,j)=>v-q[j]),j=a*V+i;diag[j]=U/2*(dot(z,z)+dot(b,b))+(restore&&y!==null?U*(x===y?.5:.25):0);for(let l of loops)for(let s of [-1,1]){let k=id(z.map((v,i)=>v+s*l[i]));if(k>=0)rows[j].push([a*V+k,-K/2]);}
if(x!==null)for(let v=0;v<3;v++)if(v!==x){let e=edges.findIndex(([a,b])=>a===Math.min(x,v)&&b===Math.max(x,v)),u=z.slice();u[e]+=x<v?1:-1;let k=id(u),a2=pos.findIndex(([a,b])=>a===v&&b===y);if(k>=0)rows[j].push([a2*V+k,-t]);}
if(y!==null)for(let v=0;v<3;v++)if(v!==y){let e=edges.findIndex(([a,b])=>a===Math.min(y,v)&&b===Math.max(y,v)),u=z.slice();u[e]+=sgn*(y<v?1:-1);let k=id(u),a2=pos.findIndex(([a,b])=>a===x&&b===v);if(k>=0)rows[j].push([a2*V+k,-t]);}}}
let H=x=>Float64Array.from(x,(v,i)=>diag[i]*v+rows[i].reduce((s,[j,w])=>s+w*x[j],0)),seed=Float64Array.from({length:dim},(_,i)=>Math.exp(-.3*dot(states[i%V],states[i%V]))),ev=lanczos(H,seed,Math.min(130,dim))[0],v=unit(ev.lift()),res=norm(H(v).map((x,i)=>x-ev.e*v[i])),boundary=v.reduce((s,x,i)=>s+x*x*+(states[i%V].some(y=>Math.abs(y)===R)),0),same=kind==='opp'||kind==='same'?v.reduce((s,x,i)=>{let [a,b]=pos[Math.floor(i/V)];return s+x*x*+(a===b);},0):null;
return {R,U,K,t,kind,restore,dim,E:ev.e,res,boundary,same};}
function trial(R,K,t=.2){let a=[rotor(R,1,K,t,'vac'),rotor(R,1,K,t,'one'),rotor(R,1,K,t,'opp'),rotor(R,1,K,t,'opp',true),rotor(R,1,K,t,'same')];return {R,K,t,states:a,gap:2*a[1].E-a[2].E-a[0].E,noCrossGap:2*a[1].E-a[3].E-a[0].E,sameGap:2*a[1].E-a[4].E-a[0].E};}

function checkGauss(R){let D=[[-1,-1,0,-1,0,0],[1,0,-1,0,-1,0],[0,1,1,0,0,-1]],P=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>4*+(i===j)-D.reduce((s,d,k)=>s+d[i]*d[j],0)-D.reduce((s,d)=>s+d[i],0)*D.reduce((s,d)=>s+d[j],0))),qset=[[0,0,0]];for(let a=0;a<3;a++){let q=[0,0,0];q[a]=1;qset.push(q);for(let b=0;b<3;b++){let q=[0,0,0];q[a]++;q[b]--;qset.push(q);q=[0,0,0];q[a]++;q[b]++;qset.push(q);}}let tested=0;for(let a=-R;a<=R;a++)for(let b=-R;b<=R;b++)for(let c=-R;c<=R;c++)for(let q of qset){let z=[a,b,c],e=z.concat(D.map((d,i)=>d.slice(0,3).reduce((s,x,j)=>s+x*z[j],0)-q[i])),rho=D.map(d=>d.reduce((s,x,j)=>s+x*e[j],0));if(rho.some((x,i)=>x!==q[i]))throw Error("Gauss");let lhs=4*e.reduce((s,x)=>s+x*x,0),long=q.reduce((s,x)=>s+x*x,0)+q.reduce((s,x)=>s+x,0)**2,trans=e.reduce((s,x,i)=>s+x*P[i].reduce((s,y,j)=>s+y*e[j],0),0);if(lhs!==long+trans)throw Error("split");tested++;}return {R,tested,P4:P,scalarOpp:-.075-Math.sqrt(.005625+.32),scalarGap:-.225+Math.sqrt(.005625+.32)};}
console.log(JSON.stringify({integer:checkGauss(3),R2:[trial(2,0),trial(2,.3),trial(2,1),trial(2,3)],higher:[trial(3,.3),trial(3,1),trial(3,3),trial(4,3)]},null,2));

