function spectral(){
 const ok=(x,s)=>{if(!x)throw Error(s)},rows=[];
 for(let [N,a] of [[40,[1,4,13]],[364,[1,6,237]],[3280,[1,1096,2647]]]){let lam=Array.from({length:N-1},(_,i)=>a.reduce((s,x)=>s+2-2*Math.cos(2*Math.PI*(i+1)*x/N),0)/12).sort((a,b)=>a-b),r=[];
 for(let m of [1,2,5,10,20]){let t=lam.map(x=>x**m),samples=[];for(let X of [1e-2,1e-4,1e-8,1e-12,1e-20,1e-30,1e-40]){let F=0,d=0;for(let y of t){let f=X/(X+y);F+=f;d+=f*(1-f)}samples.push({X,response:F/N,exponent:d/F,w:-1+2*d/(3*F)})}r.push({m,nominalDensityExponent:3/(2*m),minimum:t[0],samples})}
 rows.push({N,gap:lam[0],r})}
 // deterministic Brillouin-zone quadrature independent of finite Singer sampling
 let n=96,angles=Array.from({length:n},(_,i)=>2-2*Math.cos(2*Math.PI*(i+.5)/n)),lam=[];for(let x of angles)for(let y of angles)for(let z of angles)lam.push((x+y+z)/12);let continuum=[];
 for(let m of [1,2,5,10,20]){let t=lam.map(x=>x**m),samples=[];for(let X of [1e-4,1e-8,1e-12,1e-16,1e-20,1e-24,1e-28,1e-32,1e-36]){let F=0,d=0;for(let y of t){let f=X/(X+y);F+=f;d+=f*(1-f)}samples.push({X,response:F/t.length,exponent:d/F,w:-1+2*d/(3*F)})}continuum.push({m,samples})}
 return {rows,continuum,quadrature:n**3,notes:"For m>3/2, response exponent a=3/(2m). For m=1 analytic leading X. For m=20 w approaches -.95 as X tends to zero in infinite volume, but lower powers are allowed and dominate in infrared."};
}
console.log(JSON.stringify(spectral(),null,2));
