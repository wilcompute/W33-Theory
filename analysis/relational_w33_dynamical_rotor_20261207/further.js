// node further.js > further_results.json
function further(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m||"assert")};
function eig(A){let n=A.length;A=A.map(r=>r.slice());let V=R(n).map(i=>R(n).map(j=>+(i===j)));for(let it=0;it<80;it++){let m=0;for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){let z=A[p][q];m=Math.max(m,Math.abs(z));if(Math.abs(z)<1e-13)continue;let th=.5*Math.atan2(2*z,A[q][q]-A[p][p]),c=Math.cos(th),s=Math.sin(th),a=A[p][p],b=A[q][q];for(let i=0;i<n;i++){let x=V[i][p],y=V[i][q];V[i][p]=c*x-s*y;V[i][q]=s*x+c*y;if(i!==p&&i!==q){let x=A[i][p],y=A[i][q];A[p][i]=c*x-s*y;A[i][p]=A[p][i];A[q][i]=s*x+c*y;A[i][q]=A[q][i]}}A[p][p]=c*c*a-2*s*c*z+s*s*b;A[q][q]=s*s*a+2*s*c*z+c*c*b;A[p][q]=A[q][p]=0}if(m<1e-12)break}let ids=R(n).sort((a,b)=>A[a][a]-A[b][b]);return {E:ids.map(i=>A[i][i]),V:ids.map(j=>V.map(r=>r[j]))}}
let rings=[];for(let S of [2,4,8,16,22,32]){let N=2*S+1,m=R(N).map(i=>i-S);for(let k of [0,.25,1,4,"spin"]){let f=m.map(x=>x===S?0:k==="spin"?Math.sqrt(1-x*(x+1)/(S*(S+1))):Math.exp(-k*(x+.5)**2/(2*(S+.5)**2)));let A=R(N).map(i=>R(N).map(j=>Math.abs(i-j)===1?-(f[Math.min(i,j)]**4):0));let {E,V}=eig(A),e2=dot(V[0].map(x=>x*x),m.map(x=>x*x));if(k===0){assert(Math.abs(E[0]+2*Math.cos(Math.PI/(N+1)))<1e-10);assert(Math.abs(E[1]+2*Math.cos(2*Math.PI/(N+1)))<1e-10)}rings.push({S,k,dimension:N,ground:E[0],gap:E[1]-E[0],flux_variance:e2})}}
let rotor=[];for(let c of [.1,.5,1,2])for(let K of [-2,-1,0,1,2,3]){let t=1,A=[[c*K*K,-t],[-t,c*(K-1)**2]],{E}=eig(A),p=c*(K*K-K+.5)-Math.sqrt(t*t+c*c*(K-.5)**2);assert(Math.abs(E[0]-p)<1e-12);rotor.push({c,K,ground:E[0],excited:E[1],static_phase_stiffness:0})}
return {rings,rotor}
}
console.log(JSON.stringify(further(),null,2));
