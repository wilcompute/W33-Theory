# Dynamical spectator selection without manual projection

At each site reserve active slots 0,1 and spectators 2,3,4,5 on six SU3 fundamentals. Group spectator dimers A=(2,3), B=(4,5). Set
H_sel = κ[I−(P23+P45)/2] + K[I+(P24+P25+P34+P35)/2]
= κ (Q_A,anti+Q_B,anti)+K(T_A·T_B+5/3), κ,K>0.
All nontrivial terms are two-body swaps, SU3 symmetric and do not act on the active slots. The selector commutes spectator dimer parities and all native terms, including actual Gauss and the full on-site normalized Casimir H_m=C2(total)/3. The common +,+ sector is 6⊗6=(4,0)⊕(2,1)⊕(0,2), with T_A·T_B=4/3,−2/3,−5/3; the last is bar6 on the single [2,2] line with both parities +. Mixed 6⊗bar3=(2,1)⊕(1,0) gives 1/3,−5/3; both antisymmetric bar3⊗bar3=(0,2)⊕(1,0) gives 1/3,−2/3. Hence H_sel >=0, target dim6, unique spectator multiplicity line, selector gap min(K,κ). κ=K=1 gives exact onsite H_m+H_sel unique matter singlet, gap1, norm9. Other local onsite energies are listed in the exact BigInt replay below. On target site, native active × bar6 model and normalized J=5g^4/64 are unchanged.

## Uniform separation of wrong-spectator blocks
Use the full-Hilbert comparison Hamiltonian with +J sum_v(1-G_v)/2 (zero on physical sector); center exchange W=V−2I/3 with spectrum {-8/3,-2/3,4/3}. For wrong-spec sites S, cut all exchange bonds touching S and Gauss penalties centered in S, retain all electric flips including adjacent links. The complement plus **all** links gives identical H_rest irrespective of chosen wrong sectors. Matter energies H_m≥0 and omitted Gauss penalties≥0; at most 4|S| exchange bonds omitted. Writing g_+=max(g,0), g_-=max(-g,0), E_bad≥E_rest+|S|[min(K,κ)−(16/3)g_+−(32/3)g_-]. Conversely tensor a ground state of H_rest with the unique selected *matter singlet* at every S site. Every reinstated centered bond has zero expectation because its active generator at a selected product site has expectation zero, even if remaining link qubits and matter are entangled. Added Gauss penalties cost ≤J|S|. Thus E_bad−E_good≥|S|[min(K,κ)−(16/3)g_+−(32/3)g_-−J], volume-independent. For κ=K=1 and |g|≤1/32 this is >|S|/2. Given the prior tiny-g, tiny-rho good-band theorem, the four code levels split by o(J) and no wrong sector contaminates them. Does not prove good band gap all the way to g=1/32. Physical Gauss restriction cannot lower wrong-sector energies. Original native active-only dynamics leaves spectator multiplicity exact; this is an engineered energetic selector, not a result that the original model derives it, and not a state preparation/dissipation mechanism.

## Genuine mixing of spectator irreps at O(g)
Add η g Q per site, |η|≤1, Q=P02+P12 (raw swap norms imply ||Q||≤2). It commutes active swap, actual Gauss and total SU3, yet [Q,C_s]|000001> = |100000>−2|001000>+|010000> for C_s the spectator Casimir, so spectator irreps are not superselected. Volume block comparison above is no longer applicable. Instead run the earlier audited weighted full-space SW/gap argument with onsite H_m+H_sel (norm9, unique vacuum gap1), anchored v1≤8+2=10 and v4≤5/64. J is unchanged through degree4: all orders before h enters are diagonal in frozen Z and gauge invariant on the vacuum block; any linked vacuum term involving Q among ≤4 perturbations has at most three exchange bonds, forms a forest, and is gauge equivalent to trivial Z there. Such terms are scalar. All other sub-plaquette terms are scalar by the same forest argument. Only four distinct W bonds around a plaquette can carry flux and its coefficient remains 5/64. This argument assumes L bigger than fixed fourth-order support so no short noncontractible loops.
Exact finite-order majorant (reuse exactSW from magnetic_microscopic_norms_and_gate.md): (v0,v1,v4,Δ)=(9,10,5/64,1) gives Cauchy r=2^-16, A=144.00244140625<2^8, max v_j<2^201, raw R≤2^281|g|^17. Padded higher gauge correction ≤2^346|g|, bare heavy weighted ≤2^241|g|. At conservative |ρ|≤2^-66000, |g|≤2^(-2^20), write G=-log₂|g|, k=ceil(log₂(G/2^20)) and take n_g=14+2k. Same pure preflow y0≤2^-65894; μ_g≥2^-(16+2k), δ_g≤g^15. Then heavy B_m≤2^(1003+64k−G); M≤2^(40+4G); y2≤2^(1130+64k−5G). Same weighted-flow criteria hold by dyadic inequalities. This is a deliberately conservative existence/control window, not a physical threshold or proof of emergent natural selection.
Optional gentler variant: adding εP24 on spectators alone rotates the active-independent [2,2] line within the (++/--) basis. In pair-partition augmentation, P24=[[-1/2,√3/2],[√3/2,1/2]], and unperturbed H_sel=diag(0,4). For |ε|<1/2, after scalar ground shift the same shape stays selected and spectral gap ≥1−2|ε| by Weyl. Irrep-changing O(g) construction above is stronger.

## Portable exact finite replay
Basis is ternary color words; permutation matrices are evaluated exactly. The onsite matrix is 6(H_m+H_sel)=18 I+2 Σ_all P−3(P23+P45)+3Σ_cross P, using H_m=I+(Σ_all P)/3 on six fundamentals. Spectral candidate polynomial annihilates every basis vector; multiplicities recovered via exact polynomial projector traces. Wrap as console.log((()=>{ ... })()) for Node.
```javascript
function polynomial(roots){let c=[1n];for(const x of roots){let d=Array(c.length+1).fill(0n);for(let j=0;j<c.length;j++){d[j]-=x*c[j];d[j+1]+=c[j];}c=d;}return c;}
function exactSpectrum(n, base, operators, roots){
 const dim=3**n,pow=Array.from({length:n},(_,i)=>3**i);
 const rows=Array.from({length:dim},(_,w)=>{const x=new Map([[w,BigInt(base)]]);
  const d=i=>Math.floor(w/pow[i])%3;
  for(const [i,j,c] of operators){const dw=d(j)-d(i),v=w+dw*(pow[i]-pow[j]);x.set(v,(x.get(v)||0n)+BigInt(c));}return [...x].filter(y=>y[1]!==0n);
 });
 const r=roots.map(BigInt),P=polynomial(r),D=r.length,tr=Array(D+1).fill(0n);
 const add=(M,v,a)=>M.set(v,(M.get(v)||0n)+a);
 for(let i=0;i<dim;i++){
  let v=new Map([[i,1n]]),ann=new Map();
  for(let j=0;j<=D;j++){
   tr[j]+=v.get(i)||0n;
   for(const [k,a] of v)add(ann,k,P[j]*a);
   if(j<D){const w=new Map();for(const [k,a] of v)if(a)for(const [l,b] of rows[k])add(w,l,a*b);v=w;}
  }
  if([...ann.values()].some(x=>x))throw Error('root set not sufficient');
 }
 const m=r.map((l)=>{const q=polynomial(r.filter(x=>x!==l)),d=r.filter(x=>x!==l).reduce((a,x)=>a*(l-x),1n),t=q.reduce((a,x,i)=>a+x*tr[i],0n);if(t%d)throw Error('nonintegral multiplicity');return [Number(l),Number(t/d)];}).filter(x=>x[1]);
 if(m.reduce((a,x)=>a+x[1],0)!==dim)throw Error('dimensions');
 return m;
}
const mk=(a,b)=>a.flatMap(i=>b.map(j=>[i,j,1]));
const selector=exactSpectrum(4,4,[[0,1,-1],[2,3,-1],...mk([0,1],[2,3])],[0,2,6,8]);
const H=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)H.push([i,j,2]);H.push([2,3,-3],[4,5,-3],...mk([2,3],[4,5]).map(([i,j])=>[i,j,3]));
const hs=Array.from(new Set([0,6,12,16,24,36].flatMap(x=>[0,6,18,24].map(y=>x+y)))).filter(x=>x<=54).sort((x,y)=>x-y);
const full=exactSpectrum(6,18,H,hs);
return {selectorEnergies:selector.map(([x,d])=>[x/2,d]),onsiteEnergiesTimesSix:full};

```
Outputs: spectator energies 0:6,1:21,3:48,4:6. Full onsite 6E/multiplicity = 0/1,6/18,12/58,16/27,18/51,22/54,24/49,30/131,34/135,36/10,40/27,42/140,54/28.

