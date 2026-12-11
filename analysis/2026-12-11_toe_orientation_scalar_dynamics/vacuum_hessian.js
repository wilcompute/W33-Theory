const fs=require('fs'),path=require('path');
const source="analysis/2026-12-10_toe_hidden_graph_recoupling/mass_dimension_results.json";
function verify(d){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},terms=JSON.parse(d).massMatch.cubicTerms,w=[[1,0],[0,1],[-1,-1]],weights=R(27).map(x=>{let a=Math.floor(x/9),i=Math.floor(x%9/3),j=x%3,v=Array(6).fill(0);for(let k of R(2)){v[2*a+k]+=w[i][k];v[2*((a+1)%3)+k]-=w[j][k]}return v}),groups=new Map();
for(let i of R(27))for(let j of R(27)){let key=weights[i].map((x,k)=>x-weights[j][k]).join();if(!groups.has(key))groups.set(key,[]);groups.get(key).push([i,j])}
function kernel(A,n){let P=new Map();for(let a of A){let x=a.slice();for(let k of R(n))if(Math.abs(x[k])>1e-9){if(P.has(k)){let v=P.get(k),c=x[k];for(let i=k;i<n;i++)x[i]-=c*v[i]}else{let c=x[k];for(let i=k;i<n;i++)x[i]/=c;P.set(k,x);break}}}return R(n).filter(i=>!P.has(i)).map(j=>{let x=Array(n).fill(0);x[j]=1;for(let k of R(n).reverse())if(P.has(k))x[k]=-P.get(k).reduce((s,v,i)=>s+(i>k?v*x[i]:0),0);return x})}
let gens=[],roots=0;for(let [key,pairs] of groups){let eq=new Map();for(let [l,[i,j]] of pairs.entries())for(let t of terms)if(t.idx.includes(i)){let a=t.idx.map(x=>x===i?j:x).sort((a,b)=>a-b).join();if(!eq.has(a))eq.set(a,Array(pairs.length).fill(0));eq.get(a)[l]+=t.s}let K=kernel([...eq.values()],pairs.length);for(let v of K){let a=R(27).map(()=>Array(27).fill(0));pairs.forEach(([i,j],k)=>a[i][j]=v[k]);ck([...eq.values()].every(r=>Math.abs(r.reduce((s,x,i)=>s+x*v[i],0))<1e-8),"invariance");gens.push({key,a});if(key!=="0,0,0,0,0,0")roots++}}
ck(gens.length===78&&roots===72,"E6 dimensions");const flat=a=>a.flat(),dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0),norm=x=>Math.sqrt(dot(x,x)),trans=a=>R(27).map(i=>R(27).map(j=>a[j][i])),add=(a,b,c=1)=>a.map((r,i)=>r.map((v,j)=>v+c*b[i][j])),act=(a,v)=>a.map(r=>dot(r,v));
let herm=[];for(let {key,a} of gens){if(key==="0,0,0,0,0,0"){let x=flat(a);for(let t of herm){let c=dot(x,flat(t.a));x=x.map((v,i)=>v-c*flat(t.a)[i])}let n=norm(x);herm.push({a:R(27).map(i=>x.slice(i*27,i*27+27).map(v=>v/n)),im:false})}else if(key.split(",").map(Number).find(x=>x)>0){let b=trans(a);for(let im of [false,true]){let M=add(a,b,im?-1:1),n=norm(flat(M));herm.push({a:M.map(r=>r.map(v=>v/n)),im})}}}
ck(herm.length===78,"compact basis");
let res=[];function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
function rankInt(A){let P=new Map();for(let row of A){let v=row.map(BigInt);for(let k of R(v.length))if(v[k]){if(P.has(k)){let p=P.get(k),a=v[k],b=p[k];v=v.map((x,i)=>b*x-a*p[i]);let g=v.reduce(gcd,0n);if(g)v=v.map(x=>x/g)}else{P.set(k,v);break}}}return P.size}
for(let k of [1,2,3]){let v=R(27).map(i=>i%4===0&&i/4<k?1:0),images=herm.map(t=>act(t.a,v)),left=herm.map(t=>act(trans(t.a),v)),mu=herm.map((t,i)=>t.im?0:dot(v,images[i])),moment=R(27).map(i=>R(27).map(j=>herm.reduce((s,t,l)=>s+mu[l]*t.a[i][j],0))),S=dot(v,act(moment,v))/k;
let H=R(55).map(()=>Array(55).fill(0));
for(let i of R(27))for(let j of R(27)){H[i][j]=-herm.reduce((s,t,l)=>s+(t.im?-1:1)*left[l][i]*left[l][j],0);H[i+27][j+27]=-herm.reduce((s,t,l)=>s+(t.im?-1:1)*images[l][i]*images[l][j],0);H[i+27][j]=H[j][i+27]=(i===j?S:0)-moment[i][j]-herm.reduce((s,t,l)=>s+(t.im?-1:1)*images[l][i]*left[l][j],0)}
for(let i of R(27))H[i][54]=H[54][i]=H[i+27][54]=H[54][i+27]=v[i];
let scale=36,A=H.map(r=>r.map(x=>Math.round(x*scale)));ck(H.every((r,i)=>r.every((x,j)=>Math.abs(x*scale-A[i][j])<1e-8)),"rational reconstruction");let rank=rankInt(A),broken=[33,42,26][k-1];res.push({k,S,rankEffectiveHessian:rank,nullity:55-rank,gaugeGoldstone:broken,physicalChiralFlatDirections:55-rank-broken,fullHessianRank:78+rank,scale,integerHessian:A});}
return res;
}
console.log(JSON.stringify(verify(fs.readFileSync(path.join(__dirname,'../..',source),'utf8')),null,2));
