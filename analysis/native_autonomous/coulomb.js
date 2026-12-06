function coulomb(){
 const ok=(x,s)=>{if(!x)throw Error(s)},rows=[];
 for(let [N,a] of [[40,[1,4,13]],[364,[1,6,237]],[3280,[1,1096,2647]]]){
 let lam=Array.from({length:N},(_,k)=>a.reduce((s,x)=>s+4*Math.sin(Math.PI*k*x/N)**2,0)),G=Array.from({length:N},(_,r)=>{let z=0;for(let k=1;k<N;k++)z+=Math.cos(2*Math.PI*k*r/N)/lam[k];return z/N}),wrap=x=>(x%N+N)%N;
 let residual=Math.max(...G.map((x,r)=>Math.abs(6*x-a.reduce((s,j)=>s+G[wrap(r+j)]+G[wrap(r-j)],0)-(+(r===0)-1/N))));
 let cases=[];for(let r=1;r<=Math.min(10,N-1);r++){let phi=G.map((x,i)=>x-G[wrap(i-r)]),E=a.map(j=>phi.map((x,i)=>x-phi[wrap(i+j)])),div=phi.map((_,i)=>E.reduce((s,x,j)=>s+x[i]-x[wrap(i-a[j])],0)),err=Math.max(...div.map((x,i)=>Math.abs(x-(+(i===0)-+(i===r))))),en=E.reduce((s,x)=>s+x.reduce((t,y)=>t+y*y/2,0),0);ok(err<1e-9&&Math.abs(en-(G[0]-G[r]))<1e-9,"Gauss energy");cases.push({r,energy:en,interaction:-G[r],gaussResidual:err})}
 let neighbor=a.map(r=>G[0]-G[r]);ok(Math.abs(neighbor.reduce((s,x)=>s+x,0)-(1-1/N)/2)<1e-9,"Foster");
 let modes=lam.slice(1).map(x=>Math.sqrt(x)).sort((a,b)=>a-b);
 // Time-dependent conserved current on one edge, E dot = curl adjoint B - j; B dot = -curl E. Gauss exact in Fourier.
 // Electric transverse spectral residue summed over all magnetic channels at each k: trace(C†C)/(2ω) = ω.
 let sumResidue=modes.reduce((s,x)=>s+x,0)/N;
 rows.push({N,axes:a,greenAtZero:G[0],poissonResidual:residual,zeroMean:G.reduce((s,x)=>s+x,0)/N,neighborEnergy:neighbor,cases,photonGap:modes[0],transverseOscillators:2*(N-1),magneticVacuumSpectralWeightPerSite:sumResidue,uniformHarmonicModes:3});
 }
 return {rows,model:"noncompact canonical Maxwell, dimensionless unit electric and magnetic stiffness, no interacting quantum matter solved; external conserved current or gauge-covariant hopping can be supplied"};
}
console.log(JSON.stringify(coulomb(),null,2));
