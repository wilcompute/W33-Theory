console.log(JSON.stringify((()=>{
const P=101,mod=a=>(a%P+P)%P,inv=a=>{for(let b=1;b<P;b++)if(a*b%P===1)return b;throw Error('inverse');};
let result=[];
for(let n=5;n<=10;n++){
 const z=()=>Array(n*n).fill(0),gens=[];
 for(let i=0;i<n;i++){let j=(i+1)%n,A=z();A[i*n+i]=A[j*n+i]=-1;A[i*n+j]=A[j*n+j]=1;gens.push(A);}
 const B=[],piv=new Map();
 function add(v){v=v.map(mod);for(let k=0;k<v.length;k++)if(v[k]){
  if(piv.has(k)){let r=piv.get(k),c=v[k];for(let j=k;j<v.length;j++)v[j]=mod(v[j]-c*r[j]);}
  else{let w=v.map(x=>mod(x*inv(v[k])));piv.set(k,w);B.push(w);return;}
 }}
 gens.forEach(add);
 function bracket(A,i){let j=(i+1)%n,Q=z();for(let k=0;k<n;k++){
 let x=A[k*n+i]+A[k*n+j],y=A[j*n+k]-A[i*n+k];
 Q[k*n+i]-=x;Q[k*n+j]+=x;Q[i*n+k]-=y;Q[j*n+k]-=y;
 }return Q;}
 for(let k=0;k<B.length;k++)for(let i=0;i<n;i++)add(bracket(B[k],i));
 const rank=n*(n+1)/2-(n%2===1?1:2);
 if(B.length!==rank)throw Error('closure dimension');
 const j=Math.floor(n/2),Q=z();
 for(const [i,k] of [[0,j],[j,0]])for(const row of [i,(i+1)%n]){
 Q[row*n+k]--;Q[row*n+(k+1)%n]++;
 }
 const original=B.length;add(Q);if(B.length!==original||Q[j]!==-1)throw Error('long-range member');
 result.push({n,rank,reach:j,replayPrime:P});
}
return result;
})(),null,2));
