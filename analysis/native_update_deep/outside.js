function outside(){
 const ok=(x,s)=>{if(!x)throw Error(s)},gcd=(a,b)=>b?gcd(b,a%b):a;
 // Refinement of orthogonal outcome records with squared norm kept fixed.
 let born=[];for(let gamma of [.5,1,1.5,2,3,4])for(let r of [1,2,4,16]){let w=r**(1-gamma/2),p=w/(1+w);born.push({gamma,refinements:r,aliceMarginal:p,change:p-.5})}
 ok(born.filter(x=>x.gamma===2).every(x=>x.change===0),"Born");
 // Compare causal chain clock with total count on diamond; rank permutations exact boost invariance.
 let seed=98317,rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 function lis(a){let t=[];for(let x of a){let l=0,r=t.length;while(l<r){let m=(l+r)>>1;if(t[m]<x)l=m+1;else r=m}t[l]=x}return t.length}
 let causal=[];for(let n of [16,64,256,1024,4096]){let vals=[],ordering=[];for(let rep=0;rep<256;rep++){let p=Array.from({length:n},(_,i)=>i);for(let j=n-1;j>0;j--){let k=Math.floor(rand()*(j+1));[p[j],p[k]]=[p[k],p[j]]}vals.push(lis(p));
 if(rep<8){let pairs=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs+=+(p[i]<p[j]);ordering.push(pairs/(n*(n-1)/2))}
 }let mean=vals.reduce((a,b)=>a+b,0)/vals.length,sd=Math.sqrt(vals.reduce((s,x)=>s+(x-mean)**2,0)/vals.length);causal.push({N:n,samples:vals.length,mean,sd,meanOver2SqrtN:mean/(2*Math.sqrt(n)),orderingFraction:ordering.reduce((a,b)=>a+b,0)/ordering.length})}
 let points=Array.from({length:200},()=>[rand(),rand()]);let comparisons=0;for(let i=0;i<200;i++)for(let j=i+1;j<200;j++){let [u,v]=points[i],[x,y]=points[j],a=u<x&&v<y;for(let r of [.125,.5,2,8,64]){ok(a===(r*u<r*x&&v/r<y/r),"boost");comparisons++}}
 let small={};function perm(a,i){if(i===a.length){let l=lis(a);small[l]=(small[l]||0)+1;return}for(let j=i;j<a.length;j++){[a[i],a[j]]=[a[j],a[i]];perm(a,i+1);[a[i],a[j]]=[a[j],a[i]]}}perm(Array.from({length:8},(_,i)=>i),0);ok(Object.values(small).reduce((a,b)=>a+b,0)===40320,"small");
 // Random action increment model. Exact nested covariance; binomial exact joint sign reversal.
 const binomDist=n=>{let p=2**(-n),a=[];for(let k=0;k<=n;k++){a.push([2*k-n,p]);p*= (n-k)/(k+1)}return a};
 let action=[];for(let N of [16,64,256])for(let ratio of [2,4,8]){let M=N*ratio;if(M-N>1023)continue;let D=binomDist(N),E=binomDist(M-N),mass=0,opposite=0,zero=0,xy=0,x2=0,y2=0;for(let [s,p] of D)for(let [t,q] of E){let w=p*q,x=s/N,y=(s+t)/M;mass+=w;opposite+=w*+(x*y<0);zero+=w*+(x*y===0);xy+=w*x*y;x2+=w*x*x;y2+=w*y*y}ok(Math.abs(mass-1)<1e-10&&Math.abs(xy-1/M)<1e-10,"covariance");action.push({N,M,varianceN:x2,varianceM:y2,covariance:xy,correlation:xy/Math.sqrt(x2*y2),oppositeSign:opposite,zeroEither:zero})}
 // Poisson event-number characteristic function, normalized random phase.
 let phase=[];for(let N of [10,100,1000,10000,1e6]){let theta=1/Math.sqrt(N),magnitude=Math.exp(-2*N*Math.sin(theta/2)**2);phase.push({N,theta,magnitude,limit:Math.exp(-.5)})}
 return {born,causal:{samples:causal,boostOrderTests:comparisons,exactN8:small},randomAction:{nested:action,poissonPhase:phase}};
}
console.log(JSON.stringify(outside(),null,2));
