function run(){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(x,m)=>{if(!x)throw Error(m)},N=8,E=I(N).map(i=>[i,(i+1)%N]),n=2**N,states=I(n),bits=(s,i)=>(s>>i)&1,pop=s=>I(N).reduce((a,i)=>a+bits(s,i),0),sector=states.filter(s=>pop(s)===4),index=new Map(sector.map((s,i)=>[s,i])),M=sector.length,rates=E.map((_,i)=>.3+.1*Math.cos(i*1.7));
const move=sector.map(s=>E.map(([i,j])=>index.get(s^((bits(s,i)^bits(s,j))*((1<<i)|(1<<j))))));
function L(v){return v.map((x,i)=>sum(move[i].map((j,k)=>rates[k]*(x-v[j]))))}
function LG(v){let a=v.map(()=>0);E.forEach(([i,j],k)=>{let t=rates[k]*(v[i]-v[j]);a[i]+=t;a[j]-=t});return a}
const obs=I(N).map(i=>sector.map(s=>bits(s,i)-.5)),chi=.25*N/(N-1);let closure=0;for(let i=0;i<N;i++){let a=L(obs[i]),e=LG(I(N).map(j=>+(i===j)));closure=Math.max(closure,...a.map((v,j)=>Math.abs(v-sum(e.map((x,k)=>x*obs[k][j])))))}ok(closure<1e-13,"closure");
function prop(v,f,t){let steps=Math.ceil(t*4),h=t/steps;for(let k=0;k<steps;k++){let x=v.slice(),q=v.slice();for(let j=1;j<=32;j++){q=f(q).map(v=>-h*v/j);x=x.map((v,i)=>v+q[i])}v=x}return v}
let corr=[];for(let t of [.1,1,4,10,30]){let a=prop(obs[0],L,t),b=prop(I(N).map(i=>+(i===0)-1/N),LG,t),exact=chi*b[0],num=dot(obs[0],a)/M;ok(Math.abs(exact-num)<1e-12,"regression");corr.push({t,exact,num})}
function solve(A,b){let n=b.length,a=A.map((r,i)=>[...r,b[i]]);for(let j=0;j<n;j++){let p=j;for(let i=j+1;i<n;i++)if(Math.abs(a[i][j])>Math.abs(a[p][j]))p=i;[a[p],a[j]]=[a[j],a[p]];let d=a[j][j];a[j]=a[j].map(v=>v/d);for(let i=0;i<n;i++)if(i!==j){let d=a[i][j];a[i]=a[i].map((v,k)=>v-d*a[j][k])}}return a.map(r=>r[n])}
let A=I(N).map(i=>LG(I(N).map(j=>+(i===j))).map(x=>x+1/N)),a=I(N).map(i=>+(i===0)-1/N),pred=2*chi*dot(a,solve(A,a));
let B=I(M).map(i=>L(I(M).map(j=>+(i===j))).map(x=>x+1/M)),exact=2*dot(obs[0],solve(B,obs[0]))/M;ok(Math.abs(pred-exact)<1e-11,"phase rate");
let dephasing=[];for(let eps of [.02,.05,.1,.2]){let t=50,steps=250,h=t/steps,re=I(M).map(()=>1),im=I(M).map(()=>0);for(let k=0;k<steps;k++){let x=re.slice(),y=im.slice(),u=re.slice(),v=im.slice();for(let j=1;j<=24;j++){let Lu=L(u),Lv=L(v),w=u.map((z,i)=>h*(-Lu[i]-eps*obs[0][i]*v[i])/j),q=v.map((z,i)=>h*(-Lv[i]+eps*obs[0][i]*u[i])/j);u=w;v=q;x=x.map((z,i)=>z+u[i]);y=y.map((z,i)=>z+v[i])}re=x;im=y}let coherence=Math.hypot(sum(re),sum(im))/M;dephasing.push({eps,t,coherence,rate:-2*Math.log(coherence)/(eps*eps*t),asymptotic_variance_rate:pred})}
return {sites:N,fixed_particles:4,sector:M,closure,corr,phase_rate:pred,configuration_rate:exact,dephasing,scope:"logical block SWAP Lindblad random-unitary channel with exact local conserved density diffusion, uniform fixed-charge stationary state; not microscopic Hamiltonian derivation or arbitrary quantum noise"}
}
console.log(JSON.stringify(run(),null,2));
