console.log(JSON.stringify((()=>{
const gcd=(a,b)=>b?gcd(b,a%b):a;
const md=(x,n)=>(x%n+n)%n;
function rank(rows,N,p){
 const piv=new Map();for(let row of rows){let a=new Int32Array(row.map(x=>md(x,p)));
 for(let j=0;j<N;j++)if(a[j]){if(piv.has(j)){const b=piv.get(j),c=a[j];for(let k=j;k<N;k++)a[k]=md(a[k]-b[k]*c,p);}else{let v=1;while(v*a[j]%p!==1)v++;for(let k=j;k<N;k++)a[k]=a[k]*v%p;piv.set(j,a);break;}}}return piv.size;
}
let out=[],checks=0;
for(let n of [5,7,9,11,13,15,17,21,23,31,63,127,255,511,1023]){
 let ds=x=>Math.min(md(x,n),md(-x,n)),seen=new Set(),orb=[];
 for(let d=1;d<=(n-1)/2;d++)if(!seen.has(d)){let L=0,s=d;do{seen.add(ds(s));s=md(2*s,n);L++;}while(ds(s)!==d);let g=gcd(d,n),sg=s===d?1:-1;orb.push({d,L,g,sg,t:(2**L-sg)/(n/g)});}
 let N=n*(n-1)/2,free=n*orb.length-n+1-orb.reduce((s,o)=>s+o.g,0);
 let nullity=orb.reduce((s,o)=>s+(((-1)**o.L*o.sg===1)?n-o.g:0),0);
 let torsion={};for(const o of orb)if(o.t>1)torsion[o.t]=(torsion[o.t]??0)+o.g;
 if(n<=31){
 let U=[],D=[],e=(i,j)=>{if(i>j)[i,j]=[j,i];return i*(2*n-i-1)/2+(j-i-1);};
 for(let m=0;m<n;m++)for(let d=1;d<=(n-1)/2;d++){
  let v=[md(m-d,n),m,md(m+d,n)],a=Array(N).fill(0),b=a.slice();
  for(let i=0;i<3;i++){let x=v[i],y=v[(i+1)%3];a[e(x,y)]=1;b[e(x,y)]=x<y?1:-1;}
  U.push(a);D.push(b);
 }
 for(let p of [2,3,5,7,11]){
 const predicted=orb.reduce((s,o)=>s+(md(1-(-2)**o.L,p)===0?o.g:0)+(md(1-(-1)**o.L*o.sg,p)===0?n-o.g:0),0);
 if(n%p&&N-rank(U,N,p)!==predicted)throw Error('unsigned '+[n,p]);
 const hom=free+orb.reduce((s,o)=>s+(o.t%p===0?o.g:0),0);
 if(N-n+1-rank(D,N,p)!==hom)throw Error('signed '+[n,p]);checks++;
 }}
 out.push({n,O:orb.length,nullity,free,torsion});
}
return {checks,out};
})(),null,2));
