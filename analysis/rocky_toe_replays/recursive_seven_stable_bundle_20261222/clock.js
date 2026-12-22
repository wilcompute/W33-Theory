console.log(JSON.stringify((()=>{
const nrm=x=>Math.hypot(...x);
function eig(A){
 let n=A.length,V=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
 for(let it=0;it<60;it++){
 let worst=0;
 for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){
 const apq=A[p][q];worst=Math.max(worst,Math.abs(apq));if(Math.abs(apq)<1e-13)continue;
 const theta=.5*Math.atan2(2*apq,A[q][q]-A[p][p]),c=Math.cos(theta),s=Math.sin(theta);
 const app=A[p][p],aqq=A[q][q];
 A[p][p]=c*c*app+s*s*aqq-2*s*c*apq;A[q][q]=s*s*app+c*c*aqq+2*s*c*apq;A[p][q]=A[q][p]=0;
 for(let k=0;k<n;k++){if(k!==p&&k!==q){const a=A[k][p],b=A[k][q];A[k][p]=A[p][k]=c*a-s*b;A[k][q]=A[q][k]=s*a+c*b;}
 const a=V[k][p],b=V[k][q];V[k][p]=c*a-s*b;V[k][q]=s*a+c*b;}
 }
 if(worst<1e-12)return A.map((r,j)=>({v:r[j],u:V.map(k=>k[j])})).sort((a,b)=>a.v-b.v);
 }throw Error('Jacobi');
}
const De=1,K=1,d=4*De-K,Om=Math.sqrt(d*d+8*K*K),Eg=(d-Om)/2;
const r=-Eg/(Math.sqrt(2)*K),u=1/Math.sqrt(1+r*r),v=r*u;
const wgg=Math.sqrt(2)*u*v+v*v/2,wee=-Math.sqrt(2)*u*v+u*u/2,wge=(u*u-v*v)/Math.sqrt(2)+u*v/2;
if(Math.abs(Math.abs(wge)-4*De/(Math.sqrt(2)*Om))>1e-12)throw Error('Wilson matrix');
function calc(k,g,L){
 const q=2*Math.sin(k/2),n=4*L,N=Array.from({length:n},()=>Array(n).fill(0)),X=Array.from({length:n},()=>Array(n).fill(0));
 for(let l=0;l<L;l++)for(let x=0;x<4;x++){
 let i=4*l+x;N[i][i]=q*l+Om*((x&1)+(x>>1));
 if(l+1===L)continue;
 X[i+4][i]=X[i][i+4]=Math.sqrt(l+1);
 for(let j=0;j<2;j++)for(let y=0;y<2;y++){
 let d=(x>>j)&1,z=(x&~(1<<j))|(y<<j);
 let w=d===y?d?wee-wgg:0:wge,val=g*Math.sqrt(q*(l+1))/2*w;
 N[4*(l+1)+z][i]+=val;N[i][4*(l+1)+z]+=val;
 }
 }
 const a=eig(N),v0=a[0].u,probe=X.map(r=>r.reduce((v,x,j)=>v+x*v0[j],0));
 const out=a.slice(1).map(b=>({gap:b.v-a[0].v,weight:b.u.reduce((s,x,j)=>s+x*probe[j],0)**2}));
 let z=out.find(x=>x.weight>1e-5);return {k,g,L,pole:z.gap,ratio:z.gap/q,weight:z.weight};
}
let controls=[];
for(let g of [0,.3,.6])for(let k of [.03,.1,.3,.6]){
 const a=calc(k,g,7),b=calc(k,g,10);if(Math.abs(a.pole-b.pole)>1e-5)throw Error('cutoff');
 controls.push({...b,cutoffError:Math.abs(a.pole-b.pole),linearSpeed:Math.sqrt(1-2*g*g*wge*wge/Om)});
}
return {Om,wgg,wge,controls};
})(),null,2));
