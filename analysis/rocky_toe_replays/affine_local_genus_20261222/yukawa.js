console.log(JSON.stringify((()=>{
const A=[[1,2,1,1],[-1,1,2,-1],[0,2,1,-3],[0,1,2,3],[1,1,1,-2],[-1,1,1,2],[0,2,2,0],[0,1,1,0]], pairs=(x,y)=>[x,y], col=(x,y)=>!x||!y?[[x+y,1]]:x===y?[[2*x,1],[-x,-1]]:[[3,1],[0,1]], weak=(x,y)=>x*y===4?[[3,1],[1,-1]]:[[x*y,1]], R=new Map();function add(k,m){R.set(k.join(","),(R.get(k.join(","))||0)+m);}
for(let i=0;i<8;i++)for(let j=i;j<8;j++){const x=A[i],y=A[j];for(const [c,ec] of col(x[0],y[0]))for(const [l,el] of weak(x[1],y[1]))for(const [r,er] of weak(x[2],y[2]))if(i!==j||ec*el*er===1)add([c,l,r,x[3]+y[3]],1)}
for(const [c,l,r,q] of A)add([-c,l,r,-q],-1);
const P=[[1,-.3,-5/3],[1,33/7,-152/21],[-4,12,-16/3]], dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
function I([c,l,r,q]){let dd=[1,3,6,8][Math.abs(c)], dc=[0,1/2,5/2,3][Math.abs(c)],dl=l*(l*l-1)/12,dr=r*(r*r-1)/12;return [dd*l*dr+dd*l*r*(q/6)**2,dd*r*dl,l*r*dc];}
const B=[...R].filter(([_,m])=>m>0).map(([k,m])=>[k.split(",").map(Number),m]);
const D=(a)=>a.reduce((s,[[c,l,r],m])=>s+m*[1,3,6,8][Math.abs(c)]*l*r,0), total=a=>P.map(p=>a.reduce((z,[k,m])=>z+m*Math.abs(dot(p,I(k))),0)), sum=a=>[0,1,2].map(i=>a.reduce((z,[k,m])=>z+m*I(k)[i],0));
const sing=a=>a.filter(([[c,l,r,q]])=>c===0&&l===1&&r===1&&q===0);
const s27=sing(A.map(k=>[k,1])),s351=sing(B); const charge16=[1],charge10=[-2],charge1=[4];
const psi351Singlets=[2*charge1[0],2*charge10[0]]; const crossSources=[...s27,...s351].map(([[,,,q],m])=>q*m);
if(s27.length!==1||s351.length!==1||s351[0][1]!==2||crossSources.some(x=>x))throw Error("LR singlets");
return {s27,s351,psi351Singlets,sourceBL:crossSources.reduce((a,b)=>a+b,0),adjointCasimirDegrees:[2,5,6,8,9,12],vectorMassRanks:{LR:78-15,PS:78-21},extraPSColorGaugeBosons:6};
})(),null,2));