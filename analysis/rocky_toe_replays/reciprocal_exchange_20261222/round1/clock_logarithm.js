console.log(JSON.stringify((()=>{
const zeros=n=>Array(n).fill(0n);
function div(a,b){a=[...a];let q=zeros(a.length-b.length+1);for(let j=q.length-1;j>=0;j--){q[j]=a[j+b.length-1];for(let k=0;k<b.length;k++)a[k+j]-=q[j]*b[k];}if(a.some(Boolean))throw Error("remainder");return q;}
function mul(a,b){let c=zeros(a.length+b.length-1);a.forEach((x,i)=>b.forEach((y,j)=>c[i+j]+=x*y));return c;}
const f=[null];let cases=0;for(let n=1;n<=120;n++){let a=zeros(n+1);a[0]=-1n;a[n]=1n;for(let k=1;k<n;k++)if(n%k===0)a=div(a,f[k]);f.push(a);}
let support=[];for(let p=2;p<=120;p++){let G=[1n],mandatory=[];for(let d=2;d<=p;d++)if(p%d===0){let norm=f[d].reduce((a,b)=>a+b,0n);if(norm===1n)G=mul(G,f[d]);else mandatory.push(d);}
if(G.length>1){let h=G.slice();h[0]-=1n;let M=div(h,[-1n,1n]);if(M.length>=p)throw Error("degree");cases++;}
if([12,27,30,72,120].includes(p))support.push({p,mandatory,nonzero:mandatory.reduce((s,d)=>s+f[d].length-1,0)});
}return {periods:119,nontrivialBranchCorrections:cases,support};
})(),null,2));
