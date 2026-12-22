console.log(JSON.stringify((()=>{
const add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c-b*d],z=[0n,0n],one=[1n,0n],powers=[one,[0n,1n],[-1n,-1n]];
const choose=(n,k)=>{let r=1n;if(k<0||k>n)return 0n;for(let i=1;i<=k;i++)r=r*BigInt(n+1-i)/BigInt(i);return r};
let rows=[[one]],checks=0,zeros=0;
for(let n=1;n<=90;n++){let r=[];for(let k=0;k<=n;k++)r.push(add(rows[n-1][k]??z,mul(powers[(n-k)%3],rows[n-1][k-1]??z)));rows.push(r);
for(let k=0;k<=n;k++){let j=k%3,b=n%3,small=rows[b][j]??z,q=choose(Math.floor(n/3),Math.floor(k/3)),want=small.map(x=>x*q);if(String(r[k])!==String(want))throw Error('q Lucas');checks++;if(!r[k].some(Boolean))zeros++;}}
const M=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>add(i===(j+1)%3?one:z,i===j?powers[j]:z)));
function mm(A,B){return A.map(r=>r.map((_,j)=>r.reduce((s,v,k)=>add(s,mul(v,B[k][j])),z)))}
const cube=mm(mm(M,M),M);for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(String(cube[i][j])!==String(i===j?[2n,0n]:z))throw Error('Kraus cube');
const dagger=A=>A[0].map((_,i)=>A.map(r=>[r[i][0]-r[i][1],-r[i][1]]));
const Q=mm(dagger(M),M),Q2=mm(Q,Q),Q3=mm(Q,Q2);
for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(String(add(add(Q3[i][j],Q2[i][j].map(x=>-6n*x)),add(Q[i][j].map(x=>9n*x),i===j?[-4n,0n]:z)))!==String(z))throw Error('success spectrum');
if(Q.reduce((x,r,i)=>x+r[i][0],0n)!==6n)throw Error('trace');
return {checks,zeros,nine:rows[9].map(x=>x.map(String)),postselectedSuccessSpectrum:[1,.25,.25],threeSuccessReturnProbability:1/16};
})(),null,2));
