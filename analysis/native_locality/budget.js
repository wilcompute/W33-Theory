function budget(){
 const rows=[];for(let m=2;m<=6;m++){let r=3**m,N=r*r,k=(r+3)/2,charges=[N,2*N/3-r/3,2*N/3-r],a=[0,N/3-1-2*r/3,N/3-3],w=1-3/r;let first=null,count=0;for(let n=1;n<=k;n++){let M=new Map();for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++){let z=n-i-j,b=i*charges[0]+j*charges[1]+z*charges[2];if(M.has(b)){first??={n,b,counts:[M.get(b),[i,j,z]]};count++}else M.set(b,[i,j,z])}if(first)break}if(first.n!==k)throw Error("resonance");
 let g=[1,(N-3+2*r)/4,(N-1)/4];rows.push({m,r,k,charges,commutingCosts:a,degeneracies:g,first,critical:w,energyResidual:Math.max(...a.map((x,i)=>Math.abs(x+w*charges[i]-w*N)))})}
 return {rows,note:"Exact budget conservation on the critical A/B/C manifold. With fixed site number, integer rescaled charge q=(k,1,0), count-changing local resonance A+(k-1)C <-> kB is minimal k sites. For smaller support every budget-preserving term preserves all three counts on the projected manifold; virtual excursions outside it not excluded. Charge conservation supplied, not derived from fundamental symmetry."}
}
console.log(JSON.stringify(budget(),null,2));
