const log=console.log;
const A=(T,i,j)=>Math.acos(-T[i][j]/Math.sqrt(T[i][i]*T[j][j]));
function inv(M){
 let n=M.length, a=M.map((r,i)=>[...r,...M.map((_,j)=>+(i===j))]);
 for(let j=0;j<n;j++){let p=j;for(let i=j+1;i<n;i++)if(Math.abs(a[i][j])>Math.abs(a[p][j]))p=i;
 [a[j],a[p]]=[a[p],a[j]];a[j]=a[j].map(x=>x/a[j][j]);
 for(let i=0;i<n;i++)if(i!==j){let t=a[i][j];a[i]=a[i].map((x,k)=>x-t*a[j][k]);}}
 return a.map(r=>r.slice(n));}
const sub=(G,S)=>S.map(i=>S.map(j=>G[i][j]));
function det(M){let a=M.map(r=>r.slice()),v=1;
 for(let j=0;j<a.length;j++){let p=j;for(let i=j+1;i<a.length;i++)if(Math.abs(a[i][j])>Math.abs(a[p][j]))p=i;
 if(Math.abs(a[p][j])<1e-15)return 0;if(p!==j){[a[j],a[p]]=[a[p],a[j]];v=-v;}
 v*=a[j][j];for(let i=j+1;i<a.length;i++){let t=a[i][j]/a[j][j];for(let k=j+1;k<a.length;k++)a[i][k]-=t*a[j][k];}}
 return v;}
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);


const c=.5,b=.625,x0=.25,face=[[4,0],[4,1],[4,2],[0,1],[0,2],[1,2]],F=[4,0,1,2], re=[0,1,2,6,4,7];
const gg=Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>i===j?1:(i>=6||j>=6)?0:(i<4&&j<4)?c:(i>=4&&j>=4)?x0:b));
const GF=sub(gg,F),Q=inv(GF);
for(let a of [3,5]){
 const ar=re[a], v=F.map(f=>gg[f][a]),q=Q.map(r=>dot(r,v));
 for(let k=0;k<6;k++)gg[k][ar]=gg[ar][k]=2*dot(F.map(f=>gg[k][f]),q)-gg[k][a];
}
gg[6][7]=gg[7][6]=gg[3][5];
const pnorm=Math.sqrt(GF.flat().reduce((sum,x)=>sum+x,0));
for(let i=0;i<8;i++)gg[i][8]=gg[8][i]=-F.reduce((sum,j)=>sum+gg[i][j],0)/pnorm;
const X=[[4,5],[4,7]], Ed=[...face,...X].map(t=>[...t].sort((a,b)=>a-b));
const rawS=[0,1,2,3].map(i=>[4,5,...[0,1,2,3].filter(j=>j!==i)]);
const two=[...rawS,...rawS.map(s=>s.map(i=>re[i]))];
const fs={};
for(const s of two)for(let i=0;i<5;i++){
 const f=s.filter((_,k)=>k!==i).sort((a,b)=>a-b),k=f.join('');fs[k]??=[f,0];fs[k][1]++;
}
const ext=Object.values(fs).filter(f=>f[1]===1).map(f=>[...f[0],8]);
const simplex=[...two,...ext];
function calc(v){
 const G=gg.map(r=>[...r]);
 Ed.forEach(([i,j],k)=>G[i][j]=G[j][i]=G[i][j]+v[k]);
 const ts={};let minDet=Infinity;
 for(const s of simplex){
  const m=sub(G,s),R=inv(m);minDet=Math.min(minDet,det(m));
  for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
   const t=s.filter((_,k)=>k!==i&&k!==j).sort((a,b)=>a-b),key=t.join('');
   ts[key]??=[t,2*Math.PI];ts[key][1]-=A(R,i,j);
  }
 }
 const der=Ed.map(([i,j])=>Object.values(ts).reduce((ans,[t,E])=>{
  if(!t.includes(i)||!t.includes(j))return ans;
  const k=t.find(x=>x!==i&&x!==j),q=G[i][j];
  return ans+E*((G[i][k]+G[j][k])/(1+q)-1)/Math.sqrt(det(sub(G,t)));
 },0));
 return [der,Math.max(...Object.values(ts).map(x=>Math.abs(x[1]))),minDet];
}
function eig([[a,b],[c,d]]){const q=Math.sqrt((a-d)**2+4*b*c);return [(a+d-q)/2,(a+d+q)/2];}
const z=Ed.map(()=>0),K=-74.78238651803868;

const rr=1/3;
function orbit(alpha,beta){
 const th=[alpha,2*Math.PI/3+beta,4*Math.PI/3],v=z.slice();
 for(const [k,i,j] of [[3,0,1],[4,0,2],[5,1,2]])v[k]=rr*(Math.cos(th[i]-th[j])+.5);
 return v;
}
for(const t of [0,.01,.03,.05,.1]){
 const v=orbit(t,-t*.3),h=2e-5;
 const u=v.slice(),w=v.slice();u[6]+=h;w[6]-=h;
 const g=calc(v);
 log(t,g[1],(calc(u)[0][6]+calc(w)[0][6]-2*g[0][6])/h**2);
}

function probe(t,x,y){
 const th=[t,2*Math.PI/3-.3*t,4*Math.PI/3],rate=[1,-.3,0],v=orbit(t,-.3*t);
 v[6]+=x;v[7]+=y;
 const d=z.slice();
 for(const [k,i,j] of [[3,0,1],[4,0,2],[5,1,2]])d[k]=-rr*Math.sin(th[i]-th[j])*(rate[i]-rate[j]);
 const [g,m,dt]=calc(v);
 return [dot(d,g),m,dt,g[6],g[7]];
}

for(const x of [.01,.005,.0025,.00125,.000625]) {
 let a=probe(.1,x,0)[0], b=probe(.1,-x,0)[0];
 log(x,(a-b)/(2*x**3),(a+b)/x**4,probe(.1,x,x)[0]-2*a);
}

