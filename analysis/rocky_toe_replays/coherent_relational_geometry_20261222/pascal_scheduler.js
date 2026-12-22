console.log(JSON.stringify((()=>{
const C=(n,k)=>{if(k<0||k>n)return 0n;let x=1n;for(let j=1;j<=k;j++)x=x*BigInt(n-j+1)/BigInt(j);return x};
let words=0, events=0, errors=0;const cases=[];
for(let N=1;N<=14;N++)for(let a=0;a<=N;a++){
 const b=N-a,M=C(N,a);let seen=new Set(),qsum=[0n,0n,0n];
 for(let rank=0n;rank<M;rank++){
  let r=rank,x=a,y=b,word='',off=0n,inv=0;
  while(x+y){
   const s=C(x+y-1,x-1);
   if(r<s){word+='A';inv+=b-y;x--;}
   else{word+='B';r-=s;off+=s;y--;}
   if(r<0n||r>=C(x+y,x)||x<0||y<0)throw Error('prefix bounds');events++;
  }
  if(r!==0n||off!==rank||seen.has(word))throw Error('rank bijection');
  seen.add(word);qsum[inv%3]++;words++;
 }
 const dp=(x,y,mem=new Map())=>{
  if(!x||!y)return [1n,0n,0n];let key=x+','+y;if(mem.has(key))return mem.get(key);
  const A=dp(x-1,y,mem),B=dp(x,y-1,mem),val=A.map((v,i)=>v+B[(i-x%3+3)%3]);
  mem.set(key,val);return val;
 };
 if(String(qsum)!==String(dp(a,b)))throw Error('q Pascal');
 if(N===14&&a===7)cases.push({N,a,branches:Number(M),trits:Math.ceil(Math.log(Number(M))/Math.log(3)),phaseCounts:qsum.map(String)});
}
return {words,events,cases};
})(),null,2));
