'use strict';
function model(){
const assert=(q,m)=>{if(!q)throw Error(m||'assert')};
function run(h){let x=-24,Y=Math.exp(x),V=Y,P=1,rows=[];
function rhs(v){let [y,w,p]=v,b=Math.exp(-3*y);return [w,1-b-2*w,2*b-(1+2*w)*p-p*p]}
for(let i=0;i<=Math.round(50/h);i++){if(i%1===0)rows.push({x,Y,V,P});assert(V>=0&&V<.5000001&&P>0,'positive');let v=[Y,V,P],a=rhs(v),b=rhs(v.map((z,j)=>z+h*a[j]/2)),c=rhs(v.map((z,j)=>z+h*b[j]/2)),d=rhs(v.map((z,j)=>z+h*c[j]));[Y,V,P]=v.map((z,j)=>z+h*(a[j]+2*b[j]+2*c[j]+d[j])/6);x+=h}
const C=rows.at(-1).Y-rows.at(-1).x/2,out=[];
for(let e of [.5,.2,.1,.03,.01,.003,.001,.0001,.00001]){let logu=-(4/3)*Math.log(e),target=logu-2*C,idx=rows.findIndex(r=>r.x>=target);let lo=rows[idx-1],hi=rows[idx],f=(target-lo.x)/(hi.x-lo.x),v=[lo.Y+f*(hi.Y-lo.Y),lo.V+f*(hi.V-lo.V),lo.P+f*(hi.P-lo.P)];let [y,w,p]=v,u=Math.exp(logu),g=Math.exp(-y),energy=Math.sqrt(u)*Math.exp(2*y)*p/(1+u**(-1.5))**2;let logE=.5+2*w+rhs(v)[2]/p+3*u**(-1.5)/(1+u**(-1.5));out.push({e,u,radialHYMperp:g/e**(2/3),coneRatio:g*Math.sqrt(u),v:w,energyOverSqrtT:energy,phase:(4*Math.PI/3)*logE});}
return{h,C,rows:out,endSlope:rows.at(-1).V,endY:rows.at(-1).Y};
}
let fine=run(.0025),coarse=run(.005);let maxDiff=Math.max(...fine.rows.map((r,i)=>Math.abs(r.energyOverSqrtT-coarse.rows[i].energyOverSqrtT)));return {fine,coarse,maxDiff};
}
console.log(JSON.stringify(model(),null,2));