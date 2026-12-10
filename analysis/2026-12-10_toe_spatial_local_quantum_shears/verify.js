"use strict";
function verify(){
const ck=(x,m)=>{if(!x)throw Error(m)},I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),K=[[1,-.5,0],[-.5,1.5,-.5],[0,-.5,1]],dt=.4;
function classical(n){let x=[0,0,0],p=[1,0,0],mv=v=>K.map(r=>sum(r.map((a,i)=>a*v[i])));for(let k=0;k<n;k++){let v=mv(x);p=p.map((a,i)=>a-dt*v[i]/2);x=x.map((a,i)=>a+dt*p[i]);v=mv(x);p=p.map((a,i)=>a-dt*v[i]/2)}return x.map(a=>-a)}
function run(D){let N=D**3,stride=[1,D,D*D],occ=I(N).map(i=>stride.map(s=>Math.floor(i/s)%D)),coef=I(D).map(n=>Math.sqrt(n/2)),mat=[[],[]];
for(let a=0;a<N;a++){let ns=occ[a],v=[],p=[],diag=0,diagP=0;
for(let j=0;j<3;j++){let n=ns[j],s=stride[j],up=n<D-1?coef[n+1]:0,down=coef[n],d=up*up+down*down;diag+=K[j][j]*d/2;diagP+=d/2;if(n>=2){let c=coef[n]*coef[n-1]/2;v.push([a-2*s,K[j][j]*c]);p.push([a-2*s,-c])}if(n+2<D){let c=coef[n+1]*coef[n+2]/2;v.push([a+2*s,K[j][j]*c]);p.push([a+2*s,-c])}}
for(let j=0;j<2;j++)for(let d of [-1,1])for(let e of [-1,1]){let n=ns[j],m=ns[j+1];if(n+d<0||n+d>=D||m+e<0||m+e>=D)continue;v.push([a+d*stride[j]+e*stride[j+1],-.5*coef[n+(d===1?1:0)]*coef[m+(e===1?1:0)]])}
v.push([a,diag]);p.push([a,diagP]);mat[0].push(v);mat[1].push(p)}
function apply(v,kind,t){let [r,i]=v,A=mat[kind],norm=Math.max(...A.map(l=>sum(l.map(x=>Math.abs(x[1]))))),steps=Math.max(1,Math.ceil(norm*Math.abs(t)/1.25)),h=t/steps;
for(let s=0;s<steps;s++){let ar=r.slice(),ai=i.slice(),br=r.slice(),bi=i.slice();for(let k=1;k<=20;k++){let cr=new Float64Array(N),ci=new Float64Array(N),c=h/k;for(let j=0;j<N;j++){let rr=0,ii=0;for(let [l,w] of A[j]){rr+=w*br[l];ii+=w*bi[l]}cr[j]=c*ii;ci[j]=-c*rr;ar[j]+=cr[j];ai[j]+=ci[j]}br=cr;bi=ci}r=ar;i=ai}return [r,i]}
function xmatrix(u,v,j){let [ur,ui]=u,[vr,vi]=v,im=0,s=stride[j];for(let a=0;a<N;a++){let n=occ[a][j],rr=0,ii=0;if(n){rr+=coef[n]*vr[a-s];ii+=coef[n]*vi[a-s]}if(n+1<D){rr+=coef[n+1]*vr[a+s];ii+=coef[n+1]*vi[a+s]}im+=ur[a]*ii-ui[a]*rr}return Math.SQRT2*im}
let vec=k=>[Float64Array.from({length:N},(_,i)=>+(i===k)),new Float64Array(N)],u=vec(0),v=vec(1),rows=[];
for(let n=1;n<=4;n++){for(let [kind,t] of [[0,dt/2],[1,dt],[0,dt/2]]){u=apply(u,kind,t);v=apply(v,kind,t)}let actual=I(3).map(j=>xmatrix(u,v,j)),target=classical(n),tail=0,norm=0;for(let a=0;a<N;a++){let p=u[0][a]**2+u[1][a]**2;norm+=p;if(occ[a].includes(D-1))tail+=p}ck(Math.abs(norm-1)<1e-10,"unitarity");for(let j=n;j<3;j++)ck(Math.abs(actual[j])<1e-10,"outside causal support");rows.push({n,actual,target,maxError:Math.max(...actual.map((x,j)=>Math.abs(x-target[j]))),tail,normError:Math.abs(norm-1)})}return {D,rows}}
let runs=[4,8,12,16].map(run);ck(runs[3].rows[3].maxError<runs[0].rows[3].maxError,"convergence");return {K,dt,runs};
}
console.log(JSON.stringify(verify(),null,2));
