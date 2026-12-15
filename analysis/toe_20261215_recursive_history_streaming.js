// Exact temporal Fourier slices, parity memory, palindromic spin constraint,
// stabilizer resource streaming width and filtered exceptional cubic.
const assert=(x,m)=>{if(!x)throw Error(m)},m=x=>(x%3+3)%3;
const V=n=>Array.from({length:3**n},(_,i)=>Array.from({length:n},(_,j)=>Math.floor(i/3**j)%3));
const key=a=>a.join(''),I=[1,0,0,1],mat=(a,b)=>[m(a[0]*b[0]+a[1]*b[2]),m(a[0]*b[1]+a[1]*b[3]),m(a[2]*b[0]+a[3]*b[2]),m(a[2]*b[1]+a[3]*b[3])],act=(a,v)=>[m(a[0]*v[0]+a[1]*v[1]),m(a[2]*v[0]+a[3]*v[1])],trans=a=>[a[0],a[2],a[1],a[3]],add=(a,b)=>a.map((x,i)=>m(x+b[i])),neg=a=>a.map(x=>m(-x));
const all=V(4).filter(a=>m(a[0]*a[3]-a[1]*a[2])===1),Q=all.filter(a=>key(mat(mat(a,a),mat(a,a)))===key(I)),nz=V(2).filter(a=>a.some(Boolean));
function histories(){
 assert(Q.length===8,'Q8');
 const covers=[];
 for(let n=2;n<=5;n++){
  let set=new Set(),settings=0;
  function rec(g){if(g.length===n-1){settings++;for(const u of nz){let a=u,c=[u];for(const M of g){a=act(trans(M),a);c.unshift(a)}let k=c.flat().join('');assert(!set.has(k),'duplicate full support Fourier');set.add(k)}return}for(const M of Q)rec([...g,M])}
  rec([]);assert(set.size===8**n&&settings===8**(n-1),'coverage');
  covers.push({intervals:n,settings,fullSupportCharacters:set.size,allNonconstant:9**n-1,blindCharacters:9**n-1-set.size});
 }
 // Pairwise independent 3-error history c=-a-b, and iid comparator.
 const pair=[new Set(),new Set(),new Set()];for(const a of V(2))for(const b of V(2)){let c=neg(add(a,b));pair[0].add(key([...a,...b]));pair[1].add(key([...a,...c]));pair[2].add(key([...b,...c]))}
 assert(pair.every(s=>s.size===81),'pairwise independent');
 let echo=0,uniform=0;const hist=[];
 for(const M of Q)for(const N of Q){let h=Array(9).fill(0);
  for(const a of V(2))for(const b of V(2)){const c=neg(add(a,b)),z=add(c,act(N,add(b,act(M,a))));h[z[0]+3*z[1]]++}
  if(h[0]===81)echo++;else{assert(h.every(x=>x===9),'uniform');uniform++}
  hist.push({M,N,counts:h})
 }
 assert(echo===1&&uniform===63,'echo');
 // reconstruct a nontrivial seeded integer distribution from Fourier slice counts (complex roots via real pair).
 const weights=V(4).map((v,i)=>(i*i+7*i+3)%17+1),sum=weights.reduce((a,b)=>a+b,0),p=weights.map(x=>x/sum),coeff=new Map(),freq=V(4);
 const dot=(a,b)=>m(a.reduce((s,x,i)=>s+x*b[i],0));
 function get(h,u){let re=0,im=0;for(let j=0;j<9;j++){let d=dot(u,[j%3,Math.floor(j/3)]);re+=h[j]*(d===0?1:-.5);im+=h[j]*(d===0?0:d===1?Math.sqrt(3)/2:-Math.sqrt(3)/2)}return [re,im]}
 const marginal=[Array(9).fill(0),Array(9).fill(0)];for(let i=0;i<81;i++){let a=freq[i].slice(0,2),b=freq[i].slice(2);marginal[0][a[0]+3*a[1]]+=p[i];marginal[1][b[0]+3*b[1]]+=p[i]}
 coeff.set('0000',[1,0]);for(const u of nz){coeff.set(key([...u,0,0]),get(marginal[0],u));coeff.set(key([0,0,...u]),get(marginal[1],u))}
 for(const M of Q){let h=Array(9).fill(0);for(let i=0;i<81;i++){let a=freq[i].slice(0,2),b=freq[i].slice(2),z=add(b,act(M,a));h[z[0]+3*z[1]]+=p[i]}for(const u of nz)coeff.set(key([...act(trans(M),u),...u]),get(h,u))}
 let err=0;for(let i=0;i<81;i++){let s=0;for(const f of freq){let [a,b]=coeff.get(key(f)),d=dot(f,freq[i]);s+=a*(d===0?1:-.5)+b*(d===0?0:d===1?Math.sqrt(3)/2:-Math.sqrt(3)/2)}err=Math.max(err,Math.abs(s/81-p[i]))}
 assert(err<1e-12,'reconstruction');
 return {covers,echo,uniform,hist,reconstructionMaxError:err,coefficientCount:coeff.size}
}
function spin(){
 const mult=(a,b)=>[a[0]*b[0]-a.slice(1).reduce((s,x,i)=>s+x*b[i+1],0),a[0]*b[1]+b[0]*a[1]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]+b[0]*a[2]+a[3]*b[1]-a[1]*b[3],a[0]*b[3]+b[0]*a[3]+a[1]*b[2]-a[2]*b[1]];
 const R=(i,t)=>[Math.cos(t/2),...[0,1,2].map(j=>i===j?Math.sin(t/2):0)];
 let err=0,axis=0,checks=0;for(let i=-8;i<=8;i++)for(let j=-8;j<=8;j++)for(let l=-8;l<=8;l++){
 let k=[i,j,l].map(x=>x*Math.PI/8),[x,y,z]=k.map(x=>x/2),q=[Math.cos(x)*Math.cos(y)*Math.cos(z),Math.sin(x)*Math.cos(y)*Math.cos(z),Math.sin(y)*Math.cos(z),Math.sin(z)];
 let u=[R(0,k[0]/2),R(1,k[1]/2),R(2,k[2]),R(1,k[1]/2),R(0,k[0]/2)].reduce(mult);
 err=Math.max(err,...q.map((x,i)=>Math.abs(x-u[i])));let v=[0,...q.slice(1)],conj=[q[0],...q.slice(1).map(x=>-x)],b=mult(mult(q,v),conj);axis=Math.max(axis,...b.map((x,i)=>Math.abs(x-v[i])));checks++}
 assert(err<1e-12&&axis<1e-12,'axis');
 const nodes=V(3).filter(v=>v.every(x=>x<2)).map(v=>({kOver2Pi:v,spinHalfSquaredJacobianSign:(-1)**v[1]}));assert(nodes.reduce((s,x)=>s+x.spinHalfSquaredJacobianSign,0)===0,'mirror');
 return {checks,maxQuaternionError:err,maxAxisError:axis,nodes,flux:[0,Math.PI/6,Math.PI/2,Math.PI,2*Math.PI/3].map(phi=>({phi,covariantCommutatorNorm:2*Math.abs(Math.sin(phi/2))}))}
}
function rank(A){let r=0;for(let j=0;j<(A[0]?.length||0);j++){let i=r;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[i],A[r]]=[A[r],A[i]];let t=A[r][j];for(let k=j;k<A[r].length;k++)A[r][k]=m(A[r][k]*t);for(let h=r+1;h<A.length;h++){let t=A[h][j];if(t)for(let k=j;k<A[h].length;k++)A[h][k]=m(A[h][k]-t*A[r][k])}r++;if(r===A.length)break}return r}
function resource(){
 const n=20,gs=Array.from({length:n},(_,i)=>({x:Array(n).fill(0),z:Array.from({length:n},(_,j)=>+(i===j))}));
 const F=(i,inv=false)=>{for(const g of gs){let x=g.x[i],z=g.z[i];g.x[i]=m(inv?z:-z);g.z[i]=m(inv?-x:x)}};
 const SUM=(i,j)=>{for(const g of gs){g.x[j]=m(g.x[j]+g.x[i]);g.z[i]=m(g.z[i]-g.z[j])}};
 const CZ=(i,j,s=1)=>{for(const g of gs){g.z[i]=m(g.z[i]+s*g.x[j]);g.z[j]=m(g.z[j]+s*g.x[i])}};
 F(0);F(5);SUM(0,10);SUM(5,15);CZ(10,15);
 for(let b=0;b<4;b++){let k=b*5;for(let i=1;i<5;i++)SUM(k,k+i);for(let i=0;i<5;i++)F(k+i,b<2);for(let i=0;i<5;i++)CZ(k+i,k+(i+1)%5,b<2?-1:1)}
 assert(rank(gs.map(g=>[...g.x,...g.z]))===20,'rank');
 const memo=new Map([[0,0],[(1<<20)-1,0]]),full=(1<<20)-1;
 function S(mask){if(memo.has(mask))return memo.get(mask);let ix=Array.from({length:n},(_,i)=>i).filter(i=>mask>>i&1);let r=rank(gs.map(g=>ix.flatMap(i=>[g.x[i],g.z[i]])))-ix.length;assert(r>=0&&r<=Math.min(ix.length,n-ix.length),'entropy');memo.set(mask,r);memo.set(full^mask,r);return r}
 function evalOrder(order){let mask=0;let widths=order.map(i=>S(mask|=1<<i));return {order,widths,max:Math.max(...widths)}}
 let examples=[evalOrder(Array.from({length:n},(_,i)=>i)),evalOrder([0,1,2,3,4,10,11,12,13,14,5,6,7,8,9,15,16,17,18,19]),evalOrder(Array.from({length:n},(_,i)=>5*(i%4)+Math.floor(i/4)))];
 let beam=[{mask:0,path:[],max:0,total:0}];for(let k=0;k<n;k++){let candidates=new Map();for(const b of beam)for(let j=0;j<n;j++)if(!(b.mask>>j&1)){let mask=b.mask|1<<j,w=S(mask),v={mask,path:[...b.path,j],max:Math.max(b.max,w),total:b.total+w},o=candidates.get(mask);if(!o||v.max<o.max||v.max===o.max&&v.total<o.total)candidates.set(mask,v)}beam=[...candidates.values()].sort((a,b)=>a.max-b.max||a.total-b.total||a.mask-b.mask).slice(0,64)}
 const best=evalOrder(beam[0].path);examples.push(best);
 // Any 2 physical coordinates in a block maximally mixed (distance3 code); any 3 in same block also maximally mixed for logical maximally mixed, since no weight<=3 stabilizers of graph code. Prove global all triples via exact enumeration.
 let low=3,triples=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){low=Math.min(low,S((1<<i)|(1<<j)|(1<<k)));triples++}
 return {examples,beamWidth:64,cachedCuts:memo.size,allTripleMinimumEntropy:low,triples,optimal:best.max===low,tableau:gs}
}
function cubic(){
 // F=z*(xy+A*y²+B*xz+C*yz+D*z²). Filter-preserving change to x'y'z+κz³.
 let checks=0;for(const [A,B,C,D] of V(4))for(const [x,y,z] of V(3)){
  let Y=m(y+B*z),X=m(x+A*Y+(C-2*A*B)*z),K=m(D+A*B*B-C*B);
  assert(m(z*(x*y+A*y*y+B*x*z+C*y*z+D*z*z))===m(z*(X*Y+K*z*z)),'normal form');checks++;
 }
 // determinant polynomial of symmetric slice from F coefficients, use integer arithmetic outside characteristic 3.
 let det=(a)=>a[0]*(a[4]*a[8]-a[5]*a[7])-a[1]*(a[3]*a[8]-a[5]*a[6])+a[2]*(a[3]*a[7]-a[4]*a[6]);
 let dchecks=0;for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)for(let z=-3;z<=3;z++)for(let k=-3;k<=3;k++){assert(det([0,z,y,z,0,x,y,x,6*k*z])===2*x*y*z-6*k*z**3,'Hessian');dchecks++}
 return {checks,dchecks,normalForm:'xyz+κz³',kappa:'D+A B²-C B',hessianDet:'2xyz-6κz³',scope:'filtration-adapted cohomology basis; actual κ and HYM metric not computed'}
}
function main(){return {histories:histories(),spin:spin(),resource:resource(),cubic:cubic()}}

console.log(JSON.stringify(main(),null,2));
