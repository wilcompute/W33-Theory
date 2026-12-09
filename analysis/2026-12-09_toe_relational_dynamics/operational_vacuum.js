function operational(){
 const ck=(x,m)=>{if(!x)throw Error(m)},perms=a=>a.length===1?[a]:a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(b=>[x,...b])),part=x=>x>>1;
 let hist={},examples={};for(let P of perms([0,1,2,3])){let seq=x=>{let s=[];for(let t=0;t<5;t++){s.push(part(x));x=P[x];}return s.join("");},classes=new Set([0,1,2,3].map(seq)).size;hist[classes]=(hist[classes]||0)+1;examples[classes]??={P,words:[0,1,2,3].map(seq)};}
 ck(hist[2]===8&&hist[4]===16,"dynamic quotient");
 // Bloch vector positive, qubit dephasing by reversible record. Optimize trace-distance visibility.
 let rows=[];for(let i=0;i<=20;i++){let s=i/20,D=Math.sqrt(1-s*s),V=s;ck(Math.abs(D*D+V*V-1)<1e-14,"complementarity");rows.push({overlap:s,visibility:V,recordDistinguishability:D,success:(1+D)/2});}
 // Two interventions with same intermediate marginal, distinguishable future: SWAP system into memory initialized zero; optional memory phase; SWAP back.
 const swap=x=>((x&1)<<1)|(x>>1);let memory=[];for(let p of [1,-1]){let initial=[1/Math.sqrt(2),1/Math.sqrt(2),0,0],mid=[0,0,0,0];initial.forEach((a,i)=>mid[swap(i)]=a);let after=mid.map((a,i)=>i&2?p*a:a),end=[0,0,0,0];after.forEach((a,i)=>end[swap(i)]=a);let px=(end[0]+end[1])**2/2;memory.push({phase:p,systemIntermediate:[1,0],finalXPlus:px});}ck(Math.abs(memory[0].finalXPlus-1)<1e-14&&memory[1].finalXPlus===0,"memory");
 return {classicalQuotient:{permutations:24,hist,examples},reversibleRecord:rows,quantumMemory:memory,scope:"instantaneous indistinguishability need not define a dynamical quotient; use all allowed future experiments. Qubit dilation assumes Hilbert mechanics; no derivation of full reconstruction axioms."};
}
function vacuum(){
 const ck=(x,m)=>{if(!x)throw Error(m)},rows=[];for(let C of [-10,-1,0,.7,2,10])for(let d of [0,.1,1,3]){let p=(1+Math.cos(C*d))/2;rows.push({shift:C,volumeDifference:d,plusProbability:p,traceDistance:Math.abs(Math.sin(C*d/2)),QFI:d*d});}
 let phases=[];for(let p of [0,.5,2/3,1,2])for(let f of [.1,.5,.9]){let early=f**(3*p+1),late=1-early,delta=3;let mean=late*delta;let res=[-mean,delta-mean];ck(Math.abs(early*res[0]+late*res[1])<1e-14,"mean");for(let C of [-100,0,100])ck(Math.abs((C+delta)-(C+mean)-res[1])<1e-12,"shift");phases.push({power:p,transitionFraction:f,earlyVolumeFraction:early,lateVolumeFraction:late,residualEarly:res[0],residualLate:res[1]});}
 return {volumeInterference:rows,phaseTransition:phases,scope:"two coherent histories with fixed four-volumes V1,V2, additive action -C V; phase accessible only with joint interference and fixed other action terms. Fixed total volume removes this phase. Prescribed FLRW power-law background and global weighted vacuum subtraction, not self-consistent sequestering dynamics."};
}
console.log(JSON.stringify({operational:operational(),vacuum:vacuum()},null,2));
