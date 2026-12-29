// Exact vacancy exchange signs and seven-label relational centre comparator.
// Node replay: node vacancy_exchange.mjs
const assert=(p,m)=>{if(!p)throw Error(m)};
const n=7,N=n-1;
function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]))}
function sign(p){let s=1;for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++)if(p[i]>p[j])s=-s;return s}
const pp=perms(Array.from({length:N},(_,i)=>i+1));
let identities=0,physical=[];
for(let c=0;c<n;c++)for(let j=c+1;j<n;j++){
  let amplitude=0;
  for(const p of pp){
    const v=p.slice();v.splice(c,0,0);[v[c],v[j]]=[v[j],v[c]];
    const q=v.filter(x=>x!==0),a=sign(p)*sign(q);
    assert(a===(-1)**(j-c-1),"determinant sign");
    amplitude+=a;identities++;
  }
  const canonical=amplitude/pp.length,gauged=canonical*(-1)**(c+j);
  assert(gauged===-1,"single determinant gauged swap");
  assert(gauged*gauged===1,"paired determinant swap");
  physical.push({c,j,canonical,gauged,paired:gauged*gauged});
}
// Verify incidence lock in both polarity branches.
const Q=[[0,1,3],[0,2,3]].flatMap(f=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,v)=>v).filter(v=>!f.some(a=>(a+i)%n===v))));
let parityChecks=0;
for(let c=0;c<n;c++)for(let r=0;r<n;r++)for(let pol of [-1,1]){
  const E=Q.reduce((sum,q)=>sum+1- q.reduce((prod,i)=>prod*pol*(i===c?-1:1),1)*(q.includes(r)?-1:1),0)/16;
  assert(E===+(c!==r),"lock");parityChecks++;
}
function eig(input){
 const A=input.map(r=>r.slice()),k=A.length,V=Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>+(i===j)));
 for(let it=0;it<30000;it++){
  let p=0,q=1;
  for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)if(Math.abs(A[i][j])>Math.abs(A[p][q]))[p,q]=[i,j];
  if(Math.abs(A[p][q])<1e-12)break;
  let theta=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(theta),s=Math.sin(theta);
  const a=A[p][p],b=A[q][q],d=A[p][q];
  for(let i=0;i<k;i++)if(i!==p&&i!==q){let x=A[i][p],y=A[i][q];A[i][p]=A[p][i]=c*x-s*y;A[i][q]=A[q][i]=s*x+c*y}
  A[p][p]=c*c*a+s*s*b-2*c*s*d;A[q][q]=s*s*a+c*c*b+2*c*s*d;A[p][q]=A[q][p]=0;
  for(let i=0;i<k;i++){let x=V[i][p],y=V[i][q];V[i][p]=c*x-s*y;V[i][q]=s*x+c*y}
 }
 return A.map((r,i)=>({e:r[i],v:V.map(row=>row[i])})).sort((a,b)=>a.e-b.e);
}
const B=n*(n-2),zc=Math.sqrt((119+14*Math.sqrt(31))/3),xc=2*n*zc/(zc*zc-B),dc=zc-xc;
let cases=[];
for(const delta of [0,1,3,dc,5,8,10,20,100])for(const paired of [false,true]){
 let H=Array.from({length:n*n},()=>Array(n*n).fill(0));
 for(let a=0;a<n;a++)for(let b=0;b<n;b++){
   let i=a*n+b;H[i][i]=delta*(a!==b);
   for(let j=0;j<n;j++){if(j!==a)H[i][j*n+b]=-1;if(j!==b)H[i][a*n+j]=paired?-1:1}
 }
 let spec=eig(H),E=spec[0].e,gs=spec.filter(v=>Math.abs(v.e-E)<1e-8);
 let p=gs.reduce((sum,{v})=>sum+v.reduce((p,x,i)=>p+(i%n===Math.floor(i/n)?x*x:0),0),0)/gs.length;
 let theory=paired?eig([[0,-2*Math.sqrt(n-1)],[-2*Math.sqrt(n-1),delta-2*(n-2)]]):eig([[0,Math.sqrt(2*n),0],[Math.sqrt(2*n),delta,Math.sqrt(B)],[0,Math.sqrt(B),delta]]);
 let p0=theory[0].v[0]**2;
 assert(gs.length===(paired?1:n-1),"ground multiplicity");assert(Math.abs(E-theory[0].e)<1e-9,"energy");assert(Math.abs(p-p0)<1e-9,"match weight");
 let translation=gs.reduce((sum,{v})=>sum+v.reduce((sum,x,i)=>sum+x*v[((Math.floor(i/n)+1)%n)*n+((i%n+1)%n)],0),0)/gs.length;
 assert(Math.abs(translation-(paired?1:-1/(n-1)))<1e-9,"coherent cycle");
 cases.push({paired,delta,E,degeneracy:gs.length,matched:p,radial:(14-35*p)/3,transverse:(8+7*p)/3,translation});
}
const result={identities,parityChecks,physical,criticalDeltaSingle:dc,criticalDeltaSingleOverSum:dc/2,cases};
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
