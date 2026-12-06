function traceMedium(){
 const ok=(x,s)=>{if(!x)throw Error(s)},rows=[];
 for(let gamma of [.01,.05,.1,.3333333333333333,.6]){let a=1.5*gamma,ct=1,cl=gamma+1/3,coeff=gamma/4;let deformations=[];for(let h of [.01,.001,.0001]){let E=((Math.exp(h)+Math.exp(-h)+1)/3)**a;let q=(E-1)/(2*h*h);ok(Math.abs(q-coeff)<1e-5,"shear");deformations.push({h,coeff:q})}
 let aniso=[];for(let ratio of [1/3,.4,.5,.6,.7,.8,.9,.99]){let speed=1+2*(a-1)*ratio;aniso.push({largestEigenvalueFraction:ratio,minimumSpeedSquared:speed,stable:speed>0})}
 rows.push({gamma,w:gamma-1,cT2:ct,cL2:cl,kappa:9*gamma/4,tensorMassOverH2:6*gamma,kinetic:gamma/2,principalStabilityMaxEigenFraction:1/(2*(1-a)),deformations,aniso})}
 // numerical full principal symbol on arbitrary positive diagonal rest strains; eigenvalue by rank-one update.
 let checks=0,max=0;for(let gamma of [.01,.05,.3,.6])for(let b of [[1,1,1],[2,1,1],[3,1,1],[1,2,3],[10,1,1]])for(let n of [[1,0,0],[0,1,0],[1,1,1],[1,2,3]]){let r=Math.hypot(...n),v=n.map((x,i)=>x/r*Math.sqrt(b[i])),X=b.reduce((a,c)=>a+c,0),A=v.map((x,i)=>v.map((y,j)=>+(i===j)+(3*gamma-2)*x*y/X)),eig=1+(3*gamma-2)*v.reduce((s,x)=>s+x*x,0)/X;let err=Math.max(...A.map((r,i)=>Math.abs(r.reduce((s,x,j)=>s+x*v[j],0)-eig*v[i])));max=Math.max(max,err);checks++;ok(eig<=1+1e-12,"subluminal real eigenmode")}
 return {rows,principalSymbolChecks:checks,maxEigenvectorResidual:max};
}
console.log(JSON.stringify(traceMedium(),null,2));
