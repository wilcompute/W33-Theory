console.log(JSON.stringify((()=>{
// Exact CRT branch for cyclic strobe logarithm and mandatory Cayley graph.
function factors(P){let x=P,a=[];for(let p=2;p*p<=x;p++)if(x%p===0){let d=1;while(x%p===0){d*=p;x/=p}a.push(d)}if(x>1)a.push(x);return a;}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function pinv(a,n){for(let i=1;i<n;i++)if((a*i)%n===1)return i;throw Error("inverse")}
let checks=0,out=[];
for(let P=2;P<=1000;P++){let fs=factors(P),as=fs.map(q=>pinv(P/q,q));
for(let j=0;j<P;j++){let x=fs.reduce((s,q,i)=>s+((as[i]*j)%q)*(P/q),0);if((x-j)%P!==0)throw Error("branch");checks++;}
let lag=[];for(let d=1;d<P;d++){let order=P/gcd(P,d);if(fs.some(q=>q%order===0))lag.push(d);}
if(lag.length!==fs.reduce((s,q)=>s+q-1,0))throw Error("degree");
for(let d of lag)if(fs.filter(q=>d%q!==0).length!==1)throw Error("CRT edge");
if([12,27,72,120,210,2310].includes(P))out.push({P,fs,degree:lag.length,diameter:fs.length,gap:Math.min(...fs)});
}
return {periods:999,checks,out};
})(),null,2));
