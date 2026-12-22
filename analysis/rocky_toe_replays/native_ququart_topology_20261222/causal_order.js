console.log(JSON.stringify((()=>{
// Conditional Poisson causal diamond implies uniform permutation, then exact RSK hook distribution.
const fact=[1n];for(let i=1;i<=50;i++)fact[i]=fact[i-1]*BigInt(i);
function exact(n){let count=Array(n+1).fill(0n),p=[];
 function go(left,max){if(!left){let hook=1n;for(let i=0;i<p.length;i++)for(let j=0;j<p[i];j++){let below=0;for(let k=i+1;k<p.length;k++)if(p[k]>j)below++;hook*=BigInt(p[i]-j+below);}if(fact[n]%hook)throw Error('hook');let f=fact[n]/hook;count[p[0]]+=f*f;return;}
 for(let a=Math.min(left,max);a>=1;a--){p.push(a);go(left-a,a);p.pop();}}
 go(n,n);if(count.reduce((s,x)=>s+x,0n)!==fact[n])throw Error("RSK mass");
 let mean=count.reduce((s,x,i)=>s+i*Number(x)/Number(fact[n]),0),m2=count.reduce((s,x,i)=>s+i*i*Number(x)/Number(fact[n]),0);
 return {n,mean,sd:Math.sqrt(m2-mean*mean),normalized:mean/(2*Math.sqrt(n)),hist:count.map(String)};
}
let rand=123456789,random=()=>{rand^=rand<<13;rand^=rand>>>17;rand^=rand<<5;return(rand>>>0)/2**32};
function LIS(a){let end=[];for(let x of a){let l=0,h=end.length;while(l<h){let m=(l+h)>>1;if(end[m]<x)l=m+1;else h=m;}end[l]=x;}return end.length;}
let sims=[];for(let n of [64,256,1024,4096]){let sum=0,m2=0;for(let t=0;t<1000;t++){let a=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){let j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}let h=LIS(a);sum+=h;m2+=h*h;}let mean=sum/1000;sims.push({n,mean,sd:Math.sqrt(m2/1000-mean*mean),normalized:mean/(2*Math.sqrt(n)),centeredScaled:(mean-2*Math.sqrt(n))/n**(1/6)});}
return {exact:[1,4,9,16,25,36].map(exact),simulations:sims};
})(),null,2));
