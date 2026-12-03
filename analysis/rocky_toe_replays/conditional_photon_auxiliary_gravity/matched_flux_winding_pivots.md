# Matched physical projection and nonzero-length winding pivots
Same conventional hard spin-1 H=.02Σ E_l²−A, Λ=3L³, T=I−H/Λ, guide g=exp(−alpha E²), common stack ensemble prior af02647. With λ0 estimated from independent base growth, near-ground energy discrimination per transfer power is 1/(Λ λ0), since log(λ_W/λ0)=log(1−ΔE/(Λ λ0)). Choose maxima n=(32,102,242) on L=(2,3,4), with half-depths (16,51,121). Using base estimates (1.83,1.755,1.75), these correspond to half/full physical projection times about .365/.729, .359/.718, .360/.720. This matching refers to linear response of transfer powers to a small physical energy, not exact equivalence to exp(−βH) at every energy or asymptotic ground isolation.

Move: for every n>0 uniformly propose alternative sector tag, replay same plaquette/wait word from its alternative canonical straight-string source. Reject if a plaquette move crosses the hard cap. If valid the Metropolis ratio is the ratio of umbrellas, wait factors and telescoped guide endpoint ratios; nonwait plaquette amplitude is exactly 1/Λ and cancels between words. The reverse proposal is the same word and old sector, with equal proposal probability. Grow/prune remain exact and root allows all sectors; still a nonbranching irreducible shared chain even if deep pivots fail. After pivot correction, prune's stored growth normalization is invalidated and rebuilt from the true new parent before first use. In-place rewind is inverted if the prune is rejected. Vital scope: pivot uses canonical sources and supports only words legal in multiple sectors, so accepted move counts are not effective sample size. Quarter blocks are correlated diagnostic and only two independent seeds in main pilot. There is no claim of stable bulk ground-state gaps.

Standalone Node:
```js
function run(L,nmax,steps,seed,alpha=.075,mu=.02,lam=[1.83,1.795,1.70],pivot=true){
let U=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296;};
let V=L**3,M=3*V,Q=[],id=(x,y,z)=>((x%L)*L+y%L)*L+z%L;
for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++)
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let v=[x,y,z],p=[...v],q=[...v];p[i]++;q[j]++;Q.push([3*id(...v)+i,3*id(...p)+j,3*id(...q)+i,3*id(...v)+j]);}
let G=Array.from({length:5},(_,k)=>Math.exp(-alpha*(2*k-4))),a=new Int8Array(M),weight=new Float64Array(2*M),stack=new Int32Array(nmax),undoRatio=new Float64Array(nmax);
let pivots=0,pivotTries=0,deep=0, waits=new Float64Array(nmax+1), alt=new Float64Array(nmax+1);let w=0,n=0,e=0,switches=0,roundtrips=0,wide=false,grow=0,prune=0;let counts=Array.from({length:3},()=>Array.from({length:4},()=>new Int32Array(nmax+1))); 
function act(j,reverse=false){if(j<0)return;let [l,m,n,o]=Q[j>>1],d=(j&1?-1:1)*(reverse?-1:1);e+=4+2*d*(a[l]+a[m]-a[n]-a[o]);a[l]+=d;a[m]+=d;a[n]-=d;a[o]-=d;}
function reset(){a.fill(0);for(let x=0;x<L;x++)for(let k=0;k<w;k++)a[3*id(x,k,0)]=1;e=w*L;}
function rate(){let t=M-mu*e;
for(let j=0;j<M;j++){let [l,m,n,o]=Q[j],p=a[l],q=a[m],r=a[n],s=a[o],x=p+q-r-s;
let b=(p<1&&q<1&&r>-1&&s>-1)?G[4+x]:0,c=(p>-1&&q>-1&&r<1&&s<1)?G[4-x]:0;
weight[2*j]=b;weight[2*j+1]=c;t+=b+c;}return t;}
function tag(){
let dest=Math.floor(3*U());if(dest===w)return;
if(!n){switches++;w=dest;reset();return;}
if(!pivot)return;pivotTries++;let old=w, oldE=e, saved=a;w=dest;a=new Int8Array(M);reset();
let valid=true;for(let i=0;i<n;i++){let j=stack[i];if(j<0){alt[i+1]=alt[i]+Math.log1p(-mu*e/M);continue;}
let [l,m,r,o]=Q[j>>1],d=j&1?-1:1;
if(a[l]*d===1||a[m]*d===1||a[r]*d===-1||a[o]*d===-1){valid=false;break;}
act(j);alt[i+1]=alt[i];}
let logA=alt[n]-waits[n]-alpha*((e-w*L)-(oldE-old*L))+n*Math.log(lam[old]/lam[dest]);
if(valid&&Math.log(U())<logA){[alt,waits]=[waits,alt];undoRatio.fill(0,0,n);pivots++;deep+=n>=nmax/2;switches++;}
else {w=old;e=oldE;a=saved;}}
let burn=Math.floor(steps/10);
for(let i=0;i<steps;i++){let u=U();
if(u<.1)tag();
else if(u<.55){if(n<nmax){let dia=M-mu*e,t=rate();let ratio=t/M/lam[w];if(U()<ratio){let r=U()*t-dia,j=-1;if(r>=0){j=0;for(;j<weight.length-1&&r>=weight[j];j++)r-=weight[j];}
waits[n+1]=waits[n]+(j<0?Math.log1p(-mu*e/M):0);act(j);stack[n]=j;undoRatio[n]=ratio;n++;grow++;}}}
else if(n){let j=stack[n-1];if(!undoRatio[n-1]){act(j,true);undoRatio[n-1]=rate()/M/lam[w];if(U()*undoRatio[n-1]<1){n--;prune++;}else act(j);}else if(U()*undoRatio[n-1]<1){n--;act(j,true);prune++;}}
if(i<burn)continue;if(n===nmax)wide=true;if(n===0&&wide){roundtrips++;wide=false;}
counts[w][Math.min(3,Math.floor(4*(i-burn)/(steps-burn)))][n]++;
}
let ans=[];for(let n of [...new Set([0,Math.floor(nmax/2),nmax])]){let C=counts.map(q=>q.map(b=>b[n])), totals=C.map(u=>u.reduce((x,y)=>x+y)),logR=totals.map((x,w)=>Math.log(x/totals[0])+n*Math.log(lam[w]/lam[0]));ans.push({n,totals,logR,blocks:C});}
return {L,nmax,steps,lambda:lam,pivot,pivotTries,pivots,deep,switches,roundtrips,grow,prune,ans};
}
for(let [l,n,a,lam] of [[2,32,.075,[1.83,1.795,1.70]],[3,102,.2,[1.755,1.75,1.73]],[4,242,.227,[1.75,1.748,1.743]]])for(let [seed,p] of [[117,true],[709,true],[117,false]])console.log(JSON.stringify(run(l,n,1500000,seed,a,.02,lam,p)));
```

Independent deterministic nonbranching L2 calibration (exact transfer sparse code from flux_sector_ratio_exact_replay.md, T=32): log ratios n=8 (−.430953655,−1.143450823), n=16 (−.644854951,−1.868300938), n=32 (−.976802132,−3.111111242). At n=32 two pivot seeds returned (−.831606,−2.953712),(−.878068,−3.075566); root-only returned (−1.004529,−3.114792). At n=16 pivot (−.554746,−1.768899),(−.591921,−1.914388); root-only (−.756801,−1.895683). Pivot accepted above-root moves 32595/31504, deep (n≥16) 13505/13235; root-only switches 950, compared to total 33555/32390. Full-depth tours 465/445 versus 452. This is about 35x tag activity, not a demonstrated precision gain at fixed cost.

Independent structural bottleneck: wire all n=0 states as one endpoint and all n=N states as the other in the reversible stationary conductance network. Edge-disjoint cuts between adjacent lengths have total conductances c_k, with Σ c_k≤1/2 by reversibility and one-step transition normalization. Every unit current crosses each cut; its energy is ≥Σ1/c_k≥2N². The wired quotient chain's endpoint commute time equals this effective resistance since total vertex conductance is 1. This is an exact diagnostic for the optimally wired endpoints, not an equality for raw unwired round-trip statistics. All tag pivots stay at a single n and cannot change the bound. N∼L³ for fixed physical time, hence Ω(L⁶) wired commute; if time grows ∼L, Ω(L⁸). Nonlocal jumps in length or nonreversible lift are needed to escape this specific lower bound.

L3 n=51 log(R1,R2) pivot seeds (−.28533,−1.39078),(−.31999,−1.35272), root-only (−.84332,−1.75070); n=102 pivot (−.13351,−1.54956),(−.86433,−2.34761), root-only (−1.06105,−2.28417). Pivot accepted 22468/25262 nonzero tag moves, including 8386/9008 deep, vs 248 total root-only switches. Full tours 44/50 vs 40: depth mixing did not improve comparably. Deep two-seed variation near .7–.8 defeats a precision sector-gap claim despite agreement at half projection.

Lifted replay (standalone lifted_matched_flux.js) augments the path by direction d∈{+,-}. With .9 probability propose only the directed append or prune, keeping d on acceptance and flipping if rejected or at a boundary. Fixed-length tag kernel acts within each direction as before. Write r_d(x) for acceptance probability of the directed operation; π(x)P_d(x,y)=π(y)P_{−d}(y,x) for all accepted distinct paths. Thus accepted incoming at (x,d) is π(x)r_{−d}(x)/2, and rejected incoming from (x,−d) contributes the complement π(x)(1−r_{−d}(x))/2. This proves stationarity π×uniform direction, including boundary rejection. With root pivots and allowed append/prune, the lifted chain remains irreducible and self-tag proposals make it aperiodic. It does not obey the reversible resistance bound; no theorem of ballistic worst-case mixing is claimed.
At L2 seed117, 500k updates gave 1388 full tours vs 445–465 in 1.5m reversible pivot updates (approximately 9× per update); n=16 and n=32 lifted log pairs (−.63826,−1.78474) and (−.96346,−3.00869). At L3 same 500k yielded 484 tours vs 44–50 in 1.5m (29–33× per update), and n=51,102 logs (−.50953,−1.36687),(−.68795,−2.14241). These gains count complete length excursions, not independent physical histories.

L3 seed709 lift: 487 full tours/500k, n=51 logs (−.421337,−1.317646), n=102 (−.605055,−1.900542). L4 lift seeds 117,709: 141/157 full tours per 500k, 5793/5660 nonzero pivots, 1954/1805 deep. n=121 log pairs (−.454332,−1.843758),(−.656341,−1.944515), n=242 (−.651660,−2.567698),(−.995420,−2.897833). First L4 reversible-pivot seed required 1.5m updates for 11 tours; its n=121 and n=242 pairs were (+.159106,−.769082),(+.315907,−2.229720). Thus lift materially increases actual traversal under the same target and matched β, but scatter and short physical projection forbid ground-state or thermodynamic scaling claims. Counts per update are not per-second speedups.

Second reversible-pivot L4 seed (1.5m) confirms depth bottleneck: only 9 full tours despite 25897 nonzero pivots and 8906 deep tag changes. Its full-length log pair (+.60648,−1.18031) disagrees substantially with lifted runs; only illustrative, not a precision comparison.