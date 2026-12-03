# Four twist sectors at fixed h/J: parity-even dual TFIM
Use J units and subtract bare vacuum energy. Bit 1 indicates magnetic plaquette defect; flux parity is even on a periodic torus. Physical pure-link toric Hamiltonian decomposes into four sectors; in each, dual Ising bond terms flip the two plaquette bits, with signs tx,ty on seam bonds. Code eliminates the last bit by parity and fully reorthogonalizes Lanczos. Each perturbation has norm≤2LxLyρ, so at the measured points 4−2LxLyρ>0 guarantees at most one level ≤0 in each twist. Vacuum Rayleigh is zero; a verified negative Ritz residual therefore identifies that unique bottom eigenvalue. This analytic bound concerns the exact reduced matrix; numerical energies are float.

Table: (Lx,Ly,ρ,width max−min in J)
(3,3,.075,.0019547852589716364), (4,4,.075,.00016818645907637486), (5,3,.075,.0016333111561727398)
(3,3,.10,.004740638699991723), (4,4,.10,.0005573918893820584), (5,3,.10,.003970301466114323)
(3,3,.12,.008382915501952276), (4,4,.12,.0012122414786643887), (5,3,.12,.007039179040076227)
At ρ=.075, on 5×3 long-axis-only twist costs .0000044029415674 and short-axis-only .0016290762657652. The joint signed difference begins at total degree Lx+Ly: gauge-sign invariance requires an even edge multiset, and its both-odd winding needs at least Lx+Ly occurrences. Separate leading axis terms E_twist = −Ly binom(2Lx−2,Lx−1) ρ^Lx tx /4^(Lx−1) −Lx binom(2Ly−2,Ly−1) ρ^Ly ty /4^(Ly−1) (plus common part). Formal Taylor statements at fixed volume only; a prior pure-dual bound at much smaller ρ covers all L.

Native caveat: none of these small tori suppresses winding matter SW terms past order 4. Frozen shortest spatial cycle length ℓ gives a Z-holonomy coefficient per cycle (−1)^(ℓ−1)g^ℓ·16 binom(2ℓ−2,ℓ−1)/8^ℓ: single-run-prefix excitations give denominators 2 times the number of runs; the sum over reciprocals of run products is binom(2ℓ−2,ℓ−1); color count 8 and antisymmetric slot correlation 1/8 on each site. Thus g³/length 3 dominates J, and length 4 gives order J itself. These are magnetic logical operators conjugate to fixed electric twist sectors, not part of the reduced replay. Fixed Lmin≥5 has finite-size normalized O_L(g) native error from higher terms, which is not a uniform volume estimate and need not resolve exponentially tiny splitting. No native full-model ED reported.

Standalone JS: replace text with console.log for Node.
```js
function energy(Lx,Ly,rho,tx,ty,m=28){
const N=Lx*Ly,D=1<<(N-1),all=(1<<N)-1,hops=[];
for(let y=0;y<Ly;y++)for(let x=0;x<Lx;x++){let i=x+Lx*y;
for(let [j,s] of [[(x+1)%Lx+Lx*y,(x===Lx-1?tx:1)], [x+Lx*((y+1)%Ly),(y===Ly-1?ty:1)]]) hops.push([((1<<i)^(1<<j))&(D-1),-rho*s]);}
let pop=new Uint8Array(D);for(let i=1;i<D;i++)pop[i]=pop[i>>1]+(i&1);
let d=new Float64Array(D);for(let i=0;i<D;i++)d[i]=2*(pop[i]+(pop[i]&1));
let z=new Float64Array(D),v=new Float64Array(D), basis=[], A=[], B=[],tail=0;v[0]=1;
for(let k=0;k<m;k++){basis.push(v);for(let i=0;i<D;i++)z[i]=d[i]*v[i];
for(let [j,c] of hops)for(let i=0;i<D;i++)z[i]+=c*v[i^j];
let a=0;for(let i=0;i<D;i++)a+=z[i]*v[i];A.push(a);
for(let rep=0;rep<2;rep++)for(let q of basis){let dot=0;for(let i=0;i<D;i++)dot+=q[i]*z[i];for(let i=0;i<D;i++)z[i]-=dot*q[i];}
let b=0;for(let a of z)b+=a*a;b=Math.sqrt(b);tail=b;if(b<1e-12)break;B.push(b);v=Float64Array.from(z,a=>a/b);}
let lo=-2*N*rho-1,hi=0;for(let j=0;j<80;j++){let x=(lo+hi)/2,p=A[0]-x;let n=(p<0?1:0);for(let k=1;k<A.length;k++){if(Math.abs(p)<1e-30)p=-1e-30;p=A[k]-x-B[k-1]**2/p;if(p<0)n++;}if(n)hi=x;else lo=x;}
let E=(lo+hi)/2;let w=Array(A.length).fill(0);w[w.length-1]=1;if(w.length>=2)w[w.length-2]=(E-A[w.length-1])/B[w.length-2];for(let k=w.length-2;k>=1;k--)w[k-1]=((E-A[k])*w[k]-B[k]*w[k+1])/B[k-1];let n=Math.hypot(...w),u=new Float64Array(D);for(let k=0;k<w.length;k++)for(let i=0;i<D;i++)u[i]+=w[k]/n*basis[k][i];for(let i=0;i<D;i++)z[i]=(d[i]-E)*u[i];for(let [j,t] of hops)for(let i=0;i<D;i++)z[i]+=t*u[i^j];let r=0;for(let a of z)r+=a*a;return [E,Math.sqrt(r)];
}
for(let rho of [.075,.1,.12])for(let [x,y] of [[3,3],[4,4],[5,3]]){let es=[[1,1],[-1,1],[1,-1],[-1,-1]].map(([tx,ty])=>energy(x,y,rho,tx,ty));text({rho,x,y,es,split:es.map(a=>a[0]-es[0][0])});}
```

