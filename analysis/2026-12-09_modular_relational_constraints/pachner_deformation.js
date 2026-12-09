function threeThree(){
const ck=(x,m)=>{if(!x)throw Error(m)},mod=x=>(x%3+3)%3,key=x=>x.join(","),sub=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>sub(a.slice(i+1),k-1).map(b=>[x,...b])),V=[0,1,2,3,4,5],facets=sub(V,5),A=facets.slice(0,3),B=facets.slice(3),tri=T=>[...new Map(T.flatMap(t=>sub(t,3).map(f=>[key(f),f]))).values()],ta=tri(A),tb=tri(B),ia=ta.filter(f=>!tb.some(g=>key(f)===key(g))),ib=tb.filter(f=>!ta.some(g=>key(f)===key(g))),boundary=ta.filter(f=>tb.some(g=>key(f)===key(g))),edges=sub(V,2),rows=[];
ck(ia.length===1&&ib.length===1,"interior");
const d=(a,f)=>mod(a[edges.findIndex(e=>key(e)===key([f[1],f[2]]))]-a[edges.findIndex(e=>key(e)===key([f[0],f[2]]))]+a[edges.findIndex(e=>key(e)===key([f[0],f[1]]))]);
for(let i=0;i<15;i++){let a=edges.map((_,j)=>Number(i===j)),x=d(a,ia[0]),y=d(a,ib[0]);if(Boolean(x)!==Boolean(y))rows.push({edge:edges[i],internalA:x,internalB:y,boundaryNonzero:boundary.filter(f=>d(a,f)).length,weights:[x?.5:1,y?.5:1]});}
ck(rows.length===6,"witness count");return {internalTriangles:[ia[0],ib[0]],boundaryTriangles:boundary.length,witnesses:rows,scope:"all B=dA exact flat; fixed boundary identifies unique internal extension, unequal gauge-dependent face penalty breaks 3-3"};
}
console.log(JSON.stringify(threeThree(),null,2));
