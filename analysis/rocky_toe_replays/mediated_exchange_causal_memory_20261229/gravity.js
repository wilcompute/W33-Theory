// exact finite-group compensator and clock-support certificates.
const P=3,n=3,mod=x=>((x%P)+P)%P,idx=(x,n)=>Array.from({length:n},(_,i)=>Math.floor(x/P**i)%P),key=A=>A.join(''),id=Array.from({length:9},(_,i)=>+(i%4===0));
function mul(A,B){return Array.from({length:9},(_,r)=>mod([0,1,2].reduce((v,k)=>v+A[Math.floor(r/3)*3+k]*B[k*3+r%3],0)))}
const gs=[0,1,2].map(i=>{let j=(i+1)%3,M=id.slice();for(let r of[i,j]){M[r*3+i]=mod(M[r*3+i]-1);M[r*3+j]=mod(M[r*3+j]+1)}return M});
let G=[id],lookup=new Map([[key(id),0]]);for(let i=0;i<G.length;i++)for(const A of gs){let x=mul(A,G[i]),k=key(x);if(!lookup.has(k)){lookup.set(k,G.length);G.push(x)}}
if(G.length!==216)throw Error('size');
const act=(A,v)=>Array.from({length:3},(_,i)=>mod([0,1,2].reduce((s,j)=>s+A[i*3+j]*v[j],0)));
const perms=G.map(A=>Array.from({length:27},(_,x)=>act(A,idx(x,3)).reduce((s,y,j)=>s+y*3**j,0)));
if(perms.some(p=>new Set(p).size!==27))throw Error('permutation');
let count=0;for(let g=0;g<G.length;g++)for(const A of gs){let h=lookup.get(key(A)),hg=lookup.get(key(mul(A,G[g])));for(let x=0;x<27;x++){if(perms[h][perms[g][x]]!==perms[hg][x])throw Error('equivariance');count++}}
let fixed=Array(27).fill(-1),orb=[];
for(let i=0;i<27;i++)if(fixed[i]===-1){let S=new Set(perms.map(p=>p[i]));for(let j of S)fixed[j]=orb.length;orb.push(S.size)}
let pairs=new Set(),pairOrbits=0;for(let i=0;i<27;i++)for(let j=0;j<27;j++){let k=27*i+j;if(pairs.has(k))continue;for(let p of perms)pairs.add(27*p[i]+p[j]);pairOrbits++}
// W(x)=ordered SUM chain followed by last Z. On last clock edge, Z support expands across chain.
let supports=[];for(let L=2;L<=12;L++){
 let z=Array(L).fill(0);z[L-1]=1;for(let i=L-2;i>=0;i--)z[i]=mod(z[i]-z[i+1]);
 if(z.some(x=>x===0))throw Error('support');
 supports.push({sites:L,weight:z.filter(x=>x).length,exponent:z});
}
// Explicit finite cyclic connection via monomial operators on 3 qutrits, two SUMs and Z.
const add=(a,b)=>[a[0]+b[0],mod(a[1]+b[1])];
function W(c,x){let y=idx(x,3),phase=mod(c[2]*y[2]);y[2]=mod(y[2]+c[1]*y[1]);y[1]=mod(y[1]+c[0]*y[0]);return[y.reduce((s,t,j)=>s+t*3**j,0),phase]}
const ws=Array.from({length:27},(_,c)=>Array.from({length:27},(_,x)=>W(idx(c,3),x)));
const invs=ws.map(w=>{let z=[];w.forEach(([y,p],x)=>z[y]=[x,mod(-p)]);return z});
function shift(c,j){let x=idx(c,3);x[j]=mod(x[j]+1);return x.reduce((s,t,i)=>s+t*3**i,0)}
function edge(c,j,x){let [a,b]=invs[c][x],d=shift(c,j),[y,p]=ws[d][a];return[d,y,mod(p+b)]}
let plaq=0;for(let c=0;c<27;c++)for(let i=0;i<3;i++)for(let j=0;j<i;j++)for(let x=0;x<27;x++){
 let[a,y,p]=edge(c,i,x),[b,z,q]=edge(a,j,y),[d,w,r]=edge(c,j,x),[e,k,s]=edge(d,i,w);
 if(b!==e||z!==k||mod(p+q-r-s)!==0)throw Error('face');plaq++}
console.log(JSON.stringify({groupSize:G.length,groupEquivarianceBasisTests:count,coordinateOrbits:orb,matterTwirlOperatorRank:pairOrbits,regularGeometryDimension:G.length,invariantLogicalDimension:27,finiteClockPlaquetteTests:plaq,orderedConnectionSupports:supports,weylCrossControlLowerBound:Math.sqrt(3)/2},null,2))

