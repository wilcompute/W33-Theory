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
function main(){let barrier=[],checks=0;for(let n=3;n<=9;n++){let hist={};for(let g=0;g<1<<(n-1);g++){const b=theory(g,n);hist[b]=(hist[b]||0)+1;A(!activityReach(g,n,b-1)&&activityReach(g,n,b),'barrier');checks+=2;}barrier.push({n,hist})}
 const n=6,K=1<<(n-1),caps=[2,3,4,6],T=12,table={},kinetic=[];
 for(let neutral of [false,true])for(let g=0;g<K;g++)for(let cap of caps){let G=graph(g,n,cap,neutral);for(let th of [0,99]){let r=kernel(G,T,th);if(th===0)A(r.capture-r.faithful<1e-12,'bad proofread');A((r.capture>1e-13)===(cap>=(neutral?2:theory(g,n))),'full threshold');table[[neutral,g,cap,th].join(':')]=r;}if(!neutral)kinetic.push({g,w:weights(g,n),cap,states:G.size,edges:G.edges,checked:table[[false,g,cap,0].join(':')],open:table[[false,g,cap,99].join(':')]});}
 let qt=[];for(let g of [0,7,21])for(let cap of [2,3,4,6]){let G=graph(g,n,cap);qt.push({g,cap,size:G.size,...coherent(G)});}
 // open fed ecology with genotype-independent turnover; hard alternating seed
 function rng(seed){let x=seed>>>0;return ()=>{x=(x+0x6D2B79F5)>>>0;let z=x;z=Math.imul(z^(z>>>15),z|1);z^=z+Math.imul(z^(z>>>7),z|61);return ((z^(z>>>14))>>>0)/4294967296;}}
 const conditions=[
  {name:'mixed-unfiltered',neutral:false,th:99,levels:[3,6],hi:.15},
  {name:'all-high-unfiltered',neutral:false,th:99,levels:[6,6],hi:1},
  {name:'all-low-unfiltered',neutral:false,th:99,levels:[3,3],hi:0},
  {name:'mixed-proofread',neutral:false,th:0,levels:[3,6],hi:.15},
  {name:'mixed-neutral-weight',neutral:true,th:99,levels:[3,6],hi:.15},
  {name:'mixed-rare-proofread',neutral:false,th:0,levels:[3,6],hi:.15,rareErrors:.1}
 ];
 function run(C,seed){let random=rng(seed),N=60,pop=Array(N).fill(-1),ancestry=Array(N).fill(false);for(let i=0;i<N;i+=2)pop[i]=21;let founders=0,tagBirths=0,lowTagBirths=0,attempts=0,supply=0,failures=0,births=0,wrong=0,death=0;
 for(let t=0;t<150;t++)for(let j=0;j<N;j++){let i=Math.floor(random()*N),r= random(),s=random(),p=random(),y=random(),z=random();if(pop[i]>=0){if(r<.04){pop[i]=-1;ancestry[i]=false;death++;}continue;}
 let neighbors=[(i+N-1)%N,(i+1)%N].filter(k=>pop[k]>=0);if(!neighbors.length)continue;let k=neighbors[Math.floor(s*neighbors.length)],g=pop[k],cap=p<C.hi?C.levels[1]:C.levels[0],th=C.rareErrors&&z<C.rareErrors?99:C.th,dist=table[[C.neutral,g,cap,th].join(':')].dist;attempts++;supply+=cap;let cum=0,out=-1;for(let x=0;x<K;x++){cum+=dist[x];if(y<cum){out=x;break}}if(out<0){failures++;continue;}births++;if(out!==g)wrong++;pop[i]=out;ancestry[i]=((g===21&&out!==21&&!C.neutral&&cap>=4)|| (ancestry[k]&&out===g));if(g===21&&out!==21&&!C.neutral&&cap>=4)founders++;if(ancestry[k]&&out===g){tagBirths++;if(cap===3)lowTagBirths++}}
 let counts=Array(K).fill(0);for(let x of pop)if(x>=0)counts[x]++;let live=counts.reduce((a,b)=>a+b,0),simple=counts[0],hard=counts[21],other=live-simple-hard,balanced=counts.reduce((s,x,g)=>s+(g.toString(2).replace(/0/g,'').length===3?x:0),0);return {seed,live,simple,hard,other,balanced,founders,tagBirths,lowTagBirths,attempts,supply,failures,births,wrong,death,counts}}
 let ensemble={};for(let C of conditions){let seedRuns=Array.from({length:64},(_,i)=>run(C,90001+i));let summary={};for(let k of Object.keys(seedRuns[0]).filter(k=>k!=='seed'&&k!=='counts')){let m=seedRuns.reduce((s,r)=>s+r[k],0)/64,se=Math.sqrt(seedRuns.reduce((s,r)=>s+(r[k]-m)**2,0)/(63*64));summary[k]={mean:m,se};}ensemble[C.name]={condition:C,summary,seedRuns};}
 const res={barrier,checks,kinetic,quantum:qt,ensemble};
 return res;
}
console.log(JSON.stringify(main(),null,2));
