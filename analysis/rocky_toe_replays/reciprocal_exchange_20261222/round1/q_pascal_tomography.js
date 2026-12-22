console.log(JSON.stringify((()=>{
const checks=[];
for(const [q,n] of [[3,1],[3,2],[3,3],[5,2],[7,2],[11,2]]){
 const D=q**n,v=(D*D-1)/(q-1),d=(D+1)/2,rank=(v+D+1)/2;
 let P=[];
 for(let i=0;i<2*n;i++)for(let j=0;j<q**(2*n-i-1);j++){let z=j,a=Array(2*n).fill(0);a[i]=1;for(let k=i+1;k<2*n;k++){a[k]=z%q;z=Math.floor(z/q)}P.push(a);}
 if(P.length!==v)throw Error('point count');
 const sp=(a,b)=>a.slice(0,n).reduce((s,x,i)=>s+x*b[i+n]-a[i+n]*b[i],0)%q;
 const A=P.map((a,i)=>P.map((b,j)=>+(i!==j&&sp(a,b)===0)));
 const degree=v-1-q**(2*n-1),mu=(q**(2*n-2)-1)/(q-1);
 for(const row of A)if(row.reduce((a,b)=>a+b)!==degree)throw Error('degree');
 let count=0;for(let i=0;i<v;i+=(q===11?Math.ceil(v/32):1))for(let j=0;j<v;j++){
 let x=0;for(let k=0;k<v;k++)x+=A[i][k]*A[j][k];if(x!==(i===j?degree:mu-2*A[i][j]))throw Error('quadratic spectrum');count++;
 }
 const deficit=d*d-rank;if(deficit!==(D*D-1)*(q-3)/(4*(q-1)))throw Error('deficit');
 checks.push({q,n,v,d,rank,deficit,degree,mu,quadratic_entries:count});
}return checks;
})(),null,2));
