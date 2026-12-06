function higgs(){
 const rows=[];for(let [N,a] of [[40,[1,4,13]],[364,[1,6,237]],[3280,[1,1096,2647]]]){
 let lambda=Array.from({length:N},(_,k)=>a.reduce((s,j)=>s+4*Math.sin(Math.PI*k*j/N)**2,0)).slice(1).sort((a,b)=>a-b),g=1,U=.7,tests=[];
 for(let K of [0,.001,.01,.1,1]){let transverse=lambda.map(x=>Math.sqrt(x+g*g*K)),longitudinal=lambda.map(x=>Math.sqrt(K*(g*g+U*x)));tests.push({K,transverseGap:transverse[0],longitudinalGap:longitudinal[0],uniformModeGap:g*Math.sqrt(K),transverseMax:transverse.at(-1),longitudinalMax:longitudinal.at(-1)})}
 rows.push({N,lambdaMin:lambda[0],tests})}
 return {rows,model:"Quadratic noncompact charged phase field, unitary gauge; gauge constraint eliminates charge, transverse and longitudinal normal modes. K is supplied phase stiffness, not fermionic matter."}
}
console.log(JSON.stringify(higgs(),null,2));
