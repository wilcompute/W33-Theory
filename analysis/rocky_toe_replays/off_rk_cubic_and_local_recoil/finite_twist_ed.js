function energy(Lx,Ly,rho,tx,ty,m=28){
const N=Lx*Ly,D=1<<(N-1),all=(1<<N)-1,hops=[];
for(let y=0;y<Ly;y++)for(let x=0;x<Lx;x++){let i=x+Lx*y;
for(let [j,s] of [[(x+1)%Lx+Lx*y,(x===Lx-1?tx:1)], [x+Lx*((y+1)%Ly),(y===Ly-1?ty:1)]]) hops.push([((1<<i)^(1<<j))&(D-1),-rho*s]);}
let pop=new Uint8Array(D);for(let i=1;i<D;i++)pop[i]=pop[i>>1]+(i&1);
let d=new Float64Array(D);for(let i=0;i<D;i++)d[i]=2*(pop[i]+(pop[i]&1));
let z=new Float64Array(D),v=new Float64Array(D), basis=[], A=[], B=[],tail=0;v[0]=1;
for(let k=0;k<m;k++){basis.push(v);for(let i=0;i<D;i++)z[i]=d[i]*v[i];
for(let [j,c] of hops)for(let i=0;i<D;i++)z[i]+=c*v[i^j];
let a=0;for(let i=0;i<D;i++)a+=z[i]*v[i];A.push(a);
for(let rep=0;rep<2;rep++)for(let q of basis){let dot=0;for(let i=0;i<D;i++)dot+=q[i]*z[i];for(let i=0;i<D;i++)z[i]-=dot*q[i];}
let b=0;for(let a of z)b+=a*a;b=Math.sqrt(b);tail=b;if(b<1e-12)break;B.push(b);v=Float64Array.from(z,a=>a/b);}
let lo=-2*N*rho-1,hi=0;for(let j=0;j<80;j++){let x=(lo+hi)/2,p=A[0]-x;let n=(p<0?1:0);for(let k=1;k<A.length;k++){if(Math.abs(p)<1e-30)p=-1e-30;p=A[k]-x-B[k-1]**2/p;if(p<0)n++;}if(n)hi=x;else lo=x;}
let E=(lo+hi)/2;let w=Array(A.length).fill(0);w[w.length-1]=1;if(w.length>=2)w[w.length-2]=(E-A[w.length-1])/B[w.length-2];for(let k=w.length-2;k>=1;k--)w[k-1]=((E-A[k])*w[k]-B[k]*w[k+1])/B[k-1];let n=Math.hypot(...w),u=new Float64Array(D);for(let k=0;k<w.length;k++)for(let i=0;i<D;i++)u[i]+=w[k]/n*basis[k][i];for(let i=0;i<D;i++)z[i]=(d[i]-E)*u[i];for(let [j,t] of hops)for(let i=0;i<D;i++)z[i]+=t*u[i^j];let r=0;for(let a of z)r+=a*a;return [E,Math.sqrt(r)];
}
for(let rho of [.075,.1,.12])for(let [x,y] of [[3,3],[4,4],[5,3]]){let es=[[1,1],[-1,1],[1,-1],[-1,-1]].map(([tx,ty])=>energy(x,y,rho,tx,ty));console.log(JSON.stringify({rho,x,y,es,split:es.map(a=>a[0]-es[0][0])}));}
