// node geometry.js > geometry_results.json
function geometry(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m||"assert")},Z=n=>Array(n).fill(0),eps=(a,b)=>a===b?0:a===0?1:-1;
let index=(a,b)=>1+2*a+b,U=R(2).map(a=>R(2).map(b=>R(5).map(i=>R(5).map(j=>((i===index(a,b)&&j===0)?1:0)+(i===0&&j>0?eps(a,(j-1)>>1)*eps(b,(j-1)&1):0)).map(x=>x/Math.sqrt(2)))));
let V=R(5).map(()=>Z(25));V[0][0]=1;for(let a of R(2))for(let b of R(2))for(let c of R(2))V[index(a,b)][5*index(a,c)+index(c,b)]=1/Math.sqrt(2);
let iso=0,transport=0,assoc=0,gauss=0;
for(let i of R(5))for(let j of R(5)){iso=Math.max(iso,Math.abs(dot(V[i],V[j])-+(i===j)));for(let a of R(2))for(let b of R(2)){let v=0;for(let p of R(25))if(V[i][p])for(let q of R(25))if(V[j][q])for(let c of R(2))v+=V[i][p]*V[j][q]*U[a][c][Math.floor(p/5)][Math.floor(q/5)]*U[c][b][p%5][q%5];transport=Math.max(transport,Math.abs(v-U[a][b][i][j]))}}
for(let i of R(5))for(let a of R(5))for(let b of R(5))for(let c of R(5)){let L=sum(R(5).map(k=>V[i][5*k+c]*V[k][5*a+b])),rr=sum(R(5).map(k=>V[i][5*a+k]*V[k][5*b+c]));assoc=Math.max(assoc,Math.abs(L-rr))}
for(let i of R(5)){let outZ=Z(25),outP=Z(25);for(let p of R(25)){let a=Math.floor(p/5),b=p%5;if(!a||!b)continue;let r=(a-1)&1,l=(b-1)>>1;outZ[p]+=V[i][p]*(r-l);if(r===0)outP[5*(a+1)+b]-=V[i][p];if(l===1)outP[5*a+b-2]+=V[i][p]}gauss=Math.max(gauss,...outZ.map(Math.abs),...outP.map(Math.abs))}
assert(Math.max(iso,transport,assoc,gauss)<1e-12);
let heat=[];const K=(t,x)=>((x%3+3)%3===0?1+2*Math.exp(-3*t):1-Math.exp(-3*t))/3;
for(let t of [.01,.1,1,5]){let a=.2*t,b=.3*t,c=.5*t,err=0,normal=0;for(let u of R(3))for(let v of R(3)){let norm=0;for(let w of R(3))for(let x of R(3)){let L=Math.sqrt(K(a,w-u)*K(b+c,v-w)/K(t,v-u))*Math.sqrt(K(b,x-w)*K(c,v-x)/K(b+c,v-w)),rr=Math.sqrt(K(a+b,x-u)*K(c,v-x)/K(t,v-u))*Math.sqrt(K(a,w-u)*K(b,x-w)/K(a+b,x-u));err=Math.max(err,Math.abs(L-rr));norm+=L*L}normal=Math.max(normal,Math.abs(norm-1))}assert(Math.max(err,normal)<1e-12);heat.push({t,associativity:err,normalization:normal})}
// virtual SU2 at physical spin-one pair: singlet and triplet CG columns in m=-1,0,+1 basis.
let W=R(4).map(()=>Z(9)),basis=(a,b)=>3*a+b;
let S=Z(9);S[basis(0,2)]=S[basis(2,0)]=1/Math.sqrt(3);S[basis(1,1)]=-1/Math.sqrt(3);
let T0=Z(9),Tp=Z(9),Tm=Z(9);T0[basis(2,0)]=1/Math.sqrt(2);T0[basis(0,2)]=-1/Math.sqrt(2);Tp[basis(2,1)]=1/Math.sqrt(2);Tp[basis(1,2)]=-1/Math.sqrt(2);Tm[basis(1,0)]=1/Math.sqrt(2);Tm[basis(0,1)]=-1/Math.sqrt(2);
W[0]=Tp;W[3]=Tm;W[1]=T0.map((x,i)=>(x+S[i])/Math.sqrt(2));W[2]=T0.map((x,i)=>(x-S[i])/Math.sqrt(2));let cg=0,rot=0;for(let i of R(4))for(let j of R(4)){cg=Math.max(cg,Math.abs(dot(W[i],W[j])-+(i===j)));let z=dot(W[i],W[j].map((x,k)=>x*(Math.floor(k/3)+k%3-2))),plus=Z(9);for(let k of R(9)){let a=Math.floor(k/3),b=k%3;if(a<2)plus[k+3]+=Math.sqrt(2)*W[j][k];if(b<2)plus[k+1]+=Math.sqrt(2)*W[j][k]}let p=dot(W[i],plus),pred=+(j>=2&&i===j-2)+ +(j%2===1&&i===j-1);rot=Math.max(rot,Math.abs(z-(i===j?1-((j>>1)+(j&1)):0)),Math.abs(p-pred))}
assert(Math.max(cg,rot)<1e-12);
// virtual singlet/triplet projector commutator with independent z generators
let sing=[0,1/Math.sqrt(2),-1/Math.sqrt(2),0],C=R(4).map(i=>R(4).map(j=>sing[i]*sing[j]*(((i>>1)-(j>>1)))));let commF=Math.sqrt(sum(C.flat().map(x=>x*x)));assert(Math.abs(commF-Math.SQRT1_2)<1e-12);
let pair=(a,b)=>a===b?0:a===0?1/Math.sqrt(2):-1/Math.sqrt(2),A=R(16).map(i=>pair(i&1,(i>>1)&1)*pair((i>>2)&1,(i>>3)&1)),B=R(16).map(i=>pair(i&1,(i>>2)&1)*pair((i>>1)&1,(i>>3)&1)),rec=dot(A,B);assert(Math.abs(rec-.5)<1e-12);
return {SU2:{dimension:5,subdivisionIsometryError:iso,transporterError:transport,associativityError:assoc,insertedGaussError:gauss},heat,physicalCell:{cgResidual:cg,diagonalSpinResidual:rot,tripletIndependentGaugeCommFrobenius:commF,recouplingOverlap:rec}}
}
console.log(JSON.stringify(geometry(),null,2));
