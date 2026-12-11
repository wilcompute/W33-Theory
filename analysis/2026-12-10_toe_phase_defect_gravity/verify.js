const fs=require('fs'),path=require('path');
const paths=["analysis/2026-12-10_toe_intrinsic_interactions/eleven_linear_stabilizer.js","analysis/2026-12-10_toe_orientation_quantum/geometry_results.json","analysis/2026-12-10_symmetry_selected_topological_dynamics/witt_boundary_results.json"];
function verify(d){
const ts=JSON.parse(d[0].split("const t=")[1].split(",g=")[0]),gs=JSON.parse(d[1]).cohomology_symmetry,W=JSON.parse(d[2]).rankFourBoundaryPairs,R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},par=x=>{let z=0;while(x){x&=x-1n;z^=1}return z},hist=(a,k,v=1)=>a[k]=(a[k]||0)+v,bit=(x,i)=>Number(x>>BigInt(i)&1n);
function phase(label){
let t=ts.find(x=>x.label===label).cup,n=t.dimension,T=t.encodedTensor.map(x=>BigInt("0x"+x)),e=R(n).map(i=>1n<<BigInt(i)),G=label==="tomo"?[e.map((x,i)=>i===0?e[1]:i===1?e[0]:x),e.map((x,i)=>e[(i+1)%n]),e.map((x,i)=>i===0?x^e[1]:x)]:gs.find(x=>x.label===label).generators.map(g=>g.map(x=>BigInt("0x"+x)));
let pairs=R(n).flatMap(j=>R(j).map(i=>[i,j])),mon=R(n).map(i=>[i,i]).concat(pairs),q=x=>{let z=0;for(let [i,j] of pairs)if(bit(x,i)&&bit(x,j))z^=par(T[i*n+j]&x&~((e[j]<<1n)-1n));return z},ev=x=>mon.reduce((s,[i,j],k)=>bit(x,i)&&bit(x,j)?s|(1n<<BigInt(k)):s,0n),P=new Map(),bad=0,checks=0,eqs=0;
for(let g of G){let supp=g.map(x=>R(n).filter(i=>bit(x,i)));for(let [i,j] of pairs){let v=0n;for(let a of supp[i])for(let b of supp[j])v^=T[a*n+b];for(let k of R(i)){ck(par(v&g[k])===bit(T[i*n+j],k),"basis alignment "+label);checks++}}
for(let [i,j] of mon){let x=e[i]^(i===j?0n:e[j]),y=g[i]^(i===j?0n:g[j]),v=ev(x)^ev(y),b=q(x)^q(y);eqs++;while(v){let k=v.toString(2).length-1;if(P.has(k)){let [w,c]=P.get(k);v^=w;b^=c}else{P.set(k,[v,b]);break}}if(!v&&b)bad++}}
function solve(seed,inhom){let z=seed;for(let k=0;k<mon.length;k++)if(P.has(k)){let [v,b]=P.get(k);if(par(v&z)^(inhom?b:0))z|=1n<<BigInt(k)}return z}
let sol=bad?0n:solve(0n,true),ker=R(mon.length).filter(i=>!P.has(i)).map(i=>solve(1n<<BigInt(i),false));
for(let [v,b] of P.values()){if(!bad)ck(par(v&sol)===b,"particular");for(let z of ker)ck(!par(v&z),"kernel")}
let sample=[];if(!bad){let qq=x=>q(x)^par(ev(x)&sol);let seed=17n;for(let k=0;k<64;k++){seed=(6364136223846793005n*seed+1n)&((1n<<BigInt(n))-1n);for(let g of G){let y=g.reduce((s,x,i)=>bit(seed,i)?s^x:s,0n);ck(qq(seed)===qq(y),"phase verification")}sample.push(qq(seed))}}
return {label,n,unknowns:mon.length,equations:eqs,cubicChecks:checks,rank:P.size,nullity:mon.length-P.size,inconsistent:bad>0,contradictions:bad,solutionHex:bad?null:sol.toString(16),kernelHex:ker.map(x=>x.toString(16)),coefficientOrdering:"linear i, then pairs j=0..n-1 i<j",sampleOnes:sample.reduce((a,b)=>a+b,0)};
}
let selection=["tomo","11","57"].map(phase);
const T=ts.find(x=>x.label==="11").cup.encodedTensor.map(x=>BigInt("0x"+x)),bil=(x,y)=>{let z=0n;for(let i of R(10))if(x>>i&1)for(let j of R(10))if(y>>j&1)z^=T[i*10+j];return z};
let defect={},characterCensus={},pairs=0,A=R(77).map(()=>Array(77).fill(0));for(let i of R(W.length))for(let j of R(i)){let U=W[i][1],V=W[j][1],I=U.filter(x=>V.includes(x)),uv=new Set(U.flatMap(a=>V.map(b=>a^b))),nc=1024/uv.size;ck(nc===I.length,"cosets");if(I.length===1){A[i][j]=A[j][i]=1;hist(defect,"disjoint:1x32");pairs++;continue}ck(I.length===4,"intersection");let w=bil(I[1],I[2]);ck([...uv].every(x=>!par(w&BigInt(x))),"descends");let seen=new Set(),cnt=[0,0];for(let x of R(1024))if(!seen.has(x)){for(let y of uv)seen.add(x^y);cnt[par(w&BigInt(x))]++}hist(characterCensus,cnt.join(","));ck(cnt[0]===2&&cnt[1]===2,"balanced slant");hist(defect,"intersect:8x8+2x16");ck(8*64+2*256===1024,"FP norm");pairs++}
for(let i of R(77))for(let j of R(77))ck(A[i].reduce((s,v,k)=>s+v*A[k][j],0)===(i===j?16:A[i][j]?0:4),"SRG");
let boundaries={pairs,defect,characterCensus,stabilizerBoundaryStateGram:{eigenvalues:{"9":1,"11/16":55,"23/16":21},overlapDisjoint:"1/32",overlapIntersect:"1/8",optimalEqualPriorDiscrimination:((3+55*Math.sqrt(11/16)+21*Math.sqrt(23/16))/77)**2}};
let M=64,den=81*M**4,mn=Infinity,minAt=null;for(let a=-M;a<=M;a++)for(let b=-M;b<=M;b++)for(let c=-M;c<=M;c++){let x=(M*M-a*a)*(a+4*b+4*c)**2+(M*M-b*b)*(b+4*a+4*c)**2+(M*M-c*c)*(c+4*a+4*b)**2+9*(-3*M*M+2*(a*b+a*c+b*c))**2;ck(Number.isSafeInteger(x),"safe rational");if(x<mn){mn=x;minAt=[a,b,c]}}
let num=mn*3*M-38*den,den2=den*3*M;ck(Number.isSafeInteger(num)&&Number.isSafeInteger(den2)&&num>0,"rational gap");let g0=Math.sqrt(num/den2),eps=.025,gaugeGap=g0-7*eps,B=8;ck(gaugeGap>0,"gap");let ratio=1-(gaugeGap/B)**2;
const gauge={M,gridPoints:(2*M+1)**3,gridMinimumSquaredNumerator:mn,gridMinimumSquaredDenominator:den,minAt,gradientBound:"76/9 per cosine",meshSquaredError:38/(3*M),certifiedFreeGapSquaredNumerator:num,certifiedFreeGapSquaredDenominator:den2,certifiedFreeGap:g0,linkEpsilon:eps,perturbationNormUpper:7*eps,certifiedGaugeGap:gaugeGap,upperNorm:B,binomialRatio:ratio,maxLinkEpsilon:g0/7};
function f(s){let z=0,e=0,M=4096;for(let i of R(M)){let L=2-2*Math.cos(2*Math.PI*i/M),v=Math.exp(-s*L);z+=v;e+=L*v}return {log:Math.log(z/M),slope:-e/z}}
let dimension=[];for(let s of [.1,1,10,100]){let a=R(12).map(i=>{let k=i+1,v=f(s/k);return {d:k,logReturn:k*v.log,dimension:-2*s*v.slope,derivative:v.log-s/k*v.slope}});ck(a.every((v,i)=>v.derivative<=1e-12&&(!i||v.logReturn<a[i-1].logReturn)),"dimension monotonic");dimension.push({s,values:a})}
const spec=[[16,330],[24,616],[32,77]];
function integrate(a,p,steps){let lo=Math.log(a),hi=Math.log(8),h=(hi-lo)/steps,s=0;for(let i=0;i<=steps;i++){let x=Math.exp(lo+i*h),y=spec.reduce((z,[l,m])=>z+m*Math.exp(-l*x),0)*x**(1-p);s+=(i===0||i===steps?1:i%2?4:2)*y}return s*h/3}
let gravity=[];for(let L of [2,4,8,16,32,64]){let a=1/L**2,I=[3,2,1].map(p=>integrate(a,p,16384)),J=[3,2,1].map(p=>integrate(a,p,32768));ck(I.every((x,i)=>Math.abs(x-J[i])<1e-8*Math.max(1,J[i])),"quadrature convergence");gravity.push({cutoff:L,I0:J[0],I1:J[1],I2:J[2],EHMinimal:-J[1]/(192*Math.PI**2),EHConformal:0,EHXiOneThird:J[1]/(192*Math.PI**2),cosmological:-J[0]/(32*Math.PI**2),RiemannSquared:-J[2]/(5760*Math.PI**2)})}
let logdet=spec.reduce((s,[l,m])=>s+m*Math.log(l),0);
return {selection,boundaries,gauge,dimension,gravity,logdet};
}
const root=path.resolve(__dirname,'../..');
console.log(JSON.stringify(verify(paths.map(p=>fs.readFileSync(path.join(root,p),'utf8'))),null,2));
