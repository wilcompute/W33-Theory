console.log(JSON.stringify((()=>{
const results=[];
for(let n=3;n<=9;n++){
 const N=3**n,p=Array.from({length:n},(_,i)=>3**i);
 const id=(i,v,q,m)=>(((m*3+q)*2+(v===1?1:0))*n+i);
 const digit=(m,i)=>Math.floor(m/p[i])%3;
 const sum=m=>{let s=0;while(m){s+=m%3;m=Math.floor(m/3)}return s;};
 const f=(i,v,q,m)=>{let b=digit(m,i),w=q===b?v:-v;return [(i+w+n)%n,w,b,m+(q-b)*p[i]];};
 const g=(j,w,b,m)=>{let i=(j-w+n)%n,q=digit(m,i);return [i,q===b?w:-w,q,m+(b-q)*p[i]];};
 const seen=new Uint8Array(N*6*n);let states=0;
 for(let m=0;m<N;m++)for(let q=0;q<3;q++)for(let v of [-1,1])for(let i=0;i<n;i++){
  const x=[i,v,q,m],y=f(...x),z=g(...y);if(seen[id(...y)]++||x.some((a,j)=>a!==z[j])||q+sum(m)!==y[2]+sum(y[3]))throw Error('replay');
  states++;
 }
 const neutral=[f(0,1,0,0)], loaded=[f(0,1,0,1)];
 while(neutral.length<3){neutral.push(f(...neutral.at(-1)));loaded.push(f(...loaded.at(-1)));}
 if(neutral[0][0]!==1||loaded[2][0]!==1||loaded.slice(0,2).some(x=>x[0]===1)||loaded[1][3]!==3**(n-1))throw Error('relational delay');
 results.push({n,states,neutral,loaded});
}
return {results,total:results.reduce((a,x)=>a+x.states,0)};
})(),null,2));
