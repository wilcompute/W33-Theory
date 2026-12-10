"use strict";
function verify(){
 const assert=(b,m)=>{if(!b)throw Error(m)},out={};
 const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
 const bin=(n,k)=>{let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z};
 const rat=(a,b)=>{let g=gcd(a,b);return [String(a/g),String(b/g)]};
 const pop=x=>{let c=0;while(x){x&=x-1;c++}return c};
 const pb=x=>{let c=0;while(x){x&=x-1n;c++}return c};
 out.winding=[];
 for(let L=3;L<=14;L++){
 let den=1n;for(let j=2;j<=2*Math.floor(L/2);j+=2)den=lcm(den,BigInt(j));
 let N=1<<L,w=Array(N).fill(0n);w[0]=1n;let checks=0;
 for(let s=1;s<N-1;s++){
 let d=pop(s^(((s<<1)&(N-1))|(s>>(L-1))));assert(d>0&&d%2===0,"syndrome");
 let v=0n;for(let j=0;j<L;j++)if(s&(1<<j))v+=w[s^(1<<j)];w[s]=v*(den/BigInt(d));checks++;
 // Factorized Catalan prediction for each subset, not just the final loop.
 let j=0;while(s&(1<<j))j++;let runs=[],r=0;
 for(let t=1;t<=L;t++){if(s&(1<<((j+t)%L)))r++;else if(r){runs.push(r);r=0}}
 let cat=1n;for(const k of runs)cat*=bin(2*k,k)/BigInt(k+1);
 let size=pop(s);assert(w[s]*2n**BigInt(size)===cat*den**BigInt(size),"Catalan factorization");
 }
 let v=0n;for(let j=0;j<L;j++)v+=w[(N-1)^(1<<j)];let D=den**BigInt(L-1);
 assert(v*2n**BigInt(L-1)===bin(2*L-2,L-1)*D,"central binomial");
 out.winding.push({L,subset_checks:checks,coefficient:rat(v,D),three_torus_coefficient:rat(v*BigInt(L*L),D)});
 }
 function rank(rows){const piv=new Map();for(let x of rows){while(x){let k=x.toString(2).length-1;if(piv.has(k))x^=piv.get(k);else{piv.set(k,x);break}}}return piv.size}
 out.toric=[];
 for(const L of [3,4,5,6]){
 let V=L**3,idx=(x,y,z)=>((x+L)%L)*L*L+((y+L)%L)*L+(z+L)%L,edge=(x,d)=>1n<<BigInt(3*x+d),stars=Array(V).fill(0n),faces=[];
 for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++){
 let p=idx(x,y,z),nb=[idx(x+1,y,z),idx(x,y+1,z),idx(x,y,z+1)];
 for(let d=0;d<3;d++){stars[p]^=edge(p,d);stars[nb[d]]^=edge(p,d)}
 for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)faces.push(edge(p,i)^edge(nb[i],j)^edge(nb[j],i)^edge(p,j));
 }
 assert(stars.every(s=>faces.every(f=>pb(s&f)%2===0)),"CSS");
 let rx=rank(stars),rz=rank(faces);assert(3*V-rx-rz===3,"logical count");out.toric.push({L,n:3*V,rx,rz,k:3,commutation_checks:stars.length*faces.length});
 }
 const e8=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let s of [-2,2])for(let t of [-2,2]){let v=Array(8).fill(0);v[i]=s;v[j]=t;e8.push(v)}
 for(let b=0;b<256;b++)if(pop(b)%2===0)e8.push(Array.from({length:8},(_,j)=>(b>>j&1)?-1:1));
 assert(e8.length===240,"E8");
 const golay=[],g=(1<<11)|(1<<9)|(1<<7)|(1<<6)|(1<<5)|(1<<1)|1;
 for(let m=0;m<4096;m++){let x=0;for(let j=0;j<12;j++)if(m>>j&1)x^=g<<j;golay.push(x|(pop(x)%2<<23))}
 let wt={};for(let x of golay)wt[pop(x)]=(wt[pop(x)]||0)+1;
 assert(wt[8]===759&&wt[12]===2576&&wt[16]===759&&wt[24]===1,"Golay");
 const agg=new Map();function add(v){let k=v.slice(0,4).join(",");agg.set(k,(agg.get(k)||0)+1)}
 const families=[0,0,0];
 for(let i=0;i<24;i++)for(let j=i+1;j<24;j++)for(let s of [-4,4])for(let t of [-4,4]){let v=Array(24).fill(0);v[i]=s;v[j]=t;add(v);families[0]++}
 for(const x of golay)if(pop(x)===8){let ix=Array.from({length:24},(_,j)=>j).filter(j=>x>>j&1);for(let b=0;b<256;b++)if(pop(b)%2===0){let v=Array(24).fill(0);ix.forEach((j,t)=>v[j]=(b>>t&1)?-2:2);add(v);families[1]++}}
 for(let i=0;i<24;i++)for(const x of golay){add(Array.from({length:24},(_,j)=>(j===i?-3:1)*((x>>j&1)?-1:1)));families[2]++}
 assert(families.join(",")==="1104,97152,98304","Leech count");
 const lr=[...agg].map(([k,w])=>[k.split(",").map(Number),w]),er=e8.map(v=>[v.slice(0,4),1]);
 for(const [v,w] of lr)for(let i=0;i<4;i++){let z=v.slice();z[i]*=-1;assert(agg.get(z.join(","))===w,"Leech projection reflection")}
 function comps(n,k){if(k===1)return [[n]];return Array.from({length:n+1},(_,i)=>comps(n-i,k-1).map(a=>[i,...a])).flat()}
 const df=k=>{let p=1n;for(let i=1;i<=k;i++)p*=BigInt(2*i-1);return p};
 const denom=(n,m)=>Array.from({length:m},(_,i)=>BigInt(n+2*i)).reduce((a,b)=>a*b,1n);
 function mom(rows,ks){let z=0n;for(let [v,w] of rows){let p=BigInt(w);for(let i=0;i<4;i++)p*=BigInt(v[i])**BigInt(2*ks[i]);z+=p}return z}
 function census(rows,n,norm,count,top){let orders=[];for(let m=1;m<=top;m++){let fail=0,first=null,d=denom(n,m);for(let ks of comps(m,4)){let val=mom(rows,ks),rhs=BigInt(count)*BigInt(norm)**BigInt(m)*ks.reduce((p,k)=>p*df(k),1n);if(val*d!==rhs){fail++;if(!first)first={ks,actual:String(val),expected:rat(rhs,d)}}}orders.push({degree:2*m,tests:comps(m,4).length,fail,first})}return orders}
 out.E8_projection=census(er,8,8,240,4);out.Leech_projection=census(lr,24,32,196560,6);
 assert(out.E8_projection.slice(0,3).every(x=>!x.fail)&&out.E8_projection[3].fail>0,"E8");
 assert(out.Leech_projection.slice(0,5).every(x=>!x.fail)&&out.Leech_projection[5].fail>0,"Leech");
 out.Leech={families,projected_distinct:lr.length,zero_multiplicity:agg.get("0,0,0,0"),golay_weights:wt,projection:lr};
 const mul=([a,b],[c,d])=>[a*c+b*d,a*d+b*c+b*d],add2=([a,b],[c,d])=>[a+c,b+d],pow=(x,n)=>{let p=[1n,0n];for(let j=0;j<n;j++)p=mul(p,x);return p};
 function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[x,...p]))}
 const even=p=>p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0)%2===0;
 let r600=[];for(let i=0;i<4;i++)for(let s of [-2n,2n])r600.push(Array.from({length:4},(_,j)=>[i===j?s:0n,0n]));
 for(let b=0;b<16;b++)r600.push(Array.from({length:4},(_,i)=>[(b>>i&1)?-1n:1n,0n]));
 let v=[[0n,0n],[1n,0n],[0n,1n],[-1n,1n]];
 for(let p of perms([0,1,2,3]).filter(even))for(let b=0;b<8;b++)r600.push(p.map(i=>v[i].map(x=>i&&(b>>(i-1)&1)?-x:x)));
 assert(r600.length===120&&new Set(r600.map(x=>x.flat().join(","))).size===120,"600");
 out.cell600=[];
 for(let m=1;m<=6;m++){let fail=0,first=null,d=denom(4,m);for(let ks of comps(m,4)){let z=[0n,0n];for(let v of r600)z=add2(z,v.reduce((p,x,i)=>mul(p,pow(x,2*ks[i])),[1n,0n]));let rhs=120n*4n**BigInt(m)*ks.reduce((p,k)=>p*df(k),1n);if(z[0]*d!==rhs||z[1]!==0n){fail++;if(!first)first={ks,actual:z.map(String),expected:rat(rhs,d)}}}out.cell600.push({degree:2*m,tests:comps(m,4).length,fail,first})}
 assert(out.cell600.slice(0,5).every(x=>!x.fail)&&out.cell600[5].fail>0,"600 design");
 // Positive Gaussian-moment product cubature with integer nodes -8,...,8.
 const ww=[["34155697","104857600"],["1349116897","2890137600"],["709011017","4128768000"],["736548019","22708224000"],["57135233","18166579200"],["9248497","59041382400"],["3301019","826579353600"],["2257","42172416000"],["10337","33063174144000"]].map(p=>p.map(BigInt));
 const D=ww.reduce((p,x)=>lcm(p,x[1]),1n),w=ww.map(([a,b])=>a*(D/b));assert(w.every(x=>x>0n),"positive");
 for(let m=0;m<=8;m++)assert(w.reduce((s,x,j)=>s+x*BigInt(j)**BigInt(2*m),0n)*2n**BigInt(m)===D*df(m)*3n**BigInt(m),"Gaussian moment");
 const m9=w.reduce((s,x,j)=>s+x*BigInt(j)**18n,0n);assert(m9*2n**9n!==D*df(9)*3n**9n,"degree18 deviation");
 out.positive_cubature={absolute_node_probabilities:ww.map(p=>p.map(String)),variance:"3/2",nodes:17**4,nonzero_antipodal_channels:(17**4-1)/2,isotropic_even_orders:[2,4,6,8,10,12,14,16],degree18_one_coordinate:rat(m9,D),degree18_gaussian:rat(df(9)*3n**9n,2n**9n)};
 // Chiral CCR dyadic refinement
 const sig=(f,g)=>{let s=0;for(let i=0;i<f.length-1;i++)s+=f[i]*g[i+1]-f[i+1]*g[i];return s};
 function refine(f){let a=[];for(let i=0;i<f.length-1;i++)a.push(2*f[i],f[i]+f[i+1]);a.push(2*f.at(-1));return a}
 out.CCR=[];for(let cells of [4,8,16,32,64]){
 let basis=Array.from({length:cells-1},(_,i)=>Array.from({length:cells+1},(_,j)=>+(j===i+1))),checked=0,local=0;
 for(let f of basis)for(let g of basis){assert(sig(refine(f),refine(g))===4*sig(f,g),"nesting");if(Math.abs(f.indexOf(1)-g.indexOf(1))>=2){assert(sig(f,g)===0,"local");local++}checked++}
 out.CCR.push({cells,coarse_dofs:cells-1,refinement_checks:checked,disjoint_checks:local,symplectic_rank:cells-2});
 }
 const mod=(x,m)=>((x%m)+m)%m,an=q=>({n:q.length,cubic_mod9:mod(q.reduce((s,x)=>s+x**3,0),9),linear_mod3:mod(q.reduce((s,x)=>s+x,0),3)});
 out.family={center27:an(Array(81).fill(1)),center16:an(Array(48).fill(1)),heavy10plus1:an(Array(33).fill(1)),fullE8charged:an([...Array(81).fill(1),...Array(81).fill(-1)]),regular16:an(Array.from({length:16},()=>[0,1,-1]).flat()),decuplet_center:an(Array(10).fill(0)),torus:[]};
 for(let a=0;a<3;a++)for(let b=0;b<3;b++){let c=mod(-a-b,3),q=[a,b,c].map(x=>x===2?-1:x);out.family.torus.push({q,spin16:an(Array.from({length:16},()=>q).flat()),E6_27:an(Array.from({length:27},()=>q).flat())})}
 assert(out.family.center16.cubic_mod9===3&&out.family.heavy10plus1.cubic_mod9===6,"anomaly");
 const ks=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let s of [-1,1]){let v=[0,0,0,0];v[i]=1;v[j]=s;ks.push(v)}
 const eta=[-1,1,1,1],q=v=>v.reduce((s,x,i)=>s+eta[i]*x*x,0),x0=ks.map(q),rankT=ks.filter(v=>v[0]).length;
 assert(rankT===6&&x0.filter(x=>x===0).length===6&&x0.filter(x=>x===2).length===6,"phase");
 out.vacuum={phase_count:12,background_X:x0,time_hessian_rank:rankT,zero_time_kinetic:12-rankT,principal_rank_samples:[[1,0,0,0],[0,1,0,0],[1,1,0,0],[1,2,3,4]].map(p=>({p,rank:ks.filter(k=>k.reduce((s,x,i)=>s+x*eta[i]*p[i],0)!==0).length})),common_null_cone:false};
 return out;
}
console.log(JSON.stringify(verify(),null,2));
