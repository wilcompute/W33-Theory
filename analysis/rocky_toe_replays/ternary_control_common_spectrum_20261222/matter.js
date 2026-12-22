console.log(JSON.stringify((()=>{
const Z=4*Math.PI/(.534498**2*.6),W=4*Math.PI/.55157**2,G=4*Math.PI/.6052**2,tw=2*Math.PI,F=Z-W-2*G/3,goal=20*Math.PI-76,v=1e12;
const n=[3,-3,-2],partners=[[80,48,48],[4,0,6],[6,6,0],[15,9,9]];if(partners.some(a=>a.reduce((s,x,i)=>s+x*n[i],0)))throw Error('null');
const scale=v*Math.exp((F-goal)*3*tw/23),at=[];
for(let q of [3e14,3e16,2.435e18,1.22e19]){let l=Math.log(q/v),gap=F-goal-23*l/(3*tw),color=G+7*l/tw-45,oneE=2*l/(3*Math.PI),count=color<0?null:Math.max(0,Math.ceil((gap-2*color)/oneE));at.push({q,gap,color,ratio:Math.exp(gap*3*Math.PI/2),maxThree:color<0?null:3*oneE+2*color,minCount:count,vpNeeded:v*Math.exp(gap*6*Math.PI/21)});}
return {F,goal,scale,at};
})(),null,2));
