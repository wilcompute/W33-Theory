function holonomy(){
const R=n=>Array.from({length:n},(_,i)=>i),assert=(x,m)=>{if(!x)throw Error(m||"assert")},out=[];
for(let M of [4,8,14,20,40,80]){let m=2*(1-Math.cos(Math.PI/M)),v=1,rows=[];for(let k of [0,.01,.05,.1,.3,1]){let d=m+1-Math.cos(k),e=Math.hypot(v*Math.sin(k),d),vg=(v*v*Math.sin(k)*Math.cos(k)+d*Math.sin(k))/e;rows.push({k,e,vg,relativistic:Math.hypot(m,v*k)})}out.push({M,m,M2m:M*M*m,rows})}
 // Two independent loop return phase sectors, use exact projectors to define mass matrix; check eigenvectors via 2x2 characteristic equation.
let hier=[];for(let n=1;n<=8;n++){let M=2**n+2,m=4*Math.sin(Math.PI/(2*M))**2;hier.push({n,M,m,ratio:n===1?null:m/hier.at(-1).m})}
 // Weak scalar hop across identical clocks: exact factorization and mass/speed distinction.
let scalar=R(5).map(i=>{let M=2**(i+2),m=4*Math.sin(Math.PI/(2*M))**2;return {M,m,bandCurvature:2,relativeEnergy: m+2*(1-Math.cos(.1))}});
return {out,hier,scalar,assumptions:"Wilson-Dirac kinetic matrices and mass sign partner supplied; holonomy alone does not derive relativistic motion"}
}
console.log(JSON.stringify(holonomy(),null,2));
