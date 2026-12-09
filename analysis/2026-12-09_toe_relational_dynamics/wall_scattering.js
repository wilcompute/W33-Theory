function wall(){
 const ck=(x,m)=>{if(!x)throw Error(m)},bin=[1,4,6,4,1],phases=[];
 for(let m of [-9,-7,-5,-3,-1,1]){let degree=bin.reduce((s,b,j)=>s+(m+2*j>0?(-1)**j*b:0),0);phases.push({m,degree});}
 ck(phases.map(x=>x.degree).join()==="0,1,-3,3,-1,0","degree");
 // Wilson mass in 4D: d=(sin k1,..,sin k4,m+sum(1-cos k_i)).
 // Open fourth direction q=tI-S, t=m+1+sum spatial (1-cos k_i).
 function smallest(t,L){let diag=Array.from({length:L},(_,j)=>t*t+(j===L-1?0:1));function count(x){let d=diag[0]-x,n=Number(d<0);for(let j=1;j<L;j++){if(Math.abs(d)<1e-24)d=-1e-24;d=diag[j]-x-t*t/d;n+=Number(d<0);}return n;}let lo=0,hi=(1+Math.abs(t))**2;for(let i=0;i<90;i++){let m=(lo+hi)/2;if(count(m))hi=m;else lo=m;}return Math.sqrt(Math.max(0,(lo+hi)/2));}
 let rows=[];for(let t of [.25,.4,.7,1.2])for(let L of [4,8,12,16]){let N=Math.sqrt(Array.from({length:L},(_,i)=>t**(2*i)).reduce((s,x)=>s+x,0)),a=Array.from({length:L},(_,i)=>t**i/N),b=[...a].reverse(),res=Math.abs(t**L/N),qa=a.map((x,j)=>t*x-(j+1<L?a[j+1]:0)),qTb=b.map((x,j)=>t*x-(j?b[j-1]:0));ck(Math.abs(Math.hypot(...qa)-res)<1e-12&&Math.abs(Math.hypot(...qTb)-res)<1e-12,"transfer");let s=smallest(t,L);ck(s<=res+1e-8,"bound");rows.push({t,L,trialResidual:res,smallestSingular:s,firstLayerProbability:1/N**2,oppositeChiralities:[1,-1]});}
 return {phases,rows,scope:"degree orientation of normalized 4D Wilson symbol, sign convention specified by north-pole chart; open slab transfer mode trial bound, numerical smallest singular value may lose accuracy below sqrt machine epsilon. Two boundaries, no interacting mirror removal or observed SM spectrum."};
}
function scattering(){
 const ck=(x,m)=>{if(!x)throw Error(m)},c=(a,b=0)=>[a,b],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],div=(a,b)=>mul(a,[b[0]/(b[0]**2+b[1]**2),-b[1]/(b[0]**2+b[1]**2)]),norm=a=>a[0]**2+a[1]**2,ex=k=>[Math.cos(k),Math.sin(k)],sub=(a,b)=>add(a,b.map(x=>-x));
 let rows=[],max=0;for(let g of [-2,-.5,.5,2])for(let k of [.25,1,2])for(let a of [1/4,1/8,1/16,1/32,1/64]){let J=1/a**2,V=g/a,p=k*a,s=2*J*Math.sin(p),t=div(c(0,s),c(-V,s)),r=sub(t,c(1)),E=-2*J*Math.cos(p),psi0=t,psi1=mul(t,ex(p)),psiM=add(ex(-p),mul(r,ex(p))),lhs=add(add(psi1,psiM).map(x=>-J*x),psi0.map(x=>V*x)),err=Math.hypot(...sub(lhs,psi0.map(x=>E*x)));max=Math.max(max,err);ck(Math.abs(norm(t)+norm(r)-1)<1e-12&&err<1e-9,"scattering");let cont=4*k*k/(4*k*k+g*g);rows.push({g,k,a,T:norm(t),continuum:cont,error:Math.abs(norm(t)-cont),phase:Math.atan2(t[1],t[0])});}
 let bound=[-.5,.5,-2,2].map(g=>{let a=1/32,J=1/a**2,V=g/a;return {g,energyFromBandBottom:2*J+Math.sign(V)*Math.sqrt(4*J*J+V*V),continuumAttractiveBound:g<0?-g*g/4:null};});
 return {checks:rows.length,maxMatchingResidual:max,rows,bound,scope:"single particle 1D nearest-neighbor lattice delta impurity, not electromagnetic or relativistic scattering; g freely supplied. Transmission alone cannot distinguish +/-g, phase and bound state can."};
}
console.log(JSON.stringify({wall:wall(),scattering:scattering()},null,2));
