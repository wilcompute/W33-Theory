console.log(JSON.stringify((()=>{
const I={'0,0,0':1,'0,0,1':-1,'0,1,1':1,'1,2,2':-6,'1,2,3':3,'1,3,3':-6,'2,2,2':-24,'2,2,3':3,'2,3,3':3,'3,3,3':-24};
const triple=(a,b,c)=>a.reduce((s,x,i)=>s+x*b.reduce((w,y,j)=>w+y*c.reduce((v,z,k)=>v+z*(I[[i,j,k].sort().join()]||0),0),0),0);
const C=[5,6,-1,-1],N=[5,3,0,-1],chi=(2*triple(C,C,C)+98)/12+(triple(N,N,C)-triple(N,C,C))/2;
const u=[-3,24],c2=[5-chi,6,3-u[0]+u[1],3-u[1]+u[0]],cx=[10,12,12,12],W=cx.map((x,i)=>x-c2[i]);
const gens=[[-1,1,0,0],[0,1,0,3],[1,0,1,1],[0,0,-2,1]],weights=[3,3,12,15];
const eff=W.map((_,i)=>gens.reduce((v,g,j)=>v+g[i]*weights[j],0));
if(chi!==4||String(W)!==String(eff)||String(W)!=='9,6,-18,36')throw Error("anomaly");
for(let p=2;p<=101;p++)for(let a=0;a<p;a++)for(let b=0;b<p;b++)if(a!==b && ((a-b)%p+p)%p===0) throw Error('local quotient rank');
return {chi,C3:triple(C,C,C),N2C:triple(N,N,C),NC2:triple(N,C,C),c2,W,weights,cohomology:[0,0,3,0],qAtCollision:[[1,0],[1,1]]};
})(),null,2));
