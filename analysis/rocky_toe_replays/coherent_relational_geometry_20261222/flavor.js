console.log(JSON.stringify((()=>{
const O=[[1,0,1],[0,-1,1],[-1,1,1],[-1,0,-1],[0,1,-1],[1,-1,-1]],F=new Map();
for(const [a,b,x] of O)for(const [c,d,y] of O){const p=[a+c,b+d].join(',');F.set(p,(F.get(p)??0)-x*y);}
const shell={};for(const [p,n] of F){const [a,b]=p.split(',').map(Number),q=a*a+a*b+b*b;shell[q]=(shell[q]??0)+n*n;}
if(JSON.stringify(shell)!=='{"0":36,"1":24,"3":24,"4":6}')throw Error('shell');
const rho=m=>Object.entries(shell).filter(([q])=>+q).reduce((z,[q,n])=>z+n*m/(m+Number(q))/36,0);
if(Math.abs(rho(1)-8/15)>1e-15)throw Error('mass matching');
const w=.8887883055798841**2/6;
const out=[.01,.1,1,10,100].map(m=>{
 const p=rho(m),A=3.5+p;const cap=5/(A+Math.sqrt(A*A-10*p));
 return {m,rho:p,cStability:cap,schurSup:3*w/(2.5-cap*p)};
});
return {shellNorms:shell,denominator:36,out,limitingSchurSup:3*w*Math.sqrt(2/5)};
})(),null,2));
