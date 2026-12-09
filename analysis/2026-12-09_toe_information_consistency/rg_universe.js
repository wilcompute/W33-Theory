function rg(){
const ck=(x,m)=>{if(!x)throw Error(m)},beta=g=>g*(1-g),map=(g,a)=>g/(1+a*g),der=(g,a)=>1/(1+a*g)**2,flow=(g,t)=>g/(g+(1-g)*Math.exp(-t));let charts=[];
for(let a of [0,.5,1,3,9]){let gstar=map(1,a),h=1e-6,inv=y=>y/(1-a*y),b=y=>der(inv(y),a)*beta(inv(y)),slope=(b(gstar+h)-b(gstar-h))/(2*h);ck(Math.abs(slope+1)<1e-7,"critical slope");charts.push({a,fixedPoint:gstar,slope});}
let trajectories=[];for(let g of [.01,.1,.5,.9])for(let t of [0,1,3,8])trajectories.push({g,t,value:flow(g,t),sensitivity:Math.exp(-t)/(g+(1-g)*Math.exp(-t))**2});
const sets=[[-10,-4,-2,7,9],[-8,-7,1,5,9]],qed=[];for(let q of sets){let s=q.reduce((a,b)=>a+b*b,0),b=s/(3*Math.PI);for(let input of [.002,.004,.007])for(let L of [0,2,5,10]){let out=1/(1/input+b*L);qed.push({charges:q,sumQ2:s,alphaUV:input,logScaleRatio:L,alphaIR:out,sensitivity:(out/input)**2});}}
return {scheme:{charts,trajectories,scope:"illustrative beta; smooth invertible reparameterization changes fixed point coordinates but not slope"},abelian:{qed,formula:"one-loop massless Weyl QED beta(alpha)=(sum q_i^2)/(3pi)*alpha^2; alphaIR^-1=alphaUV^-1+b log(UV/IR)",scope:"massless illustrative spectrum; no empirical alpha or threshold matching, input coupling free"}};
}
function universe(){
const ck=(x,m)=>{if(!x)throw Error(m)},H=p=>p<=0||p>=1?0:-p*Math.log2(p)-(1-p)*Math.log2(1-p);
let n=8,records=[],perms=[];for(let t=0;t<=2*n;t++){let k=t<=n?t:2*n-t,mask=(1<<k)-1,a=0,b=1|(mask<<1),S=k?1:0;records.push({t,k,branchStrings:[a,b],systemEntropy:S,environmentEntropy:S,totalPureEntropy:0,recordMutualInformation:k?1:0,redundancy:k});if(t<2*n){let j=t<n?t:2*n-1-t;let P=Array.from({length:1<<(n+1)},(_,i)=>i&1?i^(1<<(j+1)):i);ck(new Set(P).size===P.length&&P.every((x,i)=>P[x]===i),"unitary permutation");perms.push(P);}}
let checks=0;for(let x=0;x<1<<(n+1);x++){let y=x;for(let P of perms)y=P[y];ck(x===y,"periodic");checks++;}
 // periodic clock shift conditioned on reversible step; uniform coherent history invariant
 let T=2*n,history=records.slice(0,T).map((r,t)=>r.branchStrings.map(x=>t*(1<<(n+1))+x)).flat(),histSet=new Set(history);
 for(let z of history){let t=z>> (n+1),x=z&((1<<(n+1))-1),y=((t+1)%T)*(1<<(n+1))+perms[t][x];ck(histSet.has(y),"history");}
 // Vacuum shift: transition probabilities for a qubit Hamiltonian independent of lambda I, Friedmann H² depends.
 let max=0;for(let v of [-10,-1,0,1,10])for(let t of [.1,1,3,5]){let a=Math.cos(t),b=Math.sin(t),phase=[Math.cos(v*t),Math.sin(v*t)],p=(b*phase[0])**2+(b*phase[1])**2;max=Math.max(max,Math.abs(p-b*b));}
 return {periodicRecords:{n,period:T,permutationChecks:checks,stationaryHistorySupport:history.length,rows:records},vacuumShift:{maxProbabilityResidual:max,exampleUnits:"8piG/3=1, spatially flat FRW, fixed bare Lambda=0, rho=1",shiftRows:[0,1,3,8].map(C=>({C,HubbleSquared:1+C,Hubble:Math.sqrt(1+C)})),scope:"ordinary isolated quantum channels insensitive to identity energy shift; gravitating vacuum shifts stress tensor, can be compensated by bare Lambda but needs physical selection"}};
}
console.log(JSON.stringify({rg:rg(),universe:universe()},null,2));
