const assert=require('node:assert/strict');
let total=0,least=Infinity;
for(let n=1;n<=5;n++){
 let edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
 for(let m=0;m<2**edges.length;m++){
   const a=Array.from({length:n},()=>Array(n).fill(0)), nbr=[];for(let i=0;i<n;i++)nbr.push([]);
   for(let b=0;b<edges.length;b++)if(m>>b&1){
     const [i,j]=edges[b];const w=1+((i+2*j)%5)/4;
     a[i][i]+=w;a[j][j]+=w;a[i][j]-=w;a[j][i]-=w;nbr[i].push(j);nbr[j].push(i);
   }
   const seen=new Set([0]);for(const i of seen)for(const j of nbr[i])seen.add(j);
   if(seen.size!==n)continue;total++;
   for(let z=0;z<200;z++){
     let u=-1,v=-1,best=1e-13;
     for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(a[i][j])>best){best=Math.abs(a[i][j]);u=i;v=j;}
     if(u<0)break;const a0=a[u][u],a1=a[v][v],b=a[u][v],t=.5*Math.atan2(2*b,a1-a0),s=Math.sin(t),c=Math.cos(t);
     for(let i=0;i<n;i++)if(i!==u&&i!==v){const x=a[i][u],y=a[i][v];a[i][u]=a[u][i]=c*x-s*y;a[i][v]=a[v][i]=s*x+c*y;}
     a[u][u]=c*c*a0+s*s*a1-2*s*c*b;a[v][v]=s*s*a0+c*c*a1+2*s*c*b;a[u][v]=a[v][u]=0;
   }
   const evals=a.map((r,i)=>r[i]).sort((a,b)=>a-b);assert(Math.abs(evals[0])<1e-11);
   for(let k=1;k<n;k++){const bound=2*Math.sin(Math.PI*k/(2*(2*n-1)))**2;const gap=evals[k]-bound;least=Math.min(least,gap);assert(gap>=-1e-12);}
 }
}
assert.equal(total,772);
console.log(JSON.stringify({connectedLabelledGraphs:total,minPositiveIndexSlack:least}));
