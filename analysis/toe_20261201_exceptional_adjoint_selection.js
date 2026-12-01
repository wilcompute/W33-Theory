const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),ok=(v,m)=>{if(!v)throw Error(m)},key=x=>x.join(","),sub=(a,b)=>a.map((v,i)=>v-b[i]),add=(a,b)=>a.map((v,i)=>v+b[i]),W=C.weights,R=new Map;for(let a of W)for(let b of W){let r=sub(a,b);if(dot(r,r)===8)R.set(key(r),r)}
const roots=[...R.values()],Y=[2,2,2,-3,-3,0,0,0],sing=[10,11],index=new Set(W.map(key)),support=i=>new Set(C.triples.filter(x=>x.t.includes(i)).flatMap(x=>x.t.filter(j=>j!==i))),P=sing.map(support),common=[...P[0]].filter(i=>P[1].has(i));ok(common.length===5&&P.every(x=>x.size===10),"projector");ok(!C.triples.some(x=>sing.every(i=>x.t.includes(i))),"polarization");
const evalY=common.map(i=>dot(W[i],Y)/2);ok(evalY.length===5&&sum(evalY)===0,"trace");
const gram=I(2).map(i=>I(2).map(j=>{let x=W[sing[i]],y=W[sing[j]],p=x.map((v,k)=>k<5?v/2:sum(x.slice(5))/6),q=y.map((v,k)=>k<5?v/2:sum(y.slice(5))/6);return dot(p,q)}));let a=gram[0][0],b=gram[1][1],c=gram[0][1],cart=[(a+b-Math.hypot(a-b,2*c))/2,(a+b+Math.hypot(a-b,2*c))/2];
let rootsMass=[];for(let r of roots)if(r.find(Boolean)>0){let scalar=sum(sing.map(i=>+(index.has(key(add(W[i],r)))||index.has(key(sub(W[i],r))))))/2,adj=(dot(r,Y)/2)**2;rootsMass.push({root:r,scalar,adj})}
function hist(a){let h={};for(let x of a){let k=x.toFixed(8);h[k]=(h[k]||0)+1}return h}
let masses=[.01,.1,1,10].map(t=>({adjoint_weight:t,spectrum:hist([...Array(4).fill(0),...cart,...rootsMass.flatMap(r=>Array(2).fill(r.scalar+t*r.adj))])}));ok(masses.every(m=>m.spectrum["0.00000000"]===12),"SM rank");
const patterns=[];for(let m of [1,2]){let n=5-m,a=Math.sqrt(n/(5*m)),b=-Math.sqrt(m/(5*n)),p=[...Array(m).fill(a),...Array(n).fill(b)],quart=sum(p.map(x=>x**4));patterns.push({multiplicities:[m,n],eigenvalues:p,quartic:quart})}patterns.push({multiplicities:[2,1,2],eigenvalues:[-.5,-.5,0,.5,.5],quartic:.25});
const min=patterns[1],p=min.eigenvalues,lambda=2*(p[0]**2+p[0]*p[4]+p[4]**2),hess=p.map(x=>12*x*x-2*lambda);
const r=[];let rand=12345678;function rnd(){rand=(1664525*rand+1013904223)>>>0;return rand/2**32}let smallest=Infinity;for(let i=0;i<100000;i++){let v=I(5).map(()=>rnd()-.5),m=sum(v)/5;v=v.map(x=>x-m);let norm=Math.sqrt(dot(v,v));let q=sum(v.map(x=>(x/norm)**4));smallest=Math.min(smallest,q);ok(q>=7/30-1e-12,"quartic inequality")}
return {rank_one_projector_supports:P.map(s=>[...s]),intersection:common,intersection_hypercharge:evalY,cartan_gram:gram,root_masses:rootsMass,joint_mass_spectra:masses,adjoint_minimization:{patterns,min_quartic:7/30,min_tangent_eigenvalues:[hess[0],hess[2],hess[2]],random_trials:100000,random_min:smallest}}
}
console.log(JSON.stringify(run(C),null,2));
