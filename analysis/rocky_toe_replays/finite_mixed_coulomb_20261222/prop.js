// Node standalone. Four-band finite-range photon-chord approximants + charge-weighted QED RG.
const assert=(x,m)=>{if(!x)throw Error(m)};
function partial(x,M){let a=1,s=1,p=1;for(let j=1;j<=M;j++){a*= (2*j-1)/(2*j);p*=x;s+=a*p;}return s;}
function bern(x,n){if(x<=0)return 0;if(x>=1)return 1;
 let s=0;for(let k=0;k<=n;k++){let logC=0;for(let j=1;j<=k;j++)logC+=Math.log((n-j+1)/j);s+=Math.sqrt(k/n)*Math.exp(logC+k*Math.log(x)+(n-k)*Math.log1p(-x));}return s;}
function evalSq(p,M,n){let x=p.map(a=>Math.sin(a/2)**2),P=4*x.reduce((a,b)=>a+b,0),f=p.map((a,j)=>Math.sin(a)*partial(x[j],M));let kinetic=f.reduce((a,b)=>a+b*b,0);
 let R=Math.max(0,P-kinetic),m=Math.sqrt(12)*bern(R/12,n);
 return {P,R,m,E:kinetic+m*m,err:R-m*m};}
let counts=0,results=[];
for(const n of [4,8,16,32,64]) {
 let max=0,gap=Infinity;for(let i=0;i<=10;i++)for(let j=0;j<=10;j++)for(let k=0;k<=10;k++){
 let t=evalSq([i,j,k].map(a=>a*Math.PI/10),1,n);
 assert(t.err>=-1e-10&&t.err<=12/n+1e-10,"global bound");max=Math.max(max,t.err);counts++;
 if([i,j,k].every(x=>x===0||x===10)&&i+j+k)gap=Math.min(gap,t.E);
 }results.push({n,maxSquaredError:max,minDoublerCornerEnergy:Math.sqrt(gap),rangeBound:4*n});
}
let IR=[];for(let M=0;M<=3;M++){
 let t=evalSq([.1,.1,.1],M,16);IR.push({M,error:t.err,residual:t.R,theoremBound:8*3*Math.sin(.05)**(2*M+4)/Math.cos(.05)});
}
function jacobi(a){let n=a.length;
 for(let t=0;t<1000;t++){let p=0,q=1,largest=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(a[i][j])>largest){largest=Math.abs(a[i][j]);p=i;q=j;}
 if(largest<1e-14)break;let theta=.5*Math.atan2(2*a[p][q],a[q][q]-a[p][p]),c=Math.cos(theta),s=Math.sin(theta),P=a[p][p],Q=a[q][q],R=a[p][q];a[p][p]=c*c*P+s*s*Q-2*c*s*R;a[q][q]=s*s*P+c*c*Q+2*c*s*R;a[p][q]=a[q][p]=0;
 for(let k=0;k<n;k++)if(k!==p&&k!==q){let u=a[p][k],v=a[q][k];a[p][k]=a[k][p]=c*u-s*v;a[q][k]=a[k][q]=s*u+c*v;}
 }return a.map((r,i)=>r[i]).sort((x,y)=>x-y);}
let RG=[];
for(let qs of [[1],[1,1,1,1,1],[-9,-5,-1,7,8]]){
 let S=qs.reduce((a,q)=>a+q*q,0);
 let K=qs.map((qi,i)=>qs.map((qj,j)=>(qi*qj+(i===j?2*qi*qi:0))/S));
 let eig=qs.length===1?[3]:jacobi(K);
 let low=2*Math.min(...qs.map(q=>q*q))/S,high=3*Math.min(...qs.map(q=>q*q))/S;
 assert(eig[0]>=low-1e-12&&eig[0]<=high+1e-12,"Rayleigh");
 RG.push({qs,S,eig,slowExponentBounds:[low,high],log10RunningScaleFor1e6Suppression:6/eig[0]});
}
console.log(JSON.stringify({counts,results,IR,RG},null,2));