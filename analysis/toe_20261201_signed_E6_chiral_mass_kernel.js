const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((v,i)=>v*b[i])),ok=(v,m)=>{if(!v)throw Error(m)},W=C.weights,key=a=>a.join(","),H=I(27).map(()=>I(27).map(()=>I(27).map(()=>0)));
for(let {t,sign} of C.triples)for(let k of t){let [i,j]=t.filter(i=>i!==k);H[k][i][j]=H[k][j][i]=sign}
let labels=W.map(w=>[(w[0]-w[1])/2,(w[1]-w[2])/2,(w[3]-w[4])/2,-dot(w,[2,2,2,-3,-3,0,0,0])/2]),groups=new Map;for(let i=0;i<27;i++){let k=key(labels[i]);if(!groups.has(k))groups.set(k,[]);groups.get(k).push(i)}
let rows=[];for(let [a,b] of [[1,0],[0,1],[1,1],[.3,.7],[-.5,.5]]){let n=Math.hypot(a,b);a/=n;b/=n;let M=H[10].map((r,i)=>r.map((v,j)=>a*v+b*H[11][i][j]));for(let i=0;i<27;i++)for(let j=0;j<27;j++)if(Math.abs(M[i][j])>1e-12)ok(labels[i].every((v,k)=>v+labels[j][k]===0),"SM invariant mass");let K=M.map(r=>M.map(s=>dot(r,s))),trace=sum(K.map((r,i)=>r[i])),projErr=Math.max(...K.flatMap((r,i)=>r.map((v,j)=>Math.abs(dot(r,K[j])-v))));ok(Math.abs(trace-10)<1e-10&&projErr<1e-10,"rank10 mass");
let massless=[];for(let [k,v] of groups){let r=v.length-sum(v.map(i=>K[i][i]));ok(Math.abs(r-Math.round(r))<1e-10,"integer weight multiplicity");if(r>1e-8)massless.push({label:k.split(",").map(Number),multiplicity:Math.round(r)})}let yHist={};for(let {label,multiplicity} of massless){let y=label[3];yHist[y]=(yHist[y]||0)+multiplicity}
let trY=sum(massless.map(x=>x.multiplicity*x.label[3])),trY3=sum(massless.map(x=>x.multiplicity*x.label[3]**3));ok(trY===0&&trY3===0,"anomaly trace");rows.push({a,b,rank:trace,massSquaredProjectorResidual:projErr,massless:yHist,masslessWeights:massless,traceY:trY,traceY3:trY3})}
return {rows,scope:"single 27 Weyl generation, Yukawa mass from a normalized combination of two SM singlet 27 VEVs, color/weak Cartan and hypercharge sign chosen Y6=-w.Y/2. Ten nonzero equal singular values in units yv, 17 massless states including 15 SM chiral states plus 2 neutral singlets; no electroweak masses, lattice chiral regulator or flavor fit"}
}
console.log(JSON.stringify(run(C),null,2));
