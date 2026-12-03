# Shared, nonbranching winding-sector stack ensemble
Hamiltonian H=.02ΣE²−A in the hard [-1,1] cubic Gauss sector. Let Λ=3L³, K(y,x)=g(y)(I−H/Λ)(y,x)/g(x), g=exp(−alpha E²), with a distinct labeled transition for each legal plaquette hop and the wait. For a path p of length n starting on the canonical straight-string seed of winding W, sample a single joint target π(W,n,p) ∝ u_W(n) ∏ K_labeled. In the replay u_W(n)=lambda[W]^(−n). This is an umbrella only: λ estimates can be wrong without biasing the target, provided they are frozen and corrected.

Append with q=K_labeled/s(x), s column sum of K, delete last action deterministically, and choose append/delete with equal proposal probability. Acceptance for append is min(1,s(x)u_W(n+1)/u_W(n)); delete uses its reciprocal. At n=0 propose any W uniformly, all π roots have equal weight, and rebuild its straight-string seed. Wait/self makes the chain aperiodic, any path shrinks to root and each root reaches all allowed paths in its class by append, so the joint chain is irreducible over its stated sample space. No branching, cloning, separate sector chains, or physical sector-changing Hamiltonian term. Switching occurs in the sampler only. n=0 occupancy ratios are exactly one; action labels account for any adjacent matrix duplicate. Reverse plaquette application restores state and electric norm.

The ratio at fixed n is R_W(n) = [Pr(W,n)/Pr(0,n)] [u_0(n)/u_W(n)] = [Pr(W,n)/Pr(0,n)] (lambda[W]/lambda[0])^n. This directly measures the same endpoint transfer partition ratio calibrated in the [deterministic replay](../reptation_native_gap_expanding_recoil/flux_sector_ratio_exact_replay.md). Exact reference at n=40: log R1=−1.13237763, log R2=−3.71065157; n=80: −1.90081522 and −6.69150280. To obtain ground stiffness requires reliable long-projection slopes, not occupancies at one n. The printed blocks are correlated, so use independent streams and completed 0→nmax→0 excursions for diagnosis rather than naive binomial error bars.

Standalone Node:
```js
function run(L,nmax,steps,seed,alpha=.075,mu=.02,lam=[1.83,1.795,1.70]){
let U=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296;};
let V=L**3,M=3*V,Q=[],id=(x,y,z)=>((x%L)*L+y%L)*L+z%L;
for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++)
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let v=[x,y,z],p=[...v],q=[...v];p[i]++;q[j]++;Q.push([3*id(...v)+i,3*id(...p)+j,3*id(...q)+i,3*id(...v)+j]);}
let G=Array.from({length:5},(_,k)=>Math.exp(-alpha*(2*k-4))),a=new Int8Array(M),weight=new Float64Array(2*M),stack=new Int32Array(nmax),undoRatio=new Float64Array(nmax);
let w=0,n=0,e=0,switches=0,roundtrips=0,wide=false,grow=0,prune=0;let counts=Array.from({length:3},()=>Array.from({length:4},()=>new Int32Array(nmax+1))); 
function act(j,reverse=false){if(j<0)return;let [l,m,n,o]=Q[j>>1],d=(j&1?-1:1)*(reverse?-1:1);e+=4+2*d*(a[l]+a[m]-a[n]-a[o]);a[l]+=d;a[m]+=d;a[n]-=d;a[o]-=d;}
function reset(){a.fill(0);for(let x=0;x<L;x++)for(let k=0;k<w;k++)a[3*id(x,k,0)]=1;e=w*L;}
let burn=Math.floor(steps/10);
for(let i=0;i<steps;i++){let u=U();
if(u<.1){if(!n){let w2=Math.floor(3*U());switches+=(w!==w2&&i>=burn);w=w2;reset();}}
else if(u<.55){if(n<nmax){let dia=M-mu*e,t=dia;for(let j=0;j<M;j++){
let [l,m,n,o]=Q[j],p=a[l],q=a[m],r=a[n],s=a[o],x=p+q-r-s;
let b=(p<1&&q<1&&r>-1&&s>-1)?G[4+x]:0,c=(p>-1&&q>-1&&r<1&&s<1)?G[4-x]:0;weight[2*j]=b;weight[2*j+1]=c;t+=b+c;}
let ratio=t/M/lam[w];if(U()<ratio){let r=U()*t-dia,j=-1;if(r>=0){j=0;for(;j<weight.length-1&&r>=weight[j];j++)r-=weight[j];}
act(j);stack[n]=j;undoRatio[n]=ratio;n++;grow++;}}}
else if(n&&U()*undoRatio[n-1]<1){n--;act(stack[n],true);prune++;}
if(i<burn)continue;if(n===nmax)wide=true;if(n===0&&wide){roundtrips++;wide=false;}
counts[w][Math.min(3,Math.floor(4*(i-burn)/(steps-burn)))][n]++;
}
let ans=[];for(let n of [...new Set([0,Math.floor(nmax/2),nmax])]){let C=counts.map(q=>q.map(b=>b[n])), totals=C.map(u=>u.reduce((x,y)=>x+y)),logR=totals.map((x,w)=>Math.log(x/totals[0])+n*Math.log(lam[w]/lam[0]));ans.push({n,totals,logR,blocks:C});}
return {L,nmax,steps,lambda:lam,switches,roundtrips,grow,prune,ans};
}
for(let [l,n,s,a,lam] of [[2,80,117,.075,[1.8307,1.7959,1.6993]],[2,80,709,.075,[1.8307,1.7959,1.6993]],[3,80,117,.2,[1.755,1.75,1.73]],[4,80,117,.227,[1.75,1.748,1.743]]])console.log(JSON.stringify(run(l,n,3000000,s,a,.02,lam)));
```

Two L2 nmax=80 streams (3m updates each) yielded 637/657 tag switches and 134/149 full 0→80→0 excursions. Pooling counts, at n=40 log(R1,R2)=(-1.05175,-3.86715) vs exact (-1.13238,-3.71065); at n=80 (-2.00366,-7.04203) vs exact (-1.90082,-6.69150). Individual n=80 values (-1.89552,-6.90024),(-2.11757,-7.19705). This tests exact detailed balance with clearly non-negligible sampling noise, not a precision calibration. At L3 (first seed, 3m) 751 switches and 147 excursions; log ratios n=40 (+.14992,-1.10460), n=80 (+.03156,-1.52800). Equal n is not equal projection: n/(Λλ0) at n=80 is approximately 1.82, .56, .24 on L2,3,4. The larger size runs measure real common-ensemble endpoints, not ground stiffness.

Root-balanced estimator: subtract empirical log[C(W,0)/C(0,0)] from each printed logR. It is also consistent and controls root-tag imbalance; each root-to-root segment can be handled as a regeneration unit (conditional on starting tag). At nmax=1, L2 500k updates seed147, umbrella [1.83,1.8,1.7], the root-balanced logs are −.0915041,−.2033168, versus direct one-step sums −.08782046,−.20365099. At L3 same settings, root-balanced −.0434119,−.0775636 vs exact −.03808255,−.08154811. Thus the easy one-step direct normalization calibration passes at coarse sampling accuracy, independently of long-path behavior.
Two additional L2 nmax=40 streams, seeds 74,833 for 5m updates each, took 2077/2008 switches and 939/943 full tours. Plain n=40 log pairs −1.03868,−3.72725 and −.83719,−3.55916; pooled root-balanced −.94331,−3.62680. They remain separated from exact (−1.13238,−3.71065) at useful-precision scale. Increasing path length is not a shortcut around the controlled mixing/variance problem.

Completed L4 (3m updates, nmax80, seed117): 1132 switches, 158 full tours. Log ratios at n=40 (+.0280074,−.6097529), n=80 (−.4112350,−1.0080890). Root count ratio logs (+.0185787,+.0806607); subtract for optional same-tag normalization. This is one larger-size stream with real switching; finite state-space equilibrium proven, but numerical projection and mixing are not yet adequate for ΔE or bulk claims.