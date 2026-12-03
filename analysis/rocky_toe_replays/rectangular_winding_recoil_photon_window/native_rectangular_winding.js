function runs(l){let total=0n,D=6n**BigInt(l-1),full=(1<<l)-1;
function visit(p=0,d=1n){if(p===full){if(D%d)throw Error("denominator");total+=D/d;return;}
for(let j=0;j<l;j++)if(!(p>>j&1)){let q=p|1<<j,r=0;for(let k=0;k<l;k++)r+=((q>>k&1)&&!(q>>((k+l-1)%l)&1))?1:0;visit(q,d*BigInt(r||1));}}visit();if(total%D)throw Error("sum");return Number(total/D);}
let Lx=5,Ly=6,zx=new Set(),zy=new Set(),xx=new Set(),xy=new Set();
let e=(x,y,t)=>2*(x+Lx*y)+t;
for(let x=0;x<Lx;x++){zx.add(e(x,0,0));xx.add(e(x,0,1));}
for(let y=0;y<Ly;y++){zy.add(e(0,y,1));xy.add(e(0,y,0));}
let pairing=[zx,zy].map(Z=>[xx,xy].map(X=>[...Z].filter(q=>X.has(q)).length%2));
let r5=runs(5),r6=runs(6);
if(r5!==70||r6!==252||String(pairing)!=="0,1,1,0")throw Error("replay");
let A=Ly*16*r5/8**5,B=Ly*(5/64)*r5/4**4,C=Lx*(5/64)*r6/4**5;
if(A!==105/512||B!==525/4096||C!==1575/16384)throw Error("coefficients");
let E=[-A-B,-A+B,A-B,A+B].sort((a,b)=>a-b);
console.log({pairing,r5,r6,A,B,C,E,crossover:(A/B)**.2,width:E[3]-E[0]});
