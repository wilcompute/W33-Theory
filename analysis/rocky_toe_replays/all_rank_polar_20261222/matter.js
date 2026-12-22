console.log(JSON.stringify((()=>{
const mod=(x,n)=>(x%n+n)%n;
const crt=(a,b)=>Array.from({length:12},(_,i)=>i).find(i=>i%4===mod(a,4)&&i%3===mod(b,3));
const types10=[['H',54,12,1,2,0],['A',45,8,1,1,0],['X',1,0,1,2,0],['F',45,8,3,0,1],['S',1,0,6,0,1],['Q',16,2,3,0,0],['barHR',16,2,1,0,2],['HR',16,2,1,0,1]];
const types6=[['H',650,150,1,2,0],['A',78,12,1,1,0],['X',1,0,1,2,0],['F',78,12,3,0,1],['S',1,0,6,0,1],['Q',27,3,3,0,0],['barHR',27,3,1,0,2],['HR',27,3,1,0,1]];
function anomalies(fields,n){let l=0,c=0,m=0;for(const [name,dim,ind,k,a,b] of fields){let s=n===4?a:n===3?b:crt(a,b);l+=dim*k*s;c+=dim*k*s**3;m+=2*ind*k*s;}return {n,l,c,m,res:[mod(2*l,n),mod((n*n+3*n+2)*c,6*n),mod(m,n)]};}
function a(fields){return [3,4,12].map(n=>anomalies(fields,n));}
const spectators10=[['N_odd',1,0,1,3,1],['N_even',1,0,2,0,1]],spectators6=[['N_odd',1,0,2,3,1],['N_even',1,0,1,0,1]];
const assert=(x,m)=>{if(!x)throw Error(m)};
const s10=a(types10.concat(spectators10)),s6=a(types6.concat(spectators6));
assert(s10.every(r=>r.res.every(x=>x===0))&&s6.every(r=>r.res.every(x=>x===0)),'spectator anomaly');
let soc6=types6.reduce((a,x)=>a+x[2]*x[3],0),beta=soc6-3*12;assert(beta===177,'beta');let poleRatio=Math.exp(2*Math.PI*34/beta);
// enumerate E8 del Pezzo root divisors dH + sum b_i E_i.
let rs=[];
function run(b=[],d){if(b.length===8){if(d*d-b.reduce((s,x)=>s+x*x,0)===-2&&3*d+b.reduce((s,x)=>s+x,0)===0)rs.push([d,...b]);return;}for(let x=-3;x<=3;x++){if(b.reduce((s,y)=>s+y*y,0)+x*x<=d*d+2)run([...b,x],d);}
}
for(let d=-3;d<=3;d++)run([],d);
assert(rs.length===240,'root div count');
let checks=0;for(let a of rs)for(let p of [-3,-2,-1,1,2,3]){const z=a.map(x=>x*p),k=-3*z[0]-z.slice(1).reduce((s,x)=>s+x,0),sq=z[0]*z[0]-z.slice(1).reduce((s,x)=>s+x*x,0);assert(k===0&&sq===-2*p*p,'RR');const chi=1+(sq-k)/2;assert(chi===1-p*p,'Euler');checks++;}
let familyCubic={SO10:45-16-7,E6:78-27-7};
assert(27*2*3-12===150,'650 index');
return {intake:'fbd674fac40e6c0b993d54a7b74bccd6399f887f',SO10_raw:a(types10),E6_raw:a(types6),SO10_repaired:s10,E6_repaired:s6,emptyNeutralBulk:[0,0],E6_beta:beta,landauRatio:poleRatio,landauFrom3e16:3e16*poleRatio,formalFamilySU3Cubic:familyCubic,rootRiemannRochChecks:checks,rootCount:rs.length,adjointFluxH1:{Q:0,U:3}};
})(),null,2));
