
const log=console.log;
const range=n=>Array.from({length:n},(_,i)=>i), dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const norm=a=>Math.sqrt(dot(a,a));
const times=(a,k)=>a.map(x=>x*k);
const add=(a,b,k=1)=>a.map((x,i)=>x+k*b[i]);
const E=range(6).map(i=>range(6).map(j=>Math.sqrt(6/5)*((i===j)-1/6)));
const rot=[3,4,5].map((i,j)=>{let v=add(E[j],E[i],.2);return times(v,1/norm(v));});
const base=range(6).map(i=>range(6).filter(j=>i!==j));
const refined=[[1,2,3,4,5],[2,3,4,5,6],[3,4,5,6,7]];
const fine=refined.map((f,c)=>f.map(o=>[...f.filter(j=>j!==o),6+c]));
const whole=[...base.slice(1),...fine[0].slice(1),...fine[1].slice(1),...fine[2]];
const nominal=E.map(v=>v.slice());
for(let f of refined){let a=f.map(i=>nominal[i]).reduce((a,b)=>add(a,b));nominal.push(times(a,1/norm(a)));}
function inv(A){
 let d=1,T=A.map((r,i)=>[...r,...A.map((_,j)=>+(i===j))]);
 for(let i=0;i<A.length;i++){
 let z=T[i][i];if(z<=0)throw Error('nonpositive simplex');d*=z;T[i]=T[i].map(x=>x/z);
 for(let j=0;j<A.length;j++)if(i!==j){let a=T[j][i];T[j]=T[j].map((x,k)=>x-a*T[i][k]);}}
 return [T.map(r=>r.slice(A.length)),d];
}
function gram(p) {
 let V=E.map(v=>v.slice()),D=range(9).map(()=>range(6).map(()=>0));
 for(let r=0;r<3;r++){let a=p[r],i=3+r;V[i]=add(times(E[i],Math.cos(a)),rot[r],Math.sin(a));D[i]=add(times(E[i],-Math.sin(a)),rot[r],Math.cos(a));}
 for(let r=0;r<3;r++)V.push(times(nominal[6+r],Math.sqrt(1-p[3+r])));
 let G=V.map(v=>V.map(w=>dot(v,w))), DG=range(6).map(k=>range(9).map(i=>range(9).map(j=>{
 if(i===j)return 0;
 if(k<3)return (i===3+k?dot(D[i],V[j]):0)+(j===3+k?dot(D[j],V[i]):0);
 let idx=3+k;
 return i===idx||j===idx?-G[i][j]/(2*(1-p[k])):0;
 })));
 for(let i=0;i<9;i++)G[i][i]=1;
 return [G,DG];
}
function grad(S,G,DG,boundary){
 let ts=new Map, min=1;
 for(let v of S){
 const [Q,d]=inv(v.map(i=>v.map(j=>G[i][j])));min=Math.min(min,d);
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
 let t=v.filter((_,k)=>k!==i&&k!==j).sort((a,b)=>a-b),key=t.join(',');
 if(!ts.has(key))ts.set(key,[t,boundary&&!t.includes(boundary)?Math.PI:2*Math.PI]);
 ts.get(key)[1]-=Math.acos(-Q[i][j]/Math.sqrt(Q[i][i]*Q[j][j]));
 }}
 let g=range(6).map(()=>0),maxcurv=0;
 for(let [t,e] of ts.values()){
 let [i,j,k]=t,a=G[i][j],b=G[i][k],c=G[j][k];
 let det=Math.sqrt(1+2*a*b*c-a*a-b*b-c*c);
 let w=[((b+c)/(1+a)-1)/det,((a+c)/(1+b)-1)/det,((a+b)/(1+c)-1)/det];
 for(let r=0;r<6;r++){let d=DG[r];g[r]+=e*(w[0]*d[i][j]+w[1]*d[i][k]+w[2]*d[j][k]);}
 maxcurv=Math.max(maxcurv,Math.abs(e));
 }
 return [g,min,maxcurv];
}
function calc(p){
 const [G,DG]=gram(p), full=grad(whole,G,DG,false), rough=grad(base,G,DG,false);
 const cells=range(3).map(i=>add(grad(fine[i],G,DG,6+i)[0],grad([refined[i]],G,DG,6+i)[0],-1));
 const sum=cells.reduce((a,b)=>add(a,b),rough[0]);
 if(norm(add(sum,full[0],-1))>1e-11)throw Error('cell sum mismatch');
 return {full,cells,coarse:rough,cmder:norm(add(sum,full[0],-1))};
}
function field(k,p,one){
 const {cells,full}=calc(p), r=range(6).map(i=>+(i===k));
 if(one){r[3+k]=-full[0][k]/full[0][3+k];}
 else for(let i=0;i<3;i++)r[3+i]=-(cells[i][k]+range(i).reduce((s,j)=>s+cells[i][3+j]*r[3+j],0))/cells[i][3+i];
 if(Math.abs(dot(r,full[0]))>1e-11)throw Error('action not preserved');
 return r;
}
function flow(which,p,h,one){for(let j=0;j<4;j++){
 const d=h/4,k1=field(which,p,one),k2=field(which,add(p,k1,d/2),one),k3=field(which,add(p,k2,d/2),one),k4=field(which,add(p,k3,d),one);
 p=p.map((x,i)=>x+d*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6);
}return p;}
const p=[.03,-.045,.066,.035,.021,.027];
log('dimensions',whole.length,'triple-apex simplices',whole.filter(s=>[6,7,8].every(i=>s.includes(i))));
log('geometric stationary',calc([.03,-.045,.066,0,0,0]));
log('off shell',calc(p));
for(const one of [true,false]) for(const [i,j] of [[0,1],[1,2],[2,0]]) for(const eps of [.0002,.00005]){
 let q=p;
 for(const [k,t] of [[i,1],[j,1],[i,-1],[j,-1]])q=flow(k,q,t*eps,one);
 log('commutator',one,i,j,eps,times(add(q,p,-1),eps**-2));
}


