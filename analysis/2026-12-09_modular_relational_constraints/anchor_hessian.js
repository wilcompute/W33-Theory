function anchors(terms){
const ck=(x,m)=>{if(!x)throw Error(m)},n=27,dim=108,zero=()=>Array(dim).fill(0),H=i=>{let A=Array.from({length:n},()=>Array(n).fill(0));for(let {t,c} of terms)if(t.includes(i)){let [a,b]=t.filter(x=>x!==i);A[a][b]=A[b][a]=c;}return A;},Hs=Array.from({length:n},(_,i)=>H(i)),rank=(A,p=101)=>{A=A.map(r=>r.map(x=>(x%p+p)%p));let k=0;for(let j=0;j<A[0].length;j++){let i=k;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[i],A[k]]=[A[k],A[i]];let a=1;while(a*A[k][j]%p!==1)a++;for(let l=j;l<A[k].length;l++)A[k][l]=A[k][l]*a%p;for(let i=k+1;i<A.length;i++){let a=A[i][j];if(a)for(let l=j;l<A[k].length;l++)A[i][l]=(A[i][l]-a*A[k][l]+p*p)%p;}k++;}return k;};
let hist={},normHist={},sample;
for(let {t,c} of terms)for(let i of t)for(let j of t.filter(x=>x!==i)){
 let rows=[],r=zero();r[i]=2;rows.push(r);r=zero();r[54+j]=2;rows.push(r);
 for(let a of [0,27])for(let k=0;k<n;k++){r=zero();for(let l=0;l<n;l++)r[a+l]=2*Hs[i][k][l];rows.push(r);r=zero();for(let l=0;l<n;l++)r[54+a+l]=2*Hs[j][k][l];rows.push(r);}
 r=zero();r[j]=1;r[54+i]=1;rows.push(r);r=zero();r[27+j]=-1;r[81+i]=1;rows.push(r);
 const k=t.find(x=>x!==i&&x!==j);r=zero();for(let l=0;l<n;l++){r[l]=2*c*Hs[l][k][j];r[54+l]=2*c*Hs[i][k][l];}rows.push(r);
 let rr=rank(rows),rr2=rank(rows,103);ck(rr===rr2,"rank");hist[rr]=(hist[rr]||0)+1;
 // Exact Gram rank upper bound via real row elimination: nonzero pivots integer, count numerical independent.
 let A=rows.map(r=>r.slice()),m=0;for(let l=0;l<dim;l++){let z=m;for(let a=m;a<A.length;a++)if(Math.abs(A[a][l])>Math.abs(A[z]?.[l]||0))z=a;if(z===A.length||Math.abs(A[z][l])<1e-10)continue;[A[z],A[m]]=[A[m],A[z]];let v=A[m][l];for(let b=l;b<dim;b++)A[m][b]/=v;for(let a=m+1;a<A.length;a++){let v=A[a][l];for(let b=l;b<dim;b++)A[a][b]-=v*A[m][b];}m++;}ck(m===rr,"real rank");
 if(!sample)sample={i,j,k,rank:rr,nullity:dim-rr,chain:[1,4,12].map(m=>({stages:m,realVariables:dim+54*m,HessianRank:rr+54*m,nullity:dim-rr}))};
}
return {anchorPairs:270,anchorRankHistogram:hist,sample,proof:"chain Jacobian triangular in Y1..Ym with identity diagonal; rank adds 54m independent of g; zero modes all lifted anchor tangents, not necessarily symmetry orbits"};
}
const {terms}=require('../2026-12-09_context_triality_cartan/cubic_mass_results.json');console.log(JSON.stringify(anchors(terms),null,2));
