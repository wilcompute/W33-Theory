const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((v,i)=>v*b[i])),ok=(v,m)=>{if(!v)throw Error(m)},W=C.weights,key=a=>a.join(",");
let P=[10,11].map(k=>new Set(C.triples.filter(x=>x.t.includes(k)).flatMap(x=>x.t.filter(j=>j!==k)))),p=I(27).map(i=>+P[0].has(i)+ +P[1].has(i)),G=[I(27).map(()=>1/Math.sqrt(27)),...I(6).map(j=>W.map(w=>(j<5?w[j]/2:sum(w.slice(5))/(2*Math.sqrt(3)))/Math.sqrt(6)))];
function basis(n,exclude){let q=[];for(let i=0;i<n;i++){let v=I(n).map(j=>+(i===j));for(let pass=0;pass<2;pass++)for(let u of [...exclude,...q]){let c=dot(u,v);v=v.map((x,k)=>x-c*u[k])}let z=Math.sqrt(dot(v,v));if(z>1e-9)q.push(v.map(x=>x/z))}return q}
function eig(A){A=A.map(r=>r.slice());let n=A.length;for(let t=0;t<100*n*n;t++){let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>m){p=i;q=j;m=Math.abs(A[i][j])}if(m<1e-12)return A.map((r,i)=>r[i]);let a=A[p][p],b=A[q][q],d=A[p][q],th=.5*Math.atan2(2*d,b-a),c=Math.cos(th),s=Math.sin(th);A[p][p]=c*c*a+s*s*b-2*c*s*d;A[q][q]=s*s*a+c*c*b+2*c*s*d;A[p][q]=A[q][p]=0;for(let j=0;j<n;j++)if(j!==p&&j!==q){let u=A[j][p],v=A[j][q];A[j][p]=A[p][j]=c*u-s*v;A[j][q]=A[q][j]=s*u+c*v}}throw Error("eig")}
let groups=new Map;for(let i=0;i<27;i++)for(let j=0;j<27;j++){let r=W[i].map((x,k)=>x-W[j][k]),k=key(r);if(!groups.has(k))groups.set(k,{r,pairs:[]});groups.get(k).pairs.push([i,j])}
let spectrum=[];for(let {r,pairs} of groups.values()){let n=pairs.length,ex=dot(r,r)===0?G:dot(r,r)===8?[I(n).map(()=>1/Math.sqrt(n))]:[],Q=basis(n,ex),d=pairs.map(([i,j])=>(p[i]+p[j])/2),B=Q.map(a=>Q.map(b=>sum(a.map((x,i)=>x*b[i]*d[i])))),ev=B.length?eig(B):[];for(let z of ev)spectrum.push({r,z})}
ok(spectrum.length===650,"dimension");let directions=[[1,-1,0,0,0,0,0,0].map(x=>x/2),[0,0,0,1,-1,0,0,0].map(x=>x/2),[2,2,2,-3,-3,0,0,0].map(x=>x/Math.sqrt(60))];
// h_i = w_i dot a /2, canonical Tr5 a²=1/2.
let T=directions.map(a=>sum(spectrum.map(({r})=>(dot(r,a)/2)**2)));ok(T.every(x=>Math.abs(x-150)<1e-10),"indices "+T);
let hist={};for(let {z} of spectrum){let k=z.toFixed(9);hist[k]=(hist[k]||0)+1}
let rows=[];for(let l of [.1,1,4,10]){let logTr=directions.map(a=>sum(spectrum.map(({r,z})=>(dot(r,a)/2)**2*Math.log(1+l*z))));ok(Math.max(...logTr)-Math.min(...logTr)<1e-10,"universal thresholds");rows.push({l,logWeightedIndex:logTr,deltaAlphaInverse:logTr.map(v=>-v/(24*Math.PI))})}
return {weightGroups:groups.size,dimension:spectrum.length,portalMassCoefficientHistogram:hist,dynkinIndex:T,rows,scope:"pure 650 Gaussian heavy block at fixed singlet pair, no light-heavy kinetic mixing or full broken gauge multiplet threshold. Mass-squared convention 1+lambda*z; shift alpha_low^-1-alpha_high^-1 at mu=1 from real scalar alone. Root generator signs removable by diagonal rephasing within each nonzero root weight block."}
}
console.log(JSON.stringify(run(C),null,2));
