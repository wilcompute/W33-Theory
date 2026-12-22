console.log(JSON.stringify((()=>{
const N=10,z=()=>Array.from({length:N},()=>Array(N).fill(0)), add=(...q)=>q[0].map((r,i)=>r.map((_,j)=>q.reduce((v,x)=>v+x[i][j],0))), sc=(c,A)=>A.map(r=>r.map(x=>c*x)), mul=(A,B)=>A.map((r,i)=>r.map((_,j)=>r.reduce((v,x,k)=>v+x*B[k][j],0))), diag=d=>d.map((d,i)=>Array.from({length:N},(_,j)=>i===j?d:0)), tr0=A=>add(A,diag(Array(N).fill(-A.reduce((s,r,i)=>s+r[i],0)/N))), trace2=(A,B)=>A.flat().reduce((r,x,i)=>r+x*B.flat()[i],0),dot=(x,y)=>x.reduce((u,v,i)=>u+v*y[i],0);
const S=diag([8,8,8,8,8,8,-12,-12,-12,-12]),cart=t=>{const A=z();t.forEach((x,i)=>{A[2*i][2*i+1]=x;A[2*i+1][2*i]=-x;});return A;},A=cart([1,1,1,0,0]),mA=-8,mS=161/40;
const b=[];for(let i=0;i<N;i++)for(let j=i+1;j<N;j++){const X=z(),Y=z();X[i][j]=Y[i][j]=Y[j][i]=Math.SQRT1_2;X[j][i]=-Math.SQRT1_2;b.push([X,z()],[z(),Y]);}for(let i=1;i<N;i++){const v=Array(N).fill(0),r=Math.sqrt(i*(i+1));for(let j=0;j<i;j++)v[j]=1/r;v[i]=-i/r;b.push([z(),diag(v)]);}
const flat=u=>u[0].flat().concat(u[1].flat()),B=b.map(flat);
const F=b.map(([X,Y])=>flat([sc(-1,add(sc(mA,X),sc(1/2,add(mul(S,X),mul(X,S),mul(A,Y),mul(Y,A))))),add(sc(mS,Y),tr0(add(sc(1/2,add(mul(A,X),mul(X,A))),mul(S,Y),mul(Y,S))))]));
let M=B.map(x=>F.map(y=>dot(x,y))), n=M.length, V=M.map((r,i)=>r.map((_,j)=>i===j?1:0)),asym=Math.max(...M.flatMap((r,i)=>r.map((x,j)=>Math.abs(x-M[j][i]))));
for(let it=0;it<20000;it++){let k=0,l=1,a=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(M[i][j])>a){a=Math.abs(M[i][j]);k=i;l=j;}if(a<1e-11)break;const th=.5*Math.atan2(2*M[k][l],M[l][l]-M[k][k]),c=Math.cos(th),s=Math.sin(th);let x=M[k][k],y=M[l][l],u=M[k][l];for(let i=0;i<n;i++){if(i!==k&&i!==l){x=M[i][k];y=M[i][l];M[i][k]=M[k][i]=c*x-s*y;M[i][l]=M[l][i]=s*x+c*y;}x=V[i][k];y=V[i][l];V[i][k]=c*x-s*y;V[i][l]=s*x+c*y;}x=M[k][k];y=M[l][l];M[k][k]=c*c*x-2*c*s*u+s*s*y;M[l][l]=s*s*x+2*c*s*u+c*c*y;M[k][l]=M[l][k]=0;}
const C=[cart([1/3,1/3,1/3,.5,.5]),cart([0,0,0,.5,-.5]),cart([.5,-.5,0,0,0])], G=C.map(T=>b.map(pair=>flat(pair.map(Y=>add(mul(T,Y),sc(-1,mul(Y,T)))))));
const labs=[];for(let i=0;i<n;i++){const m=Math.abs(M[i][i]), v=V.map(r=>r[i]);let o=labs.find(o=>Math.abs(o.m-m)<1e-7);if(!o){o={m,d:0,T:[0,0,0]};labs.push(o);}o.d++;G.forEach((arr,k)=>{let norm=0;for(let j=0;j<200;j++)norm+=arr.reduce((a,r,l)=>a+v[l]*r[j],0)**2;o.T[k]+=norm;});}
labs.sort((a,b)=>a.m-b.m);
const residue=Math.max(...M.flatMap((r,i)=>r.map((x,j)=>i===j?0:Math.abs(x))));if(residue>1e-9||asym>1e-12||labs[0].d!==30||labs.reduce((a,r)=>a+r.d,0)!==99)throw Error("spectrum");
const aLow=[47.5402081369316,30.90744474173924,30.119281475631592], x=[26/3,6,4], l=[8/3,0,1], U=[5/3,1,1], sum=x.map((v,i)=>v+l[i]), Btot=[-2/3,2,5], w=[3,-9,4], tw=2*Math.PI, vec=(g)=>x.map((u,i)=>2*u*Math.log(Math.sqrt(802)*g)+2*l[i]*Math.log(2*Math.sqrt(2)*g)), off=aLow.map((_,i)=>-labs.slice(1).reduce((a,j)=>a+j.T[i]*Math.log(j.m),0));
if(Math.abs(dot(w,U))>1e-12||Math.abs(dot(w,Btot))>1e-12)throw Error("w");
const invariantObserved=dot(w,aLow), invariantModel=dot(w,off.map((v,i)=>v+vec(1)[i]))/tw;
const alphaGuess=33.71309132625935,gGuess=Math.sqrt(4*Math.PI/alphaGuess), lt=(tw*(aLow[1]-alphaGuess)-off[1]-vec(gGuess)[1])/2, predicted=U.map((u,i)=>u*alphaGuess+(Btot[i]*lt+off[i]+vec(gGuess)[i])/tw);
if(Math.abs(dot(w,sum))>1e-12||Math.abs(invariantObserved-invariantModel)<1)throw Error('invariant');
return {labs,asym,residue,off,predicted,invariantObserved,invariantModel,delta:invariantObserved-invariantModel};
})(),null,2));
