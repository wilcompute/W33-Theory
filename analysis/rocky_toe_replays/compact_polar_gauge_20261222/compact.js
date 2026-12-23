// Exact closure + numerical compact-action comparison.
// Run: node compact_product.js
const N=27360, E=85050, F=70875;
const assert=(x,m)=>{if(!x)throw Error(m)};
assert(N-E+F===13185,"Euler");
function vill(beta,phi) {
 let z=1,num=0,loss=0;
 for(let k=1;k<=1000;k++){let a=2*Math.exp(-k*k/(2*beta)); if(a===0)break;
 z+=a;num+=k*k*a;loss+=a*2*Math.sin(k*phi/2)**2;}
 let negativeLogRatio; if(beta<.25) negativeLogRatio=-Math.log1p(-loss/z); else {let w0=0,wp=0;for(let k=-20;k<=20;k++){w0+=Math.exp(-beta*(2*Math.PI*k)**2/2);wp+=Math.exp(-beta*(phi+2*Math.PI*k)**2/2);} negativeLogRatio=Math.log(w0)-Math.log(wp);} return {stiffness:num/z,negativeLogRatio};
}
const betas=[.01,.02,.05,.1,.5,1,2,10];
const data=betas.map(beta=>({beta,naive_N_beta:N*beta,locked_villain_curvature:N*vill(beta,0).stiffness,locked_villain_pi_cost:N*vill(beta,Math.PI).negativeLogRatio,locked_wilson_pi_cost:2*N*beta}));
assert(data[0].locked_villain_curvature<1.1e-17,"character freeze");
const L=3, D=5; // 4D physical periodic lattice times a periodic three-site test fibre
const comb=(d,k)=>{let o=[];const rec=(s,a)=>{if(a.length===k){o.push(a);return;}for(let i=s;i<d;i++) rec(i+1,a.concat(i));};rec(0,[]);return o;};
function shift(x,i){let y=x.slice();y[i]=(y[i]+1)%L;return y;}
function id(x,a){return x.join('')+':'+a.join('');}
function val(M,x,a){return M.get(id(x,a))||0;}
function allcoords(d){let r=[[]];for(let i=0;i<d;i++)r=r.flatMap(t=>Array.from({length:L},(_,j)=>t.concat(j)));return r;}
function cob(M,k){const out=new Map;for(let x of allcoords(D))for(let a of comb(D,k+1)){let v=0;for(let j=0;j<a.length;j++){const rem=a.filter((_,i)=>i!==j);v+=(j%2?-1:1)*(val(M,shift(x,a[j]),rem)-val(M,x,rem));} if(v)out.set(id(x,a),v);}return out;}
const n=new Map([[id([0,0,0,0,0],[0,1]),1]]);
const dn=cob(n,2),ddn=cob(dn,3);
assert(dn.size===6 && ddn.size===0,'local slip closure');
const ext=[...dn].filter(([k])=>!k.split(':')[1].includes('4'));
assert(ext.length===4,'four exterior cubes');
const mixed=[...dn].filter(([k])=>k.split(':')[1].includes('4'));
assert(mixed.length===2,'two mixed cubes');
// Wilson configuration in units pi/2. Four links trace one oriented plaquette.
const Aw=new Map;
let x=[0,0,0,0,0];
Aw.set(id(x,[0]),1);Aw.set(id(shift(x,0),[1]),1);
Aw.set(id(shift(x,1),[0]),-1);Aw.set(id(x,[1]),-1);
const exactFw=cob(Aw,1);
const principal=new Map;
for(let [k,v] of exactFw){let p=((v+2)%4+4)%4-2;if(p)principal.set(k,p);}
const curr=cob(principal,2);
assert(curr.size===6&&[...curr.values()].every(x=>Math.abs(x)===4),'Wilson monopole charges');
const extFaces=[...principal].filter(([k])=>!k.split(':')[1].includes('4'));
const mixedFaces=[...principal].filter(([k])=>k.split(':')[1].includes('4'));
assert(extFaces.length===20&&mixedFaces.length===8&&[...principal.values()].every(v=>Math.abs(v)===1),'Wilson finite cost');
assert(cob(curr,3).size===0,'Wilson closure');
// Closed lift: identical integer slip on every fibre site gives no mixed flux.
const locked=new Map;for(let j=0;j<L;j++)locked.set(id([0,0,0,0,j],[0,1]),1);
const dlocked=cob(locked,2);
assert(dlocked.size===12&&[...dlocked].every(([k])=>!k.split(':')[1].includes('4')),'locking');
console.log(JSON.stringify({N,E,F, data, local_slip:{external_cubes:ext.length,mixed_cubes_cycle_fibre:mixed.length,closed:ddn.size===0,action_per_beta:2*Math.PI**2},local_wilson:{external_cost_per_beta:extFaces.length,mixed_cost_per_beta_on_degree_2_fibre:mixedFaces.length,current_cells:curr.size,actual_fibre_degree_upper_bound:Math.floor(2*E/N),actual_mixed_cost_per_beta_upper_bound:4*Math.floor(2*E/N)},locked_test_cubes:dlocked.size,locked_Wilson_monopole_lower_bound_per_abs_squared:N/3,Guth_beta_star_upper:1/.168,Guth_per_fibre_beta_threshold:1/(.168*N)},null,2));
// Construct actual Q^+(7,2) singular subspaces from split quadratic form.
const poppar=x=>{let p=0;while(x){p^=1;x&=x-1;}return p;};
const q=x=>poppar((x&15)&(x>>4));
const singular=Array.from({length:255},(_,i)=>i+1).filter(x=>q(x)===0);
let spaces=[[0]],counts=[];
for(let rank=1;rank<=4;rank++){const next=new Map;for(const S of spaces)for(const x of singular){if(S.includes(x))continue;if(S.some(s=>(q(s^x)!==0)))continue;
const T=S.concat(S.map(s=>s^x)).sort((a,b)=>a-b);next.set(T.join(','),T);}counts.push(next.size);if(rank===3)var planes=[...next.values()];spaces=[...next.values()];}
assert(counts.join(',')==='135,1575,2025,270','rank counts');
const ref=spaces[0], family=spaces.map(S=>((Math.log2(S.filter(x=>ref.includes(x)).length)%2)));
assert(family.filter(x=>x===0).length===135&&family.filter(x=>x===1).length===135,'two generator families');
let maxInc=0;
for(let P of planes){const supers=spaces.map((S,i)=>P.every(x=>S.includes(x))?i:-1).filter(i=>i>=0);assert(supers.length===2&&family[supers[0]]!==family[supers[1]],'opposite-family edge');maxInc+=supers.length;}
const b2=BigInt(counts[3])*(2n**6n)-(2n**12n);
assert(b2===13184n&&maxInc===4050,'Steinberg Euler check');
console.log(JSON.stringify({polar_rank_counts:counts,two_maximal_families:[135,135],rank3_edges:maxInc/2,link_A3_spheres:64,D4_spheres:4096,Y0_wedge_S2:Number(b2)}));