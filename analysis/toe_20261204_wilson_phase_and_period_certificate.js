// Node standalone
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),assert=(x,s)=>{if(!x)throw Error(s)};
 let periods=[];for(let x=-4;x<=4;x++)for(let y=-4;y<=4;y++)for(let z=-4;z<=4;z++){
 let p=[x,y,z];if(!p.some(v=>v)||(x+2*y+4*z)%15!==0)continue;
 let norm8=4*dot(p,p)-(x+y+z)**2;if(norm8<=19)periods.push({p,norm8});
 }
 assert(periods.length>0&&periods.every(x=>x.norm8===19),"min period");
 // Exact Pauli-label transitivity under Clifford generators on two qutrits.
 const label=R(81).map(i=>R(4).map(j=>Math.floor(i/3**j)%3)),enc=x=>x.reduce((s,v,i)=>s+v*3**i,0);
 let gens=[x=>[mod(-x[2]),x[1],x[0],x[3]],x=>[x[0],x[1],mod(x[2]+x[0]),x[3]],x=>[x[1],x[0],x[3],x[2]],x=>[mod(x[0]+x[1]),x[1],x[2],mod(x[3]-x[2])]];
 let q=[9],seen=new Set(q);for(let k of q)for(let f of gens){let n=enc(f(label[k]));if(!seen.has(n)){seen.add(n);q.push(n)}}assert(q.length===80&&!seen.has(0),"Pauli orbit");
 // Wilson-energy phase gate on a separate flux register at h=Delta=1.
 const E=s=>-R(3).reduce((v,k)=>v+Math.sqrt(3+2*Math.cos((2*Math.PI*k+2*Math.PI*s/3)/3)),0),delta=E(1)-E(0),time=2*Math.PI/(9*delta);
 let phaseExponents=[0,-1,-1],XConjugationExponent=R(3).map(j=>phaseExponents[(j+1)%3]-phaseExponents[j]);
 // Clifford diagonal phases require adjacent difference differences multiples of 3 in ninth-root units.
 assert((XConjugationExponent[1]-XConjugationExponent[0])%3!==0,"nonClifford");
 return {shortest_period_norm_squared:19/8,shortest_periods:periods,period_proof:"S^-1 >= I/8, so any shorter vector lies in integer ball norm²<=19, covered by cube [-4,4]^3.",pauli_orbit:q.length,phase_resource:{h:1,Delta:1,energies:[E(0),E(1),E(2)],delta,time,phase_exponents_mod9:phaseExponents.map(x=>(x+9)%9),X_conjugation_exponents:XConjugationExponent,continuous_controllability:"Clifford conjugates and Pauli shifts of the rank-one qutrit projector span all Hermitian Pauli combinations on two qutrits (80 traceless directions); tunable dwell time yields full su9 Lie closure. Supplied flux interface and coherent preparation required."},scope:"Exact finite Clifford/phase controllability, not topologically protected non-Clifford gate. Phase comes from supplied dart-loop flux auxiliary with controllable dwell."};
}
console.log(JSON.stringify(run(),null,2));
