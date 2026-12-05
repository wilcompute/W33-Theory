function minimalReference(){
 const m=x=>(x%3+3)%3,ok=(x,s)=>{if(!x)throw Error(s)},G=Array.from({length:27},(_,i)=>[i%3,Math.floor(i/3)%3,Math.floor(i/9)]),Q=G.slice(0,9),idx=([a,b])=>m(a)+3*m(b),mul=([a,b,c],[d,e,f])=>[m(a+d),m(b+e),m(c+f+b*d)],U=([a,b,c],j)=>[m(j+a),m(c+b*j)];
 const R=([a,b,c],g)=>{let [d,e]=Q[g];return [idx([a+d,b+e]),m(-c-b*d)]};
 let tests=0;for(let h of G)for(let k of G)for(let g=0;g<9;g++){let [j,p]=R(k,g),[l,q]=R(h,j),[v,w]=R(mul(h,k),g);ok(l===v&&m(p+q)===w,"reference representation");tests++}
 let invTests=0;const enc=Array.from({length:3},(_,j)=>new Map(Q.map((g,i)=>{let [k,p]=U(g,j);return [3*i+k,p]})));
 for(let h of G)for(let E of enc)for(let [i,p] of E){let [g,q]=R(h,Math.floor(i/3)),[j,r]=U(h,i%3);ok(E.get(3*g+j)===m(p+q+r),"encoded invariant");invTests++}
 ok(new Set(enc.flatMap(E=>[...E.keys()])).size===27,"orthogonal");
 // exact conditional decode through projective inverse; no hidden relative phase.
 let recovery=0;for(let g of Q)for(let j=0;j<3;j++){let [k,p]=U(g,j);let inverse=[m(-g[0]),m(-g[1]),m(g[0]*g[1])],[l,q]=U(inverse,k);ok(l===j&&m(p+q)===0,"decode");recovery++}
 // Pauli operators after forgetting labels: conjugation factor b*u-a*v.
 let erasures=[];for(let mode of ["none","a","b","both"]){let subset=Q.filter(([a,b])=>(mode==="none"||mode==="b"||a===0)&&(mode==="none"||mode==="a"||b===0)); // mode = known labels
 let survives=[];for(let u=0;u<3;u++)for(let v=0;v<3;v++){let counts=[0,0,0];for(let [a,b] of subset)counts[m(b*u-a*v)]++;if(counts[1]===0&&counts[2]===0)survives.push([u,v]);else ok(counts[0]===counts[1]&&counts[1]===counts[2],"twirl")}
 erasures.push({knownLabels:mode,averagedFrames:subset.length,survivingPauliLabels:survives})}
 return {referenceDimension:9,combinedDimension:27,protectedDimension:3,referenceRepresentationTests:tests,invarianceTests:invTests,conditionalRecoveryTests:recovery,erasures};
}
console.log(JSON.stringify(minimalReference(),null,2));
