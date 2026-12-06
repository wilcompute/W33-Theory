function energy(){
 const ok=(x,s)=>{if(!x)throw Error(s)},roots=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let a of [-1,1])for(let b of [-1,1]){let v=[0,0,0];v[i]=a/Math.sqrt(2);v[j]=b/Math.sqrt(2);roots.push([v,1/15])}for(let i=0;i<3;i++)for(let a of [-1,1]){let v=[0,0,0];v[i]=a;roots.push([v,1/30])}
 function speeds(s,d){let ct=(s*s+3*s+d)/(5*(3-s)),ca=-s/3+d/(3*(3-s)),cl=ca+4*ct/3;return {s,slope:d,w:-s/3,cT2:ct,cL2:cl,ca2:ca}}
 let grid=0,maxS=0;for(let i=1;i<300;i++){let s=i/100;for(let j=-2000;j<=2000;j++){let d=j/100,{cT2,cL2}=speeds(s,d);if(cT2>0&&cT2<=1&&cL2>0&&cL2<=1){grid++;maxS=Math.max(s,maxS);ok(s<1.8+1e-12,"bound")}}}
 let mixture=[];for(let a of [.1,.5,1,2,10]){let terms=[[.1,0],[.3,1],[.6,2.5]].map(([w,s])=>[w*a**s,s]),E=terms.reduce((s,x)=>s+x[0],0),s=terms.reduce((a,[w,s])=>a+w*s,0)/E,d=terms.reduce((a,[w,t])=>a+w*(t-s)**2,0)/E;mixture.push({a,...speeds(s,d)})}
 // Test arbitrary smooth log E at a=1: E(l)=exp(s log l + slope (log l)^2/2)
 const deform=(h,s,d)=>roots.reduce((a,[v,w])=>{let l=Math.sqrt(Math.exp(h)*v[0]**2+Math.exp(-h)*v[1]**2+v[2]**2),u=Math.log(l);return a+w*Math.exp(s*u+d*u*u/2)},0);
 let tests=[];for(let [s,d] of [[1.4,0],[1.7,-2.6],[1.79,-2.62],[1.9,-3],[2.85,-10]]){let h=1e-4,coeff=(deform(h,s,d)+deform(-h,s,d)-2)/(4*h*h),expected=(s*s+3*s+d)/60;ok(Math.abs(coeff-expected)<2e-7,"strain");tests.push({...speeds(s,d),coeff,expected})}
 let relaxed=[];for(let s of [2.4,2.7,2.85,2.97]){let gamma=1-s/3,target=.8,k0=3*s*(s+3)/20,k1=9*gamma*target/4,Delta=.1,g=Math.sqrt(Delta*(k0-k1)),h=.0001,evalE=h=>{let a=[Math.exp(-h),Math.exp(h),1],Q=a.reduce((s,x)=>s+x*x,0)/a.reduce((s,x)=>s+x,0)**2-1/3;return deform(h,s,0)+(Delta-Math.sqrt(Delta*Delta+4*g*g*Q))/2},coeff=(evalE(h)+evalE(-h)-2)/(4*h*h);ok(Math.abs(coeff-k1/9)<1e-6,"relax");relaxed.push({s,gamma,w:-s/3,bareKappa:k0,relaxedKappa:k1,gOverE0:g,DeltaOverE0:Delta,cT2:target,cL2:-s/3+4*target/3,tensorOverH2:6*gamma*target,cancellation:1-k1/k0,coeff,globalEnergyLowerBound:1-g*Math.sqrt(2/3)})}
 return {grid,maxS,mixture,tests,relaxed};
}
console.log(JSON.stringify(energy(),null,2));
