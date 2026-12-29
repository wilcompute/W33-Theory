
function run() {
const assert=(b,msg)=>{if(!b)throw Error(msg)}, pc=n=>{let c=0;while(n){c+=n&1;n>>=1}return c}, mask=s=>s.reduce((m,a)=>m|(1<<a),0), bits=(m)=>Array.from({length:7},(_,j)=>j).filter(j=>m>>j&1);
const A=Array.from({length:7},(_,i)=>mask([i,(i+1)%7,(i+3)%7]));
const B=Array.from({length:7},(_,i)=>mask([i,(i+2)%7,(i+3)%7]));
const F=A.concat(B);
assert(new Set(F).size===14,"distinct faces");
for(let i=0;i<7;i++)for(let j=i+1;j<7;j++){let e=(1<<i)|(1<<j);assert(A.filter(f=>(f&e)===e).length===1,"A incidence");assert(B.filter(f=>(f&e)===e).length===1,"B incidence");}
let edgeOrientation={};for(let i=0;i<7;i++)for(let face of [[i,(i+1)%7,(i+3)%7],[i,(i+3)%7,(i+2)%7]])for(let j=0;j<3;j++){let a=face[j],b=face[(j+1)%3],k=[Math.min(a,b),Math.max(a,b)].join(",");edgeOrientation[k]=(edgeOrientation[k]??0)+(a<b?1:-1);}
assert(Object.keys(edgeOrientation).length===21 && Object.values(edgeOrientation).every(x=>x===0),"orientable faces");
for(let v=0;v<7;v++){const adj=Array.from({length:7},()=>[]);for(const f of F.filter(f=>f>>v&1)){let [a,b]=bits(f^(1<<v));adj[a].push(b);adj[b].push(a)}let u=(v+1)%7,seen=new Set([u]),prev=u,u2=adj[u][0];while(!seen.has(u2)){seen.add(u2);let temp=adj[u2].find(w=>w!==u);u=u2;u2=temp}assert(seen.size===6&&u2===prev,"hex vertex link")}
const E2=m=>((7-2*pc(m))**2-7)/2, ES=(m,L)=>L.reduce((z,f)=>z+(-1)**pc(m&(127^f)),0), E=(m,J,K,dual=true)=> -J*E2(m)+K*(dual?(ES(m,A)+ES(m,B))/2:ES(m,A));
let syndromeCensus={};
for(let faces of [A,B]){let S=faces.map(f=>127^f);let C=[0,...S],cc=0,zero=0;for(let x of C)for(let y of C){assert(C.includes(x^y),"simplex closure");cc++}
for(let m=0;m<128;m++){let s=mask(S.map((f,i)=>pc(m&f)%2?i:-1).filter(i=>i>=0));assert(pc(s)===0||pc(s)===4,"simplex character");assert(ES(m,faces)===(s===0?7:-1),"syndrome energy");if(s===0)zero++}
assert(zero===16,"Hamming size");const syndromes=Array.from({length:7},(_,j)=>mask(S.map((f,i)=> (f>>j&1)?i:-1).filter(i=>i>=0)));
assert(new Set(syndromes).size===7,"different centers");
for(let s of syndromes)for(let err of [0,...Array.from({length:7},(_,i)=>1<<i)]){let w=s^err,nearest=[0,...syndromes].filter(t=>pc(t^w)<=1);assert(nearest.length===1&&nearest[0]===s,"parity readout");}
syndromeCensus[faces===A?"A":"B"]={closureChecks:cc,zeroSyndromes:zero,centres:syndromes,readoutChecks:56}}
function permMask(m,a,b){let z=0;for(let j=0;j<7;j++)if(m>>j&1)z|=1<<((a*j+b)%7);return z}
let aff=0;for(let a=1;a<7;a++)for(let b=0;b<7;b++){assert(F.every(m=>F.includes(permMask(m,a,b))),"affine face preservation");for(let m=0;m<128;m++)assert(E(m,1,2)===E(permMask(m,a,b),1,2),"affine energy");aff++}
let spectra=[], gsCheck=0;
for(const J of [.5,1,2])for(const frac of [1.51,2,4,9])for(const dual of [false,true]){
let K=J*frac, vals=Array.from({length:128},(_,m)=>E(m,J,K,dual)), min=Math.min(...vals),g=vals.map((v,m)=>[v,m]).filter(([v])=>Math.abs(v-min)<1e-8).map(x=>x[1]),gap=Math.min(...vals.filter(v=>v-min>1e-8))-min;
assert(g.length===14&&g.every(m=>pc(m)===1||pc(m)===6),"ground census");
assert(Math.abs(gap-Math.min(8*K-12*J,8*J))<1e-8,"gap");
for(let m of g){let s=bits(pc(m)===1?m:127^m)[0];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)assert((-1)**pc(m&((1<<i)|(1<<j)))===(i===s||j===s?-1:1),"edge sign");gsCheck+=21}
spectra.push({J,K,dual,gap,groundSize:g.length});}
for(const dual of [false,true]){
let vals=Array.from({length:128},(_,m)=>E(m,1,1.49,dual));assert(vals[0]===Math.min(...vals)&&vals[127]===vals[0],"below threshold ferro");
vals=Array.from({length:128},(_,m)=>E(m,1,1.5,dual));assert(vals.filter(v=>v===Math.min(...vals)).length===16,"critical coexistence");}
function perms(a){if(a.length===0)return [[]];return a.flatMap(x=>perms(a.filter(y=>y!==x)).map(z=>[x,...z]));}
let tunneling={};for(const dual of [false,true]){let hist={},coefs=[];
for(let c=0;c<7;c++)for(let d=0;d<7;d++)if(c!==d){
 let cnt=[0,0,0,0],sum=0;for(let seq of perms(Array.from({length:7},(_,i)=>i).filter(i=>i!==c&&i!==d))){let m=1<<c,p=1,k=0;for(let i=0;i<4;i++){m^=1<<seq[i];let delta=E(m,1,2,dual)-E(1<<c,1,2,dual);p*=delta;if(i===1||i===2){if(delta>12)k|=1<<(i-1)}}sum+=1/p;cnt[k]++;}let key=cnt.join(",");hist[key]=(hist[key]??0)+1;coefs.push(sum);}
assert(coefs.every(v=>Math.abs(v-(dual?29/3200:9/896))<1e-12),"5-flip exact coefficient");
tunneling[dual?"both":"single"]={pathCounts:hist,coefficient:coefs[0],paths:42*120}}
function jacobi(A){let n=A.length,Z=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?1:0));
for(let sweep=0;sweep<70;sweep++){let max=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let b=A[i][j];max=Math.max(max,Math.abs(b));if(Math.abs(b)<3e-15)continue;let t=(A[j][j]-A[i][i])/(2*b);t=Math.sign(t||1)/(Math.abs(t)+Math.sqrt(1+t*t));let c=1/Math.sqrt(1+t*t),s=t*c;A[i][i]-=t*b;A[j][j]+=t*b;A[i][j]=A[j][i]=0;
for(let k=0;k<n;k++)if(k!==i&&k!==j){let x=A[k][i],y=A[k][j];A[k][i]=A[i][k]=c*x-s*y;A[k][j]=A[j][k]=s*x+c*y}
for(let k=0;k<n;k++){let x=Z[k][i],y=Z[k][j];Z[k][i]=c*x-s*y;Z[k][j]=s*x+c*y}}
if(max<1e-12)break;if(sweep===69)throw Error("Jacobi failed");}
return {vals:A.map((r,i)=>[r[i],i]).sort((a,b)=>a[0]-b[0]),Z};}
function sector(h,p,dual){return Array.from({length:64},(_,i)=>{let r=Array(64).fill(0);r[i]=E(i,1,2,dual);for(let j=0;j<6;j++)r[i^(1<<j)]=-h;r[i^63]=-h*p;return r})}
let quantum=[];for(let dual of [false,true])for(let h of [.03,.05,.08,.12,.2,.4]){let plus=jacobi(sector(h,1,dual)),minus=jacobi(sector(h,-1,dual));let ground=plus.vals[0][0],odd=minus.vals[0][0],exc=plus.vals[1][0],v=plus.vals[0][1];let vec=plus.Z.map(r=>r[v]);let residual=Math.max(...sector(h,1,dual).map((r,i)=>Math.abs(r.reduce((s,x,j)=>s+x*vec[j],0)-ground*vec[i])));
assert(residual<1e-10,"eigenpair residual");
let prob=vec.reduce((s,x,m)=>s+([1,6].includes(pc(m))?x*x:0),0);
let pair=vec.reduce((s,x,m)=>s+x*x*E2(m)/21,0),ratio=(odd-ground)/(12*(dual?29/3200:9/896)*h**5), ratio2=(exc-ground)/(7*(1/4+1/8)*h*h);
quantum.push({dual,h,ground,polarityGap:odd-ground,polarityPerturbationRatio:ratio,centreGap:exc-ground,centrePerturbationRatio:ratio2,groundCentreProbability:prob,unconditionalEdgeSign:pair,maxResidual:residual});}
for(let q of quantum.filter(q=>q.h===.03)){assert(Math.abs(q.polarityPerturbationRatio-1)<.01,"5th order gap limit");assert(Math.abs(q.centrePerturbationRatio-1)<.01,"2nd order gap limit")}
let rays=0;for(let c=0;c<7;c++)for(let k=1;k<50;k++){let p=Array.from({length:7},(_,i)=>Math.sin((i+1)*(k+2))),mean=p.reduce((a,b)=>a+b,0)/7;p=p.map(a=>a-mean);let en=0;for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)en+=(i===c||j===c?-1:1)*(p[i]-p[j])**2;let e=5*p.reduce((s,x)=>s+x*x,0)-14*p[c]*p[c];assert(Math.abs(e-en)<1e-10,"signed kinetic");rays++}
function centerEnergy(x,tau=1){let a=-7*x,b=14*x/3-5*tau;return (a+b-Math.sqrt((a-b)**2+24*tau*tau))/2+6*tau;}
assert(Math.abs(centerEnergy(9/14))<1e-12,"crossover");
let crossover=[0,.00001,.01,.2,9/14,1,3].map(x=>({x,energy:centerEnergy(x),conditionedNegative:-7*x,averageQuadratic:3*x}));
for(let x of [1e-6,1e-5,1e-4])assert(Math.abs(centerEnergy(x)/x-3)<.02,"small positive stiffness");
let gadgets=0;for(let Delta of [.5,1,2])for(let h of [.1,1,3])for(let P of [-1,1])for(let Q of [-1,1]){let E=-Math.sqrt(Delta*Delta+h*h*(P-Q)**2),Ka=(Math.sqrt(Delta*Delta+4*h*h)-Delta)/2,C=-(Delta+Math.sqrt(Delta*Delta+4*h*h))/2;assert(Math.abs(E-C-Ka*P*Q)<1e-12,"aux ground energy");gadgets++}
let ququartChecks=0;for(let m=0;m<16;m++){let truth=Array.from({length:4},(_,j)=>(m>>j&1)?-1:1);let k=.4,lambda=1,good=k*truth.reduce((a,b)=>a*b,1), spectrum=[];
for(let u=0;u<16;u++){let a=Array.from({length:4},(_,j)=>(u>>j&1)?-1:1);let v=lambda*truth.filter((x,i)=>x!==a[i]).length+k*a.reduce((s,t)=>s*t,1);spectrum.push(v);ququartChecks++}
assert(Math.abs(spectrum[m]-good)<1e-12&&spectrum.every((v,u)=>u===m||v>=good+lambda-2*k-1e-12),"ququart penalty");}
let jointChecks=0,rho=Array.from({length:7},()=>Array(7).fill(0));for(let m=0;m<128;m++){let s=Array.from({length:7},(_,i)=>(m>>i&1)?-1:1),Q=s.reduce((a,b)=>a+b,0),p=s.filter(a=>a===1).length,q=7-p;let L=Array.from({length:7},(_,i)=>Array.from({length:7},(_,j)=>(i===j?Q*s[i]:0)-s[i]*s[j]));let eig=jacobi(L).vals.map(x=>x[0]);let pred=(p&&q)?[-7,0,...Array(p-1).fill(Q),...Array(q-1).fill(-Q)]:[0,...Array(6).fill(7)];pred.sort((a,b)=>a-b);assert(eig.every((v,i)=>Math.abs(v-pred[i])<1e-10),"full sign Laplacian eig");jointChecks++;}
for(let c=0;c<7;c++){let v=Array.from({length:7},(_,i)=>(i===c?6:-1)/Math.sqrt(42));for(let i=0;i<7;i++)for(let j=0;j<7;j++)rho[i][j]+=v[i]*v[j]/7}
assert(rho.every((r,i)=>r.every((x,j)=>Math.abs(x-((i===j?1:0)-1/7)/6)<1e-12)),"trace center projection");
return {jointFlag:{signLaplacianSpectra:jointChecks,unconditionalFlagEntropy:Math.log(6),conditionalCentralPopulation:6/7,conditionalSatellitePopulation:1/42},faces:{A,B,V:7,E:21,F:14,chi:0,affineMaps:aff,energyChecks:aff*128},syndromeCensus,spectra,groundSignChecks:gsCheck,tunneling,quantum,kineticRays:rays,crossover,gadgets,ququartChecks};
}
console.log(JSON.stringify(run(),null,2));


