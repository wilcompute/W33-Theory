const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=x=>x.reduce((a,b)=>a+b,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(x,m)=>{if(!x)throw Error(m)},W=C.weights,key=a=>a.join(",");
let P=[10,11].map(k=>new Set(C.triples.filter(x=>x.t.includes(k)).flatMap(x=>x.t.filter(j=>j!==k)))),p=I(27).map(i=>+P[0].has(i)+ +P[1].has(i)),G=[I(27).map(()=>1),...I(6).map(j=>W.map(w=>j<5?w[j]/2:sum(w.slice(5))/(2*Math.sqrt(3))))],idx=new Map(W.map((w,i)=>[key(w),i])),roots=new Map;
for(let a of W)for(let b of W){let r=a.map((x,i)=>x-b[i]);if(dot(r,r)===8&&r.find(Boolean)>0)roots.set(key(r),r)}
const transitions=[...roots.values()].map(r=>W.flatMap((w,i)=>{let j=idx.get(key(w.map((x,k)=>x+r[k])));return j===undefined?[]:[[i,j]]}));
function solve(A,b){let n=b.length,M=A.map((r,i)=>[...r,b[i]]);for(let i=0;i<n;i++){let k=i;for(let j=i+1;j<n;j++)if(Math.abs(M[j][i])>Math.abs(M[k][i]))k=j;[M[i],M[k]]=[M[k],M[i]];let d=M[i][i];ok(Math.abs(d)>1e-12,"inverse");M[i]=M[i].map(x=>x/d);for(let j=0;j<n;j++)if(i!==j){let d=M[j][i];M[j]=M[j].map((v,k)=>v-d*M[i][k])}}return M.map(r=>r[n])}
let l=1,g=.1,D=p.map(x=>1/(1+l*x)),gram=G.map(q=>G.map(k=>sum(q.map((v,i)=>v*k[i]*D[i]))));
function evala(a,coupling,mu){a=a.map(x=>x*Math.sqrt(30));let h=W.map(w=>dot(w.slice(0,5),a)/2),b=h.map(x=>x*x),u=b.map((x,i)=>g*x*D[i]),lag=solve(gram,G.map(q=>dot(q,u)));u=u.map((x,i)=>x-D[i]*sum(G.map((q,j)=>q[i]*lag[j])));let tree=-g*dot(b,u),masses=[];
for(let t of transitions){let scalar=sum(t.map(([i,j])=>(+[10,11].includes(i)+ +[10,11].includes(j))/2)),adj=sum(t.map(([i,j])=>(h[i]-h[j])**2))/6,med=sum(t.map(([i,j])=>(u[i]-u[j])**2))/6;masses.push(scalar+adj+med,scalar+adj+med)}
// Two Cartan eigenvalues for orthogonal fundamental pair, four zero; convention as previous mass Gram.
masses.push(1,5/3,0,0,0,0);let CW=3/(64*Math.PI**2)*sum(masses.map(v=>{let m=v*coupling**2;return m<1e-14?0:m*m*(Math.log(m/(mu*mu))-5/6)}));return {tree,CW,total:tree+CW,zero:masses.filter(v=>Math.abs(v)<1e-12).length,masses}}
let pats=[{name:"3+2",a:[2,2,2,-3,-3].map(x=>x/Math.sqrt(30))},{name:"4+1",a:[1,1,1,1,-4].map(x=>x/Math.sqrt(20))},{name:"2+1+2",a:[-.5,-.5,0,.5,.5]}],rows=[];
for(let coupling of [.2,.35,.5,.7,1])for(let mu of [.5,1,2]){let vals=pats.map(p=>({name:p.name,...evala(p.a,coupling,mu)})),v=vals.map(x=>({name:x.name,tree:x.tree,CW:x.CW,total:x.total,zero:x.zero}));rows.push({coupling,mu,values:v,preferred:v.reduce((a,b)=>a.total<b.total?a:b).name})}
let check=[];for(let l of [.01,.1,.5,1,2,4,10,100]){let d1=1/(1+l),d2=1/(1+2*l);check.push({l,c:3-2*d1-d2+(1-2*d1+d2)**2/(3+2*d1+d2)})}
return {rows,angularFormula:check,gaugeMassConvention:"kinematic Gram chosen as prior report, scalar pair root factor 1/2 and adjoint/mediator trace /6; not canonical full Lagrangian matching",scope:"Landau-gauge vector CW contribution in chosen units, fixed pair and adjoint norm, no scalar/fermion/ghost completion or RG improvement. Pure 650 Gaussian determinant at fixed x,y independent of A (mass operator projected anticommutator); not full vacuum quantum correction."}
}
console.log(JSON.stringify(run(C),null,2));
