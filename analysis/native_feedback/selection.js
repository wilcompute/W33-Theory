function selection(){
 const rows=[];for(let m=2;m<=6;m++){let r=3**m,N=r*r,wc=1-3/r,sec=[[1,0,N],[(N-3+2*r)/4,N/3-1-2*r/3,2*N/3-r/3],[(N-3-2*r)/4,N/3-1+2*r/3,2*N/3+r/3],[(N-1)/4,N/3-3,2*N/3-r],[(N-1)/4,N/3-3,2*N/3+r]],left=N,right=2*N/3-r;
 let constrained=[];for(let t of [0,.25,.5,.75,1]){let b=(1-t)*left+t*right,a=t*(N/3-3);if(Math.abs(a+wc*b-N*wc)>1e-8)throw Error("dual");constrained.push({t,b,a,dual:wc})}
 let thermal=[];for(let beta of [.1,1,10]){let e=sec.map(([g,a,b])=>a+wc*b),lo=Math.min(...e),p=sec.map(([g],i)=>g*Math.exp(-beta*(e[i]-lo))),z=p.reduce((a,b)=>a+b),mean=p.reduce((s,x,i)=>s+x*sec[i][2],0)/z,v=p.reduce((s,x,i)=>s+x*(sec[i][2]-mean)**2,0)/z;thermal.push({beta,meanSlope:mean,curvature:-beta*v})}
 rows.push({m,N,wc,slopeJump:left-right,constrained,thermal,degreeNormalizedSlopeJump:(left-right)/N,normalizedNonconstantBandWidth:(sec[4][1]+sec[4][2]-sec[3][1]-sec[3][2])/N})}
 return {rows,proof:"E0(w) is minimum of affine functions, downward cusp. Adding differentiable potential cannot produce local minimum exactly at cusp. F_beta''=-beta Var(L_n). Constrained expectation b selects wc as dual multiplier on entire coexistence interval; constraint externally supplied, not autonomous selection."}
}
console.log(JSON.stringify(selection(),null,2));
