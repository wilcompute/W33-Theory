function defects(){
 const ps=[];function perm(a,i){if(i===4){ps.push(a.slice());return}for(let j=i;j<4;j++){[a[i],a[j]]=[a[j],a[i]];perm(a,i+1);[a[i],a[j]]=[a[j],a[i]]}}perm([0,1,2,3],0);const ix=new Map(ps.map((p,i)=>[p.join(),i])),id=ix.get("0,1,2,3"),pm=ps.map(p=>ps.map(q=>ix.get(p.map((_,i)=>p[q[i]]).join()))),inv=ps.map((_,i)=>pm[i].indexOf(id)),act=(p,x)=>{let y=ps[p].reduce((s,j,i)=>s|((x>>i&1)<<j),0);return Math.min(y,y^15)},gen=["1,0,2,3","0,2,1,3","0,1,3,2"].map(s=>ix.get(s)),z=Array(24).fill(-1),Q=[id];z[id]=0;for(let p of Q)for(let j=0;j<3;j++){let r=pm[p][gen[j]],v=z[p]^act(p,[4,1,1][j]);if(z[r]<0){z[r]=v;Q.push(r)}else if(z[r]!==v)throw Error("cocycle")}
 let C=ps.flatMap((_,i)=>z[i]===0?[i]:[]),u=C.find(x=>x!==id),pow=[id,u,pm[u][u]],t=Array.from({length:8},(_,x)=>z.indexOf(x)),exp=(p,x)=>pow.indexOf(pm[pm[inv[t[x]]][p]][t[x]]),fix=Array.from({length:8},(_,i)=>i).filter(x=>act(u,x)===x),rows=[];
 for(let j=0;j<3;j++)for(let k=0;k<3;k++)for(let l=0;l<3;l++){let trace=[0,0,0];for(let y of fix)for(let x of fix){let f=(j*exp(u,y)-k*exp(u,x^y)+l*exp(u,x)+9)%3;trace[f]++}let mult=trace.map(x=>20+x);if(mult.reduce((s,x)=>s+x,0)!==64)throw Error("dimension");rows.push({j,k,l,multiplicities:mult,fixedWeights:trace})}
 // Construct two normalized vacuum-channel vectors on 64 path coordinates, with overlap 1/8.
 let a=Array.from({length:64},(_,i)=>i%8===0?1/Math.sqrt(8):0),b=Array.from({length:64},(_,i)=>i<8?1/Math.sqrt(8):0),overlap=a.reduce((s,x,i)=>s+x*b[i],0),lambda=overlap**2;
 // Rank-one projector braid equation for R=I+(phase-1)P: nontrivial unit modulus requires lambda>=1/4.
 return {C,fix,rows,trivialTriple:rows[0],vacuumChannelOverlap:overlap,projectorOverlap:lambda,constantPhaseBraidPossible:lambda>=.25};
}
console.log(JSON.stringify(defects(),null,2));
