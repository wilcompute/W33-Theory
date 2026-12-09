function localSyzygies(){
const R=n=>Array.from({length:n},(_,i)=>i),pairs=[[0,0],[1,1],[2,2],[0,1],[0,2],[1,2]],assert=(x,m)=>{if(!x)throw Error(m||"assert")};let out=[];
for(let p of [3,5,7,11]){let mod=x=>(x%p+p)%p,dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),rank=cols=>{let piv=new Map();for(let v of cols){let a=v.slice().map(mod);for(let i=0;i<a.length;i++)if(a[i]){let b=piv.get(i);if(!b){let z=R(p).find(x=>mod(x*a[i])===1);piv.set(i,a.map(x=>mod(x*z)));break}let z=a[i];a=a.map((x,j)=>mod(x-z*b[j]))}}return piv.size},det=A=>mod(A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]));let n=0,nulls=0,noncommute=0;
for(let q of R(p**3).slice(1).map(n=>[n%p,Math.floor(n/p)%p,Math.floor(n/p**2)])){let q2=dot(q,q),c=pairs.map(([i,j])=>mod(i===j?q[i]**2-q2:2*q[i]*q[j])),G=R(3).map(a=>pairs.map(([i,j])=>mod(q[i]*+(j===a)+q[j]*+(i===a)))),X=[],Z=[];
for(let a of R(6))for(let b=a+1;b<6;b++)X.push(R(6).map(i=>i===a?c[b]:i===b?mod(-c[a]):0));
for(let a of R(6))for(let b=a+1;b<6;b++)for(let d=b+1;d<6;d++)for(let e=d+1;e<6;e++){let S=[a,b,d,e],z=R(6).map(()=>0);for(let i of R(4))z[S[i]]=mod((-1)**i*det(G.map(row=>S.filter((_,j)=>j!==i).map(j=>row[j]))));Z.push(z)}
assert(X.every(v=>dot(c,v)===0)&&Z.every(v=>G.every(g=>dot(v,g)===0)));assert(rank(G)===3&&rank(X)===5&&rank(Z)===3&&rank([c,...Z])===3);let pairing=X.map(x=>Z.map(z=>dot(x,z)));assert(rank(pairing)===2);n++;nulls+=+(q2===0);noncommute+=pairing.flat().filter(Boolean).length}
out.push({p,n,nulls,physicalXrank:2,physicalZrank:2,pairingRank:2,nonzeroPairings:noncommute})}
return out}
console.log(JSON.stringify(localSyzygies(),null,2));
