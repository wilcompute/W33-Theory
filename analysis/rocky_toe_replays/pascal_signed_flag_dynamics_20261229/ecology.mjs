'use strict';
const A=(cond,msg)=>{if(!cond) throw new Error(msg)};
const bit=(x,i)=>(x>>i)&1;
const canon=(x,n)=>Math.min(x,x^((1<<n)-1));
function weights(g,n){return Array.from({length:n},(_,i)=>1+(bit(g,i)^bit(g,(i+1)%n)))}
function activityE(s,w,n){return w.reduce((e,v,i)=>e+v*(bit(s,i)^bit(s,(i+1)%n)),0)}
function activityReach(g,n,cap){let w=weights(g,n),M=1<<n,seen=new Uint8Array(M),q=[0];seen[0]=1;for(let k=0;k<q.length;k++)for(let i=0;i<n;i++){let v=q[k]^(1<<i);if(!seen[v]&&activityE(v,w,n)<=cap){seen[v]=1;q.push(v)}}return !!seen[M-1]}
function theory(g,n){let w=weights(g,n);return Math.min(...w)+Math.max(...w)}
function graph(g,n,cap,neutral=false){
 let w=weights(g,n);if(neutral)w=w.map(()=>1);const pow=Array.from({length:n},(_,i)=>3**i),M=3**n;
 let dig=Array.from({length:M},(_,k)=>pow.map(p=>Math.floor(k/p)%3));
 const energy=dig.map(d=>w.reduce((e,v,i)=>{let a=d[i],b=d[(i+1)%n];if(!a&&!b)return e;if(!a||!b)return e+v;return e+v*((((a-1)^(b-1))!== (bit(g,i)^bit(g,(i+1)%n)))?1:0)},0));
 let seen=new Int32Array(M).fill(-1),states=[0],adj=[],labels=[],costs=[];seen[0]=0;
 for(let k=0;k<states.length;k++){let s=states[k],d=dig[s],ar=[]; for(let i=0;i<n;i++){let targets=d[i]?[0]:[1,2];for(let a of targets){let v=s+(a-d[i])*pow[i];if(energy[v]>cap)continue;if(seen[v]<0){seen[v]=states.length;states.push(v)}ar.push(seen[v])}}adj.push(ar);costs.push(energy[s]);labels.push(d.every(x=>x)?canon(d.reduce((b,x,i)=>b+((x-1)<<i),0),n):-1);}
 for(let i=0;i<adj.length;i++)for(let j of adj[i]){A(adj[j].includes(i),'nonreciprocal edge');A(costs[i]+cap-costs[i]===costs[j]+cap-costs[j],'energy bookkeeping')}
 return {g,n,cap,adj,labels,costs,size:states.length,edges:adj.reduce((a,v)=>a+v.length,0)/2};
}
function kernel(G,T,threshold=0){
 const {adj,labels,costs,n}=G,L=adj.length, K=1<<(n-1),absorbing=labels.map((x,i)=>x>=0&&costs[i]<=threshold?x:-1),q=Math.max(...adj.map((v,i)=>v.length+(absorbing[i]>=0?1:0))),mu=q*T;
 if(q===0)return {capture:0,faithful:0,dist:Array(K).fill(0),residual:0};
 let p=new Float64Array(L+K),v=new Float64Array(L+K);p[0]=1;let a=new Float64Array(K);let poisson=Math.exp(-mu),psum=poisson,live=poisson,expectedReleased=0;
 for(let t=1;t<Math.ceil(mu+15*Math.sqrt(mu+1)+50);t++){
  v.fill(0);for(let i=0;i<L;i++){let out=p[i]/q;if(!out)continue;let y=absorbing[i];v[i]+=p[i]-out*(adj[i].length+(y>=0?1:0));for(let j of adj[i])v[j]+=out;if(y>=0)v[L+y]+=out;}
  for(let y=0;y<K;y++)v[L+y]+=p[L+y];[p,v]=[v,p];poisson*=mu/t;psum+=poisson;for(let y=0;y<K;y++)a[y]+=poisson*p[L+y];let total=0;for(let i=0;i<L;i++)total+=p[i];live+=poisson*total;
 }
 let capture=a.reduce((s,x)=>s+x,0),residual=Math.abs(live+capture-1);A(residual<1e-11,'kernel norm');return {capture,faithful:a[canon(G.g,n)],dist:Array.from(a),residual};
}
function coherent(G,T=12,dt=.025){const N=G.size;let re=new Float64Array(N),im=new Float64Array(N);re[0]=1;let peakGood=0,peakBad=0,maxNorm=0;let init=[re.slice(),im.slice()];function advance(h){let ar=re.slice(),ai=im.slice();for(let k=1;k<=14;k++){let br=new Float64Array(N),bi=new Float64Array(N);for(let j=0;j<N;j++)for(let l of G.adj[j]){br[j]+=ai[l]*h/k;bi[j]-=ar[l]*h/k}ar=br;ai=bi;for(let j=0;j<N;j++){re[j]+=ar[j];im[j]+=ai[j]}}}
 for(let t=0;t<T/dt;t++){advance(dt);let good=0,bad=0,norm=0;for(let i=0;i<N;i++){let p=re[i]**2+im[i]**2;norm+=p;if(G.labels[i]>=0){if(G.labels[i]===canon(G.g,G.n))good+=p;else bad+=p}}peakGood=Math.max(peakGood,good);peakBad=Math.max(peakBad,bad);maxNorm=Math.max(maxNorm,Math.abs(norm-1))}
 for(let t=0;t<T/dt;t++)advance(-dt);let inv=Math.sqrt(re.reduce((s,x,i)=>s+(x-init[0][i])**2+(im[i]-init[1][i])**2,0));A(maxNorm<1e-10&&inv<1e-10,'coherent residual');return {peakGood,peakBad,maxNorm,inv}}

function dataSyndrome(g){let r=0;for(let j=1;j<=4;j++)r|=(bit(g,j)^bit(g,j-1))<<(j-1);return r}
function checker(g){return bit(g,5)^bit(g,0)}
function pc(x){let k=0;while(x){k+=x&1;x>>=1;}return k}
function choose(n,k){let c=1;for(let i=1;i<=k;i++)c=c*(n+1-i)/i;return c}
function bin(n,p,k){return k>n?0:choose(n,k)*p**k*(1-p)**(n-k)}
// States memory,bath0,bath1,battery; swaps preserve bath0+bath1+bat.
function extract(state){const s=state; if(s===4)return 1;if(s===1)return 4;if(s===2)return 9;if(s===9)return 2;return s;}
function exEnergy(s){return bit(s,2)+bit(s,1)+bit(s,0)}
function main(){
 const n=6,K=32,eta=.82,T=12;
 let energyChecks=0;for(let s=0;s<16;s++){A(extract(extract(s))===s,'extract inverse');A(exEnergy(extract(s))===exEnergy(s),'extract energy');energyChecks+=2;}
 let resourceChecks=0;
 for(let g=0;g<K;g++)for(let h=0;h<32;h++)for(let live=0;live<16;live++){
  let c=0;for(let j=0;j<4;j++){let mem=bit(dataSyndrome(g)^dataSyndrome(h),j), bath=bit(live,j)?(j&1?2:4):0;let s=8*mem+bath,y=extract(s);c+=bit(y,0);A(exEnergy(s)===exEnergy(y),'packet energy');resourceChecks++}
  A(c===pc(live&(~(dataSyndrome(g)^dataSyndrome(h))&15)),'capacity law');resourceChecks++;
 }
 const table={};let maxResidual=0;for(let g=0;g<K;g++)for(let cap=2;cap<=4;cap++){let G=graph(g,n,cap);for(let th of [0,99]){let r=kernel(G,T,th);maxResidual=Math.max(maxResidual,r.residual);table[[g,cap,th].join(':')]=r;}}
 function capacity(g,h,kind){if(kind==='blind')return Array.from({length:5},(_,c)=>bin(4,eta,c));if(kind==='independent')return Array.from({length:5},(_,c)=>bin(4,eta/2,c));let m=4-pc(dataSyndrome(g)^dataSyndrome(h));return Array.from({length:5},(_,c)=>bin(m,eta,c))}
 function offspring(g,h,kind,policy){let p=capacity(g,h,kind),th=(policy==='strict'||policy==='native'&&checker(g))?0:99,dist=Array(K).fill(0),matrix=[];
  for(let cap=2;cap<=4;cap++){let r=table[[g,cap,th].join(':')];for(let i=0;i<K;i++)dist[i]+=p[cap]*r.dist[i];matrix.push(r.capture)}
  return {dist,cap:p,meanWork:p.reduce((s,x,i)=>s+x*i,0),birth:dist.reduce((s,x)=>s+x,0),faithful:dist[g],strictChild:dist.reduce((s,x,i)=>s+checker(i)*x,0),matchedChild:dist.reduce((s,x,i)=>s+(dataSyndrome(i)===dataSyndrome(h)?x:0),0),matrix}
 }
 const expected={};for(let g of [0,3,7,24,21,9,22,15,16,25,27,23])expected[g]={data:dataSyndrome(g),checker:checker(g),barrier:theory(g,n),h7:offspring(g,7,'correlated','native'),h9:offspring(g,9,'correlated','native')};
 function rng(seed){let x=seed>>>0;return ()=>{x=(x+0x6D2B79F5)>>>0;let z=x;z=Math.imul(z^(z>>>15),z|1);z^=z+Math.imul(z^(z>>>7),z|61);return ((z^(z>>>14))>>>0)/4294967296}}
 const C=[
 {name:'native-correlated',kind:'correlated',policy:'native',endEnv:7},
 {name:'no-check-correlated',kind:'correlated',policy:'open',endEnv:7},
 {name:'always-check-correlated',kind:'correlated',policy:'strict',endEnv:7},
 {name:'native-blind-capacity',kind:'blind',policy:'native',endEnv:7},
 {name:'native-independent',kind:'independent',policy:'native',endEnv:7},
 {name:'native-shifted',kind:'correlated',policy:'native',endEnv:9},
 {name:'no-check-shifted',kind:'correlated',policy:'open',endEnv:9}
 ];
 function run(conf,seed){
 let random=rng(seed),N=60,pop=Array(N).fill(-1);for(let i=0;i<N;i+=2)pop[i]=24;
 let born=0,wrong=0,death=0,attempts=0,packet=0,matchedBorn=0,strictBorn=0,lowCapFailure=0,foundStrict=0,firstStrict=0,atSwitch=0,atSwitchStrict=0,lateBirth=0,lateMatched=0,lateStrict=0;
 for(let t=0;t<240;t++){
  let h=t<120?7:conf.endEnv;
  if(t===120){atSwitch=pop.filter(x=>x>=0).length;atSwitchStrict=pop.filter(x=>x>=0&&checker(x)).length}
  for(let j=0;j<N;j++){
   let i=Math.floor(random()*N),r=random(),s=random(),z=random(),y=random();
   if(pop[i]>=0){if(r<.025){pop[i]=-1;death++}continue}
   let neighbors=[(i+N-1)%N,(i+1)%N].filter(k=>pop[k]>=0);if(!neighbors.length)continue;
   let g=pop[neighbors[Math.floor(s*neighbors.length)]],p=capacity(g,h,conf.kind),cap=0,cum=0;for(let c=0;c<=4;c++){cum+=p[c];if(z<cum){cap=c;break}}attempts++;packet+=cap;
   if(cap<theory(g,n)){lowCapFailure++;continue}
   let th=(conf.policy==='strict'||conf.policy==='native'&&checker(g))?0:99,dist=table[[g,cap,th].join(':')].dist;cum=0;let out=-1;for(let k=0;k<K;k++){cum+=dist[k];if(y<cum){out=k;break}}
   if(out<0)continue;pop[i]=out;born++;if(out!==g)wrong++;if(dataSyndrome(out)===dataSyndrome(h))matchedBorn++;if(checker(out))strictBorn++;
   if(t>=120){lateBirth++;if(dataSyndrome(out)===dataSyndrome(h))lateMatched++;if(checker(out))lateStrict++}
   if(!checker(g)&&checker(out)){foundStrict++;if(!firstStrict)firstStrict=t+1}
  }
 }
 let counts=Array(K).fill(0);for(let x of pop)if(x>=0)counts[x]++;let live=counts.reduce((s,x)=>s+x,0),strict=counts.reduce((s,x,i)=>s+checker(i)*x,0),matched=counts.reduce((s,x,i)=>s+(dataSyndrome(i)===dataSyndrome(conf.endEnv)?x:0),0),matchedStrict=counts.reduce((s,x,i)=>s+(dataSyndrome(i)===dataSyndrome(conf.endEnv)&&checker(i)?x:0),0)
 return {seed,live,strict,matched,matchedStrict,born,wrong,death,attempts,packet,matchedBorn,strictBorn,lowCapFailure,foundStrict,firstStrict,atSwitch,atSwitchStrict,lateBirth,lateMatched,lateStrict,counts}
 }
 let ensemble={};for(let conf of C){let runs=Array.from({length:96},(_,i)=>run(conf,12001+i));let summary={};for(let k of Object.keys(runs[0]).filter(k=>k!=='seed'&&k!=='counts')){let m=runs.reduce((s,x)=>s+x[k],0)/runs.length,se=Math.sqrt(runs.reduce((s,x)=>s+(x[k]-m)**2,0)/(runs.length*(runs.length-1)));summary[k]={mean:m,se}}ensemble[conf.name]={conf,summary,runs}}
 return {energyChecks,resourceChecks,eta,T,maxResidual,expected,ensemble}
}
console.log(JSON.stringify(main(),null,2));
