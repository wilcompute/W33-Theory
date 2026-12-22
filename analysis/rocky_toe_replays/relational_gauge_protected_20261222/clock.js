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
const mod=x=>(x%3+3)%3;
function run(L,U,J=.4,K=.65){
 let n=6*L,e=Math.floor((L-2)/2),H=Array.from({length:n},()=>Array(n).fill(0)),O=Array.from({length:n},()=>Array(n).fill(0));
 for(let x=0;x<2*L;x++)for(let a=0;a<3;a++){
  const i=3*x+a;H[i][i]=a?U/2:0;
  for(let d of [1,-1]){H[3*x+mod(a+d)][i]-=K/2;O[3*x+mod(a+d)][i]+=d/2;}
  for(let dx of [1,-1]){
   let y=x+dx;if(y<0||y>=2*L||Math.floor(x/L)!==Math.floor(y/L))continue;
   const delta=x>=L&&Math.min(x,y)-L===e?-dx:0;H[3*y+mod(a+delta)][i]-=J;
  }
  H[3*((x+L)%(2*L))+a][i]-=J;
 }
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(H[i][j]!==H[j][i])throw Error('Hermiticity');
 let es=eig(H),gs=es[0],probe=O.map(r=>r.reduce((s,x,i)=>s+x*gs.u[i],0));
 let R=es.slice(1).map(x=>({gap:x.v-gs.v,w:x.u.reduce((s,y,i)=>s+y*probe[i],0)**2}));
 const E0=-J*(1+2*Math.cos(Math.PI/(L+1)))-K, Delta=1.5*K,epsilon=Delta/2,delta=U*Math.sqrt(2)/6;
 const Ecut=E0+epsilon;
 const low=R.filter(x=>x.gap+gs.v<=Ecut).reduce((s,x)=>s+x.w,0);
 const bound=.75*delta**4/((Delta-epsilon)**2*(Delta-U/3)**2);
 if(low>bound+1e-12)throw Error('residue');
 let dominant=R.reduce((a,b)=>b.w>a.w?b:a);
 return {L,U,n,gap:R[0].gap,low,bound,dominant};
}
let out=[];
for(let U of [.15,.3])for(let L of [3,6,12,24,32])out.push(run(L,U));
return out;
})(),null,2));
