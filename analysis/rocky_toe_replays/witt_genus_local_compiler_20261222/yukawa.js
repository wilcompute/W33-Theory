console.log(JSON.stringify((()=>{
const A=[[1,2,1,1],[-1,1,2,-1],[0,2,1,-3],[0,1,2,3],[1,1,1,-2],[-1,1,1,2],[0,2,2,0],[0,1,1,0]], pairs=(x,y)=>[x,y], col=(x,y)=>!x||!y?[[x+y,1]]:x===y?[[2*x,1],[-x,-1]]:[[3,1],[0,1]], weak=(x,y)=>x*y===4?[[3,1],[1,-1]]:[[x*y,1]], R=new Map();function add(k,m){R.set(k.join(","),(R.get(k.join(","))||0)+m);}
for(let i=0;i<8;i++)for(let j=i;j<8;j++){const x=A[i],y=A[j];for(const [c,ec] of col(x[0],y[0]))for(const [l,el] of weak(x[1],y[1]))for(const [r,er] of weak(x[2],y[2]))if(i!==j||ec*el*er===1)add([c,l,r,x[3]+y[3]],1)}
for(const [c,l,r,q] of A)add([-c,l,r,-q],-1);
const P=[[1,-.3,-5/3],[1,33/7,-152/21],[-4,12,-16/3]], dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
function I([c,l,r,q]){let dd=[1,3,6,8][Math.abs(c)], dc=[0,1/2,5/2,3][Math.abs(c)],dl=l*(l*l-1)/12,dr=r*(r*r-1)/12;return [dd*l*dr+dd*l*r*(q/6)**2,dd*r*dl,l*r*dc];}
const B=[...R].filter(([_,m])=>m>0).map(([k,m])=>[k.split(",").map(Number),m]);
const D=(a)=>a.reduce((s,[[c,l,r],m])=>s+m*[1,3,6,8][Math.abs(c)]*l*r,0), total=a=>P.map(p=>a.reduce((z,[k,m])=>z+m*Math.abs(dot(p,I(k))),0)), sum=a=>[0,1,2].map(i=>a.reduce((z,[k,m])=>z+m*I(k)[i],0));
const A78=[...A.slice(0,4).flatMap(([c,l,r,q])=>[[c,l,r,q],[-c,l,r,-q]]),[1,2,2,-2],[-1,2,2,2],[1,1,1,4],[-1,1,1,-4],[3,1,1,0],[0,3,1,0],[0,1,3,0],[0,1,1,0],[0,1,1,0]].map(k=>[k,1]); const A0=A.map(k=>[k,1]), n27=total(A0), n351=total(B), n78=total(A78), eps=n27.map((v,i)=>(2*(v+n351[i])+n78[i]/2)/(6*Math.PI)), d=[15.291644934864266,15.09255525826076,14.880718524368408],b=21/(12*Math.PI), lower=[-3.270064554571727,-6.474778782506177], cx=[.2,8];
function H(x){const f=Math.sqrt(.6*(x*x-1));return b*(16*Math.log(2/x)+24*Math.log1p(1/f)+8*Math.log1p(3/f));}
const cuts=[96,1.626], cases=cuts.map((x,j)=>{const below=(lower[j]-dot(P[j],d)-b*cx[j]*Math.log(x))/eps[j], above=(dot(P[2],d)-H(x))/eps[2];return {x,below,above,minFactor:Math.exp(Math.min(above,below))}});
if(D(B)!==351||sum(B).some((x,i)=>Math.abs(x-[140,84,84][i])>1e-9)||D(A78)!==78||cases.some(q=>q.minFactor<1.25))throw Error("threshold certificate");
return {D:D(B),norm27:n27,norm351:n351,norm78:n78,index:sum(B),n:B.length,cases};
})(),null,2));