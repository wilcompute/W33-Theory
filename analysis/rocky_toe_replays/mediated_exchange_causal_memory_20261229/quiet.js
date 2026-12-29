// Exact combinatorial front and gauge transport, numeric detuning examples.
const G=[[1,0],[0,1],[1,1],[1,2]],mod=x=>(x+3)%3, V=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);
function W(v,l){let a=G[l],b=a[0]?[0,1]:[1,0];return [mod(v[0]*a[0]+v[1]*b[0]),mod(v[0]*a[1]+v[1]*b[1])]}
for(let l=0;l<4;l++){const img=V.map(v=>W(v,l).join(''));if(new Set(img).size!==9||img[0]!=='00')throw Error('bad transport');
 for(let k=0;k<3;k++)if(W([k,0],l).join(',')!==G[l].map(x=>mod(k*x)).join(','))throw Error('wrong line')
}
for(let L=1;L<=9;L++)for(let l=1;l<=4;l++){
 let start=[l,...Array(L+1).fill(0)],queue=[start],seen=new Set([start.join(',')]);
 while(queue.length){let v=queue.shift(),n=v.slice(1,-1).filter(x=>x!==0).length,degree=0;
 for(let j=1;j<=L;j++)if(v[j-1]>0&&v[j+1]===0&&(v[j]===0||v[j]===v[j-1])){
  let q=v.slice();q[j]=v[j]===0?v[j-1]:0;let key=q.join(',');degree++;
  let nn=q.slice(1,-1).filter(x=>x!==0).length;if(Math.abs(n-nn)!==1||q.slice(1,nn+1).some(x=>x!==l)||q.slice(nn+1).some(x=>x!==0))throw Error('non-prefix');
  if(!seen.has(key)){seen.add(key);queue.push(q)}
 }
 if(degree!==(+(n>0)+ +(n<L)))throw Error('not path');
 }
 if(seen.size!==L+1)throw Error('wrong dimension');
}
function bin(n,k){let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x}
for(let L=1;L<=20;L++)for(let n=0;n<L;n++)if(bin(L,n)*BigInt(L-n)!==bin(L,n+1)*BigInt(n+1))throw Error('spin adjacency mismatch');
console.log('exact all 4 legal front paths L=1..9, all 36 gauge permutations, and symmetric-spin adjacency L=1..20');
for(let L of [4,8,16,32,64]){
 let d=.1,J=1,q=(2*J/L)**2/((2*J/L)**2+d*d);
 console.log('L',L,'resonant time',Math.PI*L/(2*J),'maximum with δ=.1',q**L);
}

