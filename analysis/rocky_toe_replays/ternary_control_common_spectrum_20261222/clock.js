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
const mod=x=>(x%3+3)%3, cen=x=>x===2?-1:x;
function build(L,U,J,K){
 const n=2*L,E=[],P=[];
 for(let z=0;z<2;z++)for(let i=0;i<L-1;i++)E.push([z*L+i,z*L+i+1]);
 for(let i=0;i<L;i++)E.push([i,L+i]);
 for(let i=0;i<L-1;i++)P.push([[i,1],[2*(L-1)+i+1,1],[L-1+i,-1],[2*(L-1)+i,-1]]);
 const data=[],map=new Map,staticMin=Array(n).fill(Infinity),encode=(v,f)=>v+":"+f.join("");
 for(let a=0;a<3**E.length;a++){
  const f=E.map((_,i)=>Math.floor(a/3**i)%3),g=Array(n).fill(0);
  E.forEach(([j,k],i)=>{g[j]+=f[i];g[k]-=f[i]});g[0]++;
  const x=g.findIndex(y=>mod(y)===1);
  if(x<0||g.some((y,j)=>mod(y)!==+(j===x)))continue;
  map.set(encode(x,f),data.length);let e=f.reduce((s,x)=>s+cen(x)**2,0);
  staticMin[x]=Math.min(staticMin[x],e);data.push({x,f,e});
 }
 let N=data.length,H=Array.from({length:N},()=>Array(N).fill(0)),O=Array.from({length:N},()=>Array(N).fill(0)),hops=0,loops=0;
 function lookup(x,f){const j=map.get(encode(x,f));if(j===undefined)throw Error('Gauss');return j;}
 data.forEach(({x,f,e},i)=>{
  H[i][i]=U*e/2;
  E.forEach(([a,b],k)=>{if(x!==a&&x!==b)return;
   let y=x===a?b:a,F=f.slice();F[k]=mod(F[k]+(x===a?-1:1));
   let midpoint=mod(2*(f[k]+F[k])); H[lookup(y,F)][i]-=J*(midpoint===1?1/3:1); hops++;
  });
  P.forEach((p,m)=>{for(let d of [-1,1]){
   let F=f.slice();for(const [k,o] of p)F[k]=mod(F[k]+d*o);
   let j=lookup(x,F);H[j][i]-=K/2;O[j][i]+=d*(m%2?-1:1)/2;loops++;
  }});
 });
 if(data.length!==n*3**(E.length-n+1)||staticMin.some((x,i)=>x!==i%L+(i>=L)))throw Error('frozen string potential');
 for(let i=0;i<N;i++)for(let j=0;j<N;j++)if(H[i][j]!==H[j][i]||O[i][j]!==-O[j][i])throw Error('adjoint');
 const es=eig(H),v=es[0].u,groundDistance=v.reduce((s,a,i)=>s+a*a*staticMin[data[i].x],0);
 const w=O.map(r=>r.reduce((s,a,i)=>s+a*v[i],0));
 const poles=es.slice(1).map(x=>({gap:x.v-es[0].v,weight:x.u.reduce((s,a,i)=>s+a*w[i],0)**2}));
 const bright=poles.find(x=>x.weight>1e-7),dominant=poles.reduce((a,b)=>b.weight>a.weight?b:a);
 return {L,U,J,K,N,hops,loops,staticMin,groundDistance,bright,dominant,totalWeight:nrm(w)**2};
}
const results=[];
for(let L of [2,3,4])for(let U of [.35,2,8])results.push(build(L,U,.4,.65));
for(let L of [2,3])results.push(build(L,2,0,.65));
return results;
})(),null,2));
