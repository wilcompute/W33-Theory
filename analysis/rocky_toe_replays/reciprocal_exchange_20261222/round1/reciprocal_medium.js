console.log(JSON.stringify((()=>{
let tests=0;
for(let n=3;n<=8;n++){let p=Array.from({length:n},(_,i)=>3**i),digit=(m,i)=>Math.floor(m/p[i])%3;
for(let q=0;q<3;q++)for(let v of [-1,1])for(let m=0;m<3**n;m++){
if(digit(m,(n-v)%n)!==q)continue;
let k=0;for(let j=0;j<n;j++)k+=+(digit(m,j)!==q);
let i=0,w=v,c=q,b=m,disp=0,L=n-1+2*k;
for(let t=0;t<L;t++){let x=digit(b,i);if(x!==c)w=-w;b+=(c-x)*p[i];c=x;i=(i+w+n)%n;disp+=w;}
let want=0;for(let j=0;j<n;j++)want+=digit(m,(j+v+n)%n)*p[j];
if(i!==(n-v)%n||c!==q||w!==v||b!==want||disp!==v*(n-1))throw Error('block identity');tests++;
}}return {tests};
})(),null,2));
