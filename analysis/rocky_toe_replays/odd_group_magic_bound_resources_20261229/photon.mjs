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


function tetra(R,U,K,q,dt=null){let n=2*R+1,V=n**3,states=Array.from({length:V},(_,i)=>[Math.floor(i/n**2)-R,Math.floor(i/n)%n-R,i%n-R]),id=z=>z.some(x=>Math.abs(x)>R)?-1:((z[0]+R)*n+z[1]+R)*n+z[2]+R,loops=[[1,-1,1],[1,0,0],[0,1,0],[0,0,1]],diag=states.map(z=>{let [a,b,c]=z,dv=[-a-b,a-c,b+c],e=dv.map((x,i)=>x-q[i]);return U/2*(dot(z,z)+dot(e,e));});
let H;
if(dt===null){let rows=states.map(z=>loops.flatMap(l=>[-1,1].map(s=>id(z.map((x,i)=>x+s*l[i])))).filter(i=>i>=0));H=x=>Float64Array.from(x,(v,i)=>diag[i]*v-K/2*rows[i].reduce((s,j)=>s+x[j],0));}
else {let w=K*dt/2,map=new Map([["0,0,0",1]]);for(let l of loops){let out=new Map;for(let [key,v] of map){let a=key.split(",").map(Number);for(let m=-3;m<=3;m++){let k=a.map((x,i)=>x+m*l[i]).join(),z=v*w**(m*m);out.set(k,(out.get(k)||0)+z);}}map=out;}let shifts=[...map].map(([k,v])=>[k.split(",").map(Number),v]).filter(a=>a[1]>1e-15),d=diag.map(v=>Math.exp(-dt*v/2)),rows=states.map(z=>shifts.map(([a,v])=>[id(z.map((x,i)=>x+a[i])),v]).filter(a=>a[0]>=0));H=x=>Float64Array.from(x,(v,i)=>(v-d[i]*rows[i].reduce((s,[j,w])=>s+w*d[j]*x[j],0))/dt);}
let seed=Float64Array.from(states,z=>Math.exp(-dot(z,z)/4)),ev=lanczos(H,seed,Math.min(120,V))[0],v=unit(ev.lift()),res=norm(H(v).map((x,i)=>x-ev.e*v[i])),E=dt===null?ev.e:-Math.log(1-dt*ev.e)/dt,bound=v.reduce((s,x,i)=>s+x*x*+states[i].some(a=>Math.abs(a)===R),0);return {E,res,bound,v,states,id};}
function pathControl(R,K){let g=tetra(R,1,K,[0,0,0]),a=tetra(R,1,K,[1,0,0]),paths=[[0,0,0],[-1,0,0],[0,-1,0]],p=[.5,.25,.25],O=paths.map(x=>paths.map(y=>g.states.reduce((s,z,i)=>{let j=g.id(z.map((v,k)=>v+x[k]-y[k]));return s+(j<0?0:g.v[i]*g.v[j]);},0))),D=O.reduce((s,row,i)=>s+row.reduce((u,v,j)=>u+p[i]*p[j]*v,0),0);return {K,R,chargedGap:a.E-g.E,ground:g.E,overlap:O,denominator:D,pathUpper:.25/D,Coulomb:.25,bound:g.bound,chargedBound:a.bound,res:g.res};}
function transfer(R,K,dt){let q=[[0,0,0],[1,0,0],[1,-1,0]],a=q.map(v=>tetra(R,1,K,v,dt)),b=q.map(v=>tetra(R,1,K,v,null));return {dt,K,R,transfer:[a[1].E-a[0].E,a[2].E-a[0].E],Hamiltonian:[b[1].E-b[0].E,b[2].E-b[0].E],maxResidual:Math.max(...a.map(x=>x.res)),bounds:a.map(x=>x.bound)};}

function dual(N,U,K,a){let bt=1/(U*a),w=K*a/2,bs=1/(2*Math.log(1/w)),Q=Float64Array.from({length:N},(_,i)=>4*Math.sin(Math.PI*(i+.5)/N)**2),s1=0,t1=0,root=0;for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++){let x=Q[i],y=Q[j],z=Q[k],s=x+y+z,I=1/Math.sqrt(bs*s*(bs*s+4*bt));s1+=(x+y)*I;t1+=(y+z)*I;root+=Math.sqrt(s);}let V=N**3,S=2*Math.PI**2*bs*(1-bs*s1/V),T=2*Math.PI**2*bt*bs*t1/V;return {N,U,K,a,bt,bs,w,S,T,spatialRatio:S/(2*Math.PI**2*bs),temporalRatio:T/(2*Math.PI**2*Math.sqrt(bt*bs)*root/(3*V)),eMinusS:Math.exp(-S)};}
function spatialWeightError(K,a){let w=K*a/2,mx=0,ham=0;for(let i=0;i<=10000;i++){let x=2*Math.PI*i/10000,V=1;for(let m=1;m<=10;m++)V+=2*w**(m*m)*Math.cos(m*x);mx=Math.max(mx,Math.abs(V-Math.exp(K*a*Math.cos(x))));ham=Math.max(ham,Math.abs(-Math.log(V)/a+K*Math.cos(x)));}return {K,a,w,maxWeightError:mx,maxGeneratorError:ham,ratio:ham/(K*K*a/2)};}
console.log(JSON.stringify({path:[0,.3,1,3,8].map(K=>pathControl(4,K)),transfer:[.2,.1,.05,.02,.01].map(a=>transfer(3,3,a)),anisotropic:[.1,.03,.01,.003,.001,1e-4,1e-6].map(a=>dual(64,1,10,a)),weight:[.1,.03,.01,.003,.001].map(a=>spatialWeightError(10,a))},null,2));

