# A reciprocal event-count clock (December 22, 2026)

This is an exact control for the zero-backreaction theorem in GRAVITY_RESPONSE.md at current W33 master 98eeca7e. It is inspired by reversible collision/streaming in Meyer's quantum lattice gas (https://arxiv.org/abs/quant-ph/9604003), not a claim that this general technique is new.

On an oriented n-site ring (n≥3), each site carries a matter trit b_i. The sole mobile carrier has location i, orientation v=±1 and cargo trit q. Only its current site can emit an event. The local rule at that site swaps q with b_i, reverses v iff q differs from b_i, and transfers the carrier to the neighboring vacancy in the new direction. These operations specify one two-site transition, not two separately counted events. The matter trit at the destination is unchanged. The collision is an involution since inequality is invariant under swap; the inverse first uses the output orientation to recover the previous site and then undoes that collision. This makes the event map a permutation and hence an exact linear unitary, preserving the one-carrier sector and the multiset of all trit labels. Full simultaneous color-permutation covariance holds. Reflection with direction reversal also intertwines the rule. No externally prescribed sequence of sites or tie-breaker is needed. The initial unique carrier, oriented ring, swap and invariant reflection predicate are supplied.

Start at site 0 with q=0 and v=+1. Empty matter yields visited sites 1,2,3. Matter b_0=1 yields n−1,0,1: the first event removes the trit from site 0 into cargo, the second deposits it at site n−1, and the third reaches site 1. A local detector at site 1 thus ticks after one versus three actual events, without changing the initial carrier state. After exactly two events, a coherent equal superposition of the two matter initial states has one ebit across carrier vs matter: both carrier states are orthogonal (locations 2 and 0), both matter states are orthogonal (vacuum and one shifted trit), and all amplitudes retain equal magnitudes. The output difference cannot be explained by a matter-independent clock projection. It is microscopic scattering/time-of-flight delay, not an operational demonstration of time dilation between clocks or universal coupling to stress-energy.

The mechanism changes which directional bond can fire, with reciprocity (carrier actually exchanges charge and moves it), rather than rescoring a fixed history. The strict exactly-one-event property is in a computational-basis history; a coherent history can superpose event locations. It is an altered model, not derived from the native Hurwitz braid, no many-carrier confluence claim, and no claim of a spatially local static Hamiltonian at common physical strobe intervals. In particular, calling the conserved color count energy would add a postulate.

Exhaustive direct replay: inverse, injectivity and integer sum conservation for every basis state of n=3…9, 1,505,628 states, plus the matter-conditioned arrival diagnostic on every tested ring. Exact verifier as function body follows.

```javascript
const results=[];
for(let n=3;n<=9;n++){
 const N=3**n,p=Array.from({length:n},(_,i)=>3**i);
 const id=(i,v,q,m)=>(((m*3+q)*2+(v===1?1:0))*n+i);
 const digit=(m,i)=>Math.floor(m/p[i])%3;
 const sum=m=>{let s=0;while(m){s+=m%3;m=Math.floor(m/3)}return s;};
 const f=(i,v,q,m)=>{let b=digit(m,i),w=q===b?v:-v;return [(i+w+n)%n,w,b,m+(q-b)*p[i]];};
 const g=(j,w,b,m)=>{let i=(j-w+n)%n,q=digit(m,i);return [i,q===b?w:-w,q,m+(b-q)*p[i]];};
 const seen=new Uint8Array(N*6*n);let states=0;
 for(let m=0;m<N;m++)for(let q=0;q<3;q++)for(let v of [-1,1])for(let i=0;i<n;i++){
  const x=[i,v,q,m],y=f(...x),z=g(...y);if(seen[id(...y)]++||x.some((a,j)=>a!==z[j])||q+sum(m)!==y[2]+sum(y[3]))throw Error('replay');
  states++;
 }
 const neutral=[f(0,1,0,0)], loaded=[f(0,1,0,1)];
 while(neutral.length<3){neutral.push(f(...neutral.at(-1)));loaded.push(f(...loaded.at(-1)));}
 if(neutral[0][0]!==1||loaded[2][0]!==1||loaded.slice(0,2).some(x=>x[0]===1)||loaded[1][3]!==3**(n-1))throw Error('relational delay');
 results.push({n,states,neutral,loaded});
}
return {results,total:results.reduce((a,x)=>a+x.states,0)};
```
