function weightedLoops(){
 const sectors=[{name:"constant",mult:1,orth:0,nonorth:81,parity:1},{name:"even positive",mult:24,orth:20,nonorth:51,parity:1},{name:"even negative",mult:15,orth:32,nonorth:57,parity:1},{name:"odd positive",mult:20,orth:24,nonorth:45,parity:-1},{name:"odd negative",mult:20,orth:24,nonorth:63,parity:-1}],rows=[];
 for(let w of [0,.1,.25,.5,2/3,.75,1,2,4]){let all=sectors.map(s=>({...s,E:s.orth+w*s.nonorth})),E=Math.min(...all.map(x=>x.E)),ground=all.filter(x=>Math.abs(x.E-E)<1e-10);rows.push({w,ground:E,degeneracy:ground.reduce((a,b)=>a+b.mult,0),sectors:ground.map(x=>x.name),projectiveEvenGround:Math.min(...all.filter(x=>x.parity===1).map(x=>x.E))})}
 return {sectors,rows,criticalWeight:2/3,criticalEnergy:54,criticalMultiplicity:45,notes:"Orthogonal independent vector contacts plus nonorthogonal magnetic contact. Additional antipodal stiffness a adds 2a to odd sectors, so triple crossing depends on supplied contact choices. Even projection corresponds to 40 projective sites with real signed adjacency, not unitary edge transport on that base."};
}
console.log(JSON.stringify(weightedLoops(),null,2));
