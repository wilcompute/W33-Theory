// Six-front finite calculation; Node.js, no dependencies.
function campaign(){
const mod=x=>((x%3)+3)%3, assert=(x,m)=>{if(!x)throw Error(m)}, sum=a=>a.reduce((s,x)=>s+x,0), dot=(a,b)=>mod(sum(a.map((x,i)=>x*b[i]))), tup=(n,p=3)=>Array.from({length:p**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/p**j)%p)), wt=a=>a.filter(Boolean).length;
const A=[[0,2,0,2,2,0],[2,0,0,0,2,2],[0,0,0,1,2,2],[2,0,1,0,1,2],[2,2,2,1,0,0],[0,2,2,2,0,0]];
function add(b,r){r=r.slice();for(let i=0;i<r.length;i++)if(r[i]){const v=b[i];if(!v){if(r[i]===2)for(let j=i;j<r.length;j++)r[j]=2*r[j]%3;b[i]=r;return 1}const f=r[i];for(let j=i;j<r.length;j++)r[j]=(r[j]+6-f*v[j])%3}return 0}
function basis(rows,n){let b=Array(n).fill(null);let rank=0;for(const r of rows)rank+=add(b,r);return {b,rank}}
function comb(a,k){return k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y]))}
function words(g,n,p){let k=n-g.length+1;return tup(k,p).map(v=>Array.from({length:n},(_,i)=>sum(v.map((x,j)=>x*(g[i-j]||0)))%p))}
function rank3(rows,n){return basis(rows.map(x=>Uint8Array.from(x)),n).rank}
// 1. Reproduce geometric patch of Pass12757, with only central bulk unfixed.
const pi=Math.PI, r0=Math.tanh(Math.acosh(1/Math.tan(pi/5))/2), center=Array.from({length:5},(_,k)=>[r0*Math.cos(2*pi*k/5),r0*Math.sin(2*pi*k/5)]);
const mean=t=>[sum(t.map(v=>v[0]))/5,sum(t.map(v=>v[1]))/5], key=(v,d)=>v.map(x=>Math.round(x*10**d)).join(","), tkey=t=>key(mean(t),7), vkey=v=>key(v,6);
function reflect(z,a,b){const det=4*(a[0]*b[1]-a[1]*b[0]), aa=a[0]**2+a[1]**2+1,bb=b[0]**2+b[1]**2+1;if(Math.abs(det)<1e-12){let x=b[0]-a[0],y=b[1]-a[1],q=x*x+y*y,t=2*(z[0]*x+z[1]*y)/q;return [t*x-z[0],t*y-z[1]]}const x=2*(aa*b[1]-bb*a[1])/det,y=2*(a[0]*bb-b[0]*aa)/det, r=x*x+y*y-1,u=z[0]-x,v=z[1]-y, s=r/(u*u+v*v);return [x+s*u,y+s*v]}
let tiles=[center], seen=new Set([tkey(center)]),front=[center];for(let d=0;d<6;d++){let next=[];for(const t of front)for(let k=0;k<5;k++){const nt=t.map(z=>reflect(z,t[k],t[(k+1)%5])), kk=tkey(nt);if(!seen.has(kk)){seen.add(kk);tiles.push(nt);next.push(nt)}}front=next}
const vt=tiles.map(t=>t.map(vkey));
function patch(rings){let layers=[[0]], included=new Set([0]),vset=new Set(vt[0]);for(let r=0;r<rings;r++){const nxt=tiles.map((_,i)=>i).filter(i=>!included.has(i)&&vt[i].some(v=>vset.has(v)));layers.push(nxt);for(const i of nxt){included.add(i);for(const v of vt[i])vset.add(v)}}const ids=[...included],edges=new Map();for(const i of ids){const m=mean(tiles[i]),v=[...tiles[i]].sort((a,b)=>Math.atan2(a[1]-m[1],a[0]-m[0])-Math.atan2(b[1]-m[1],b[0]-m[0]));for(let k=0;k<5;k++){const ends=[vkey(v[k]),vkey(v[(k+1)%5])].sort(),e=ends.join(";");if(!edges.has(e))edges.set(e,{ends,own:[]});edges.get(e).own.push([i,k+1])}}
let vars=new Map([["0.0",0]]),n=1,bnd=[],internal=[];for(const {ends,own} of edges.values()){assert(own.length<=2,"edge manifold");for(const [i,j] of own)vars.set(`${i}.${j}`,n);if(own.length===2)internal.push(own);else{const p=ends.map(x=>x.split(",").map(Number));bnd.push({a:Math.atan2(p[0][1]+p[1][1],p[0][0]+p[1][0]),ij:own[0]})}n++}
bnd.sort((a,b)=>a.a-b.a);
const X=(i,j)=>{let z=new Uint8Array(n),k=vars.get(`${i}.${j}`);if(k!==undefined)z[k]=1;return z};
const Z=(i,j)=>{let z=new Uint8Array(n);for(let k=0;k<6;k++){let v=vars.get(`${i}.${k}`);if(v!==undefined)z[v]=(z[v]+A[j][k])%3}return z};
const cons=internal.map(([a,b])=>{let x=Z(...a),y=Z(...b);return x.map((v,i)=>(v+y[i])%3)}), rr=[X(0,0),Z(0,0)], outs=bnd.map(v=>[X(...v.ij),Z(...v.ij)]), N=bnd.length, base=basis(cons,n);
const full=basis([...cons,...outs.flat(),...rr],n),ker=n-full.rank;assert(full.rank-base.rank===N+1,"pure state rank");
function region(start,L){let b=base.b.slice(),rank=base.rank;for(let j=L;j<N;j++)for(const v of outs[(start+j)%N])rank+=add(b,v);let rankRef=0;for(const r of rr)rankRef+=add(b,r);return {start,L,logical_dimension:rankRef,stabilizer_exponent:n-rank-rankRef-ker}}
assert(region(0,0).logical_dimension===0&&region(0,N).logical_dimension===2,"reference maximally mixed");
const starts=rings===1?Array.from({length:N},(_,i)=>i):[0,Math.floor(N/7),Math.floor(2*N/7),Math.floor(3*N/7),Math.floor(4*N/7),Math.floor(5*N/7),Math.floor(6*N/7)];
const thresholds=starts.map(s=>{let lo=0,hi=N;while(hi-lo>1){const mid=(lo+hi)>>1;if(region(s,mid).logical_dimension===2)hi=mid;else lo=mid}return {start:s,first_full:region(s,hi),before:region(s,hi-1)}});
const points=[1,Math.floor(N/4),Math.floor(N/2),Math.ceil(3*N/4),N].map(L=>region(0,L));
return {rings:layers.map(x=>x.length),tiles:ids.length,boundary:N,internal:internal.length,reference_rank:2,thresholds,points}}
const one=patch(1), three=patch(3);assert(one.boundary===25&&three.boundary===355,"repo patch counts");
// 2. Witt minimum representatives and exact syndrome-dependent spectra.
const C=words([2,0,1,2,1,1],11,3),D=C.filter(x=>mod(sum(x))===0), reps=C.filter(x=>wt(x)===5&&mod(sum(x))===2);
assert(D.length===243&&reps.length===66,"Golay reps");
const checks=[];for(const v of D)if(rank3([...checks,v],11)>checks.length)checks.push(v);assert(checks.length===5,"check rank");
const syndrome=e=>checks.map(x=>dot(x,e)), syn=e=>syndrome(e).join("");
let errors=[Array(11).fill(0)];for(let w=1;w<=2;w++)for(const S of comb([...Array(11).keys()],w))for(const a of tup(w,2)){let v=Array(11).fill(0);S.forEach((i,j)=>v[i]=a[j]+1);errors.push(v)}
assert(new Set(errors.map(syn)).size===243,"perfect syndrome lookup");
const spectra={};for(const e of errors){let h=[0,0,0];for(const a of reps)h[dot(a,e)]++;let w=wt(e),norm=h[0]**2+h[1]**2+h[2]**2-h[0]*h[1]-h[1]*h[2]-h[2]*h[0],k=`${h.join(",")}|${norm}`;spectra[w]??={};spectra[w][k]=(spectra[w][k]||0)+1}
const blocks=reps.map(a=>a.map((x,i)=>x?i:-1).filter(i=>i>=0));
const binary=words([1,0,1,0,1,1,1,0,0,0,1,1],23,2), B7=binary.filter(x=>wt(x)===7), B8=binary.map(x=>[...x,wt(x)%2]).filter(x=>wt(x)===8);
function design(ws,t){let counts=new Map;for(const v of ws)for(const s of comb(v.map((x,i)=>x?i:-1).filter(i=>i>=0),t)){const k=s.join(",");counts.set(k,(counts.get(k)||0)+1)}return {blocks:ws.length,subsets:counts.size,multiplicities:[...new Set(counts.values())]}}
const designs={ternary:design(reps,4),binary:design(B7,4),extended_binary:design(B8,5)};assert(designs.binary.blocks===253&&designs.extended_binary.blocks===759&&Object.values(designs).every(x=>x.multiplicities.join()==="1"),"Witt designs");
// 3. Charge-conserving finite reference clock. Interior support N, total dimension N+4.
const clock=[3,5,9,17,33,65,129].map(N=>{const f=Array.from({length:N},(_,j)=>Math.sqrt(2/(N+1))*Math.sin(pi*(j+1)/(N+1)));const overlaps=[0,1,2,3,4].map(k=>sum(f.slice(k).map((x,i)=>x*f[i])));const counts=[1,2,3,2,1];let F=0;for(let i=0;i<5;i++)for(let j=0;j<5;j++)F+=counts[i]*counts[j]*overlaps[Math.abs(i-j)]/81;const mean=sum(f.map((x,i)=>i*x*x)),QFI=4*sum(f.map((x,i)=>(i-mean)**2*x*x));assert(Math.abs(overlaps[1]-Math.cos(pi/(N+1)))<1e-12,"sine shift");return {N,total_dimension:N+4,F_ent:F,infidelity:1-F,QFI,scaled_error:(1-F)*(N+1)**2,shift_overlaps:overlaps,erasure_replacement_F:19/81}});
// 4. SU2_4^4 -> A2^4 -> E8 branching. Complex S check via real-imag arithmetic.
const B=[[1,0,0],[0,0,0],[0,1,1],[0,0,0],[1,0,0]], S=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>Math.sin((i+1)*(j+1)*pi/6)/Math.sqrt(3)));
let serr=0;for(let i=0;i<5;i++)for(let j=0;j<3;j++){let l=sum(S[i].map((x,k)=>x*B[k][j])),re=sum(B[i].map((x,k)=>x*Math.cos(2*pi*k*j/3)/Math.sqrt(3))),im=sum(B[i].map((x,k)=>x*Math.sin(2*pi*k*j/3)/Math.sqrt(3)));serr=Math.max(serr,Math.hypot(l-re,im))}
const T=tup(2).map(([a,b])=>[a,b,mod(a+b),mod(a-b)]), parent=tup(4,5), br=parent.map(j=>sum(T.map(c=>j.reduce((p,x,i)=>p*B[x][c[i]],1)))), dims=[1,Math.sqrt(3),2,Math.sqrt(3),1];let err=0,twist=0;for(let i=0;i<parent.length;i++){let a=parent[i], v=sum(parent.map((b,j)=>br[j]*a.reduce((p,x,k)=>p*S[x][b[k]],1)));err=Math.max(err,Math.abs(v-br[i]));if(br[i])twist=Math.max(twist,Math.abs(Math.sin(pi*sum(a.map(j=>j*(j+2)/24)))))}
let multiplicities={};for(const x of br)if(x)multiplicities[x]=(multiplicities[x]||0)+1;let dim=sum(parent.map((a,i)=>br[i]*a.reduce((p,x)=>p*dims[x],1)));assert(serr<1e-12&&err<1e-12&&twist<1e-12&&Math.abs(dim-144)<1e-12,"modular extension");
const topology={single_S_intertwiner_residual:serr,composed_S_residual:err,T_residual:twist,branching_multiplicities:multiplicities,algebra_dimension:dim,parent_total_quantum_dimension:144,chiral_c:8,branching:parent.map((j,i)=>[j,br[i]]).filter(x=>x[1])};
// 5. Microscopic Golay virtual interactions with explicit check-energy denominators.
const gcd=(a,b)=>b?gcd(b,a%b):a, fracAdd=(a,b)=>{let n=a[0]*b[1]+a[1]*b[0],d=a[1]*b[1],g=gcd(n,d);return [n/g,d/g]};
const perm=a=>a.length===0?[[]]:a.flatMap((v,i)=>perm(a.filter((_,j)=>j!==i)).map(t=>[v,...t]));
function coeff(rep){const support=rep.map((x,i)=>x?i:-1).filter(i=>i>=0);let f=[0n,1n];for(const p of perm(support)){let e=Array(11).fill(0),den=1n;for(const i of p.slice(0,-1)){e[i]=rep[i];const k=wt(syndrome(e));assert(k>0,"intermediate gap");den*=BigInt(k)}f=fracAdd(f,[1n,den])}return f}
const coeffs=reps.map(coeff), total=coeffs.reduce(fracAdd,[0n,1n]), range=coeffs.map(([a,b])=>Number(a)/Number(b));const chosen=coeffs[0], pair=[chosen[0],chosen[1]*16n], g=gcd(...pair);
const virtual={check_basis:checks,chosen_rep:reps[0],chosen_support:blocks[0],coefficient_chosen:chosen.map(String),coefficient_two_block_matched:pair.map(x=>String(x/g)),all_66_coefficients_sum:total.map(String),range:[Math.min(...range),Math.max(...range)],order:5,paths_per_support:120,physical_pair_order:5,dispersion_FCC:"E(k)=mu-4t(cos kx cos ky+cos ky cos kz+cos kz cos kx), first-order one-particle projection of clock model"};
// 6. Gauge-flux control: exact Z3 star edge encoding, one-link X vs full product Z.
const flux=tup(4).map(e=>[e,mod(sum(e))]);assert([0,1,2].every(q=>flux.filter(x=>x[1]===q).length===27),"Gauss sectors");const flux_result={links:4,sector_dimension:27,logical_X_minimum_weight:1,logical_Z_minimum_weight:4,one_link_classical_charge_information:0,one_link_quantum_erasure_correctable:false};
return {holography:{generated_tiles:tiles.length,one_ring:one,three_ring:three},mathieu:{designs,syndrome_spectra:spectra},clock,topology,virtual,flux:flux_result};
}
console.log(JSON.stringify(campaign(),null,2));
