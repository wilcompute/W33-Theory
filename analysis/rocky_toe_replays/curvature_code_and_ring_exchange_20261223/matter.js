'use strict';
function run(dx){
const x0=-24, xmax=28, rows=[];let y=Math.exp(x0),v=y;
function rhs(y,v){return [v,1-Math.exp(-3*y)-2*v]}
for(let i=0;i<=Math.round((xmax-x0)/dx);i++){let x=x0+i*dx;rows.push([x,y,v]);let a=rhs(y,v),b=rhs(y+dx*a[0]/2,v+dx*a[1]/2),c=rhs(y+dx*b[0]/2,v+dx*b[1]/2),d=rhs(y+dx*c[0],v+dx*c[1]);y+=dx*(a[0]+2*b[0]+2*c[0]+d[0])/6;v+=dx*(a[1]+2*b[1]+2*c[1]+d[1])/6;}
const C=rows.at(-1)[1]-rows.at(-1)[0]/2;
function evalAt(x){if(x<=x0)return [Math.exp(x),Math.exp(x)];let j=Math.min(rows.length-2,Math.floor((x-x0)/dx)),a=rows[j],b=rows[j+1],f=(x-a[0])/dx;return [a[1]+f*(b[1]-a[1]),a[2]+f*(b[2]-a[2])]}
function riccati(e,lambda){let end=-(4/3)*Math.log(e)-2*C,N=Math.ceil((end-x0)/dx),h=(end-x0)/N,p=1;const rhs=(x,p)=>{let [y,v]=evalAt(x);return 2*Math.exp(-3*y)-(1+2*v)*p-p*p-lambda*Math.exp(x-end)};
for(let i=0;i<N;i++){let x=x0+i*h,a=rhs(x,p),b=rhs(x+h/2,p+h*a/2),c=rhs(x+h/2,p+h*b/2),d=rhs(x+h,p+h*c);p+=h*(a+2*b+2*c+d)/6;if(p<-10)return -1e10}return p;}
let output=[];for(let e of [.3,.1,.03,.01,.003,.001,.0003,.0001,.00003,.00001]){let low=0,high=30*e*e;while(riccati(e,high)>0)high*=2;for(let i=0;i<45;i++){let mid=(low+high)/2;if(riccati(e,mid)>0)low=mid;else high=mid;}let lam=(low+high)/2,ratio=lam/(e*e);output.push({e,lambdaHodge:lam,diracSingularValue:Math.sqrt(lam),ratio,rootResidual:riccati(e,lam)});}
let maxFlat=0, maxCurvatureScaled=0;
for(let [x,y,v] of rows){let u=Math.exp(x+2*C),w=1-Math.exp(-3*y)-2*v;
let r= Math.exp(-3*y);
// scaled curvature components after dividing out 1/s, in orthonormal fibre frame
let vals=[2*w,-w,2*v-(1-r),-v,1-r,3*v*Math.sqrt(r)];
maxFlat=Math.max(maxFlat,Math.abs((2*w)+2*(2*v-(1-r))),Math.abs(-w-2*v+1-r));maxCurvatureScaled=Math.max(maxCurvatureScaled,...vals.map(z=>Math.abs(z)*(1+1/u)));}
return {dx,C,output,maxFlat,maxCurvatureScaled};
}
function main(){let fine=run(.004),coarse=run(.008);let maxRatioDifference=Math.max(...fine.output.map((r,i)=>Math.abs(r.ratio-coarse.output[i].ratio)));if(Math.abs(fine.output.at(-1).ratio-12)>.1||maxRatioDifference>.005||fine.maxFlat>1e-12)throw Error(JSON.stringify({fine,maxRatioDifference}));return {fine,coarse,maxRatioDifference};}
console.log(JSON.stringify(main(),null,2));