function higher(){
 const ok=(x,s)=>{if(!x)throw Error(s)},q=3,n=6,m=3,mod=x=>(x%3+3)%3,co=x=>Array.from({length:n},(_,i)=>Math.floor(x/3**i)%3),en=v=>v.reduce((s,x,i)=>s+mod(x)*3**i,0);
 const dot=(x,y)=>mod(x.reduce((s,a,i)=>s+a*y[i],0)),Q=x=>mod(x[0]*x[3]+x[1]*x[4]+x[2]*x[5]);
 let spaces=[];function pivots(p,start){if(p.length===m){let a=Array.from({length:m},(_,i)=>Array.from({length:n},(_,j)=>+(j===p[i]))),free=[];for(let i=0;i<m;i++)for(let j=p[i]+1;j<n;j++)if(!p.includes(j))free.push([i,j]);function fill(k){if(k===free.length){spaces.push(a.map(v=>v.slice()));return}let [i,j]=free[k];for(let x=0;x<q;x++){a[i][j]=x;fill(k+1)}}fill(0);return}for(let i=start;i<=n-m+p.length;i++)pivots([...p,i],i+1)}pivots([],0);ok(spaces.length===33880,"subspaces");
 function canon(a){a=a.map(v=>v.slice());let r=0;for(let j=0;j<n&&r<a.length;j++){let i=a.findIndex((v,k)=>k>=r&&v[j]);if(i<0)continue;[a[i],a[r]]=[a[r],a[i]];let c=a[r][j];a[r]=a[r].map(x=>mod(x*c));for(let k=0;k<a.length;k++)if(k!==r&&a[k][j]){let c=a[k][j];a[k]=a[k].map((x,l)=>mod(x-c*a[r][l]))}r++}return a.slice(0,r).map(en).join(",")}
 let quad=spaces.filter(a=>a.every(x=>Q(x)===0)&&a.every((x,i)=>a.slice(i+1).every(y=>Q(x.map((z,j)=>mod(z+y[j])))===0)));ok(quad.length===80,"quad");
 const keyset=new Set(quad.map(canon)),step=x=>{let t=x[5];return [mod(-2*t),mod(x[0]-t),x[1],x[2],x[3],x[4]]}; // x^6+x+2, primitive from earlier certificate
 let a=Array.from({length:3},(_,i)=>Array.from({length:6},(_,j)=>+(i===j))),orb=[];for(let i=0;i<364;i++){orb.push(a.map(x=>x.slice()));a=a.map(step)}ok(new Set(orb.map(canon)).size===364&&canon(a)===canon(orb[0]),"orbit");
 const orbitSet=new Set(orb.map(canon)),overlap=quad.filter(a=>orbitSet.has(canon(a))).length;
 // Orthogonal cycle under ordinary dot polarity: every four-space check has an even number of generators because dual Q is equivalent via swapping blocks.
 let lower=new Map();const lines2=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let a=[Array(3).fill(0),Array(3).fill(0)];a[0][i]=1;a[1][j]=1;let free=[];for(let k=0;k<2;k++)for(let l=[i,j][k]+1;l<3;l++)if(l!==i&&l!==j)free.push([k,l]);function f(t){if(t===free.length){lines2.push(a.map(x=>x.slice()));return}let [k,l]=free[t];for(let u=0;u<3;u++){a[k][l]=u;f(t+1)}}f(0)}
 ok(lines2.length===13,"13 lower");for(let u of quad)for(let l of lines2){let w=l.map(v=>Array.from({length:n},(_,j)=>mod(v.reduce((s,x,i)=>s+x*u[i][j],0))));let k=canon(w);lower.set(k,(lower.get(k)||0)+1)}ok([...lower.values()].every(x=>x===2),"cycle");
 // Find odd intersection with another cycle under deterministic elementary GL walks. Such a cycle is also upper-check cycle by polarity.
 let B=quad.map(x=>x.map(y=>y.slice())),witness=null,seq=[],hist={};let seed=173;
 function rand(k){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%k}
 for(let t=0;t<500;t++){let i=rand(6),j=rand(5);if(j>=i)j++;let c=1+rand(2);seq.push([i,j,c]);B=B.map(a=>a.map(x=>x.map((v,k)=>k===j?mod(v+c*x[i]):v)));
 let k=B.filter(a=>keyset.has(canon(a))).length;hist[k]=(hist[k]||0)+1;if(k%2){witness={intersection:k,transvections:seq.slice(),cycle:B.map(canon)};break}}
 ok(witness,"nonboundary");
 // Search translates of chosen quadric cycle across Singer and GL transformations for mixed support.
 let best={overlap,cycle:quad.map(canon),transvections:[]};B=quad.map(x=>x.map(y=>y.slice()));seq=[];
 for(let t=0;t<500;t++){let i=rand(6),j=rand(5);if(j>=i)j++;let c=1+rand(2);seq.push([i,j,c]);B=B.map(a=>a.map(x=>x.map((v,k)=>k===j?mod(v+c*x[i]):v)));let k=B.filter(a=>orbitSet.has(canon(a))).length;if(k>best.overlap)best={overlap:k,cycle:B.map(canon),transvections:seq.slice()}}
 return {ambient:spaces.length,quadricWeight:quad.length,lowerChecks:lower.size,lowerMultiplicity:[...new Set(lower.values())],originalOrbitOverlap:overlap,oddPair:witness,searchHistogram:hist,bestMixed:best};
}
console.log(JSON.stringify(higher(),null,2));
