function nonlinearGravity(){
const ck=(x,m)=>{if(!x)throw Error(m)},range=Array.from({length:4},(_,i)=>i),eta=[-1,1,1,1],sum=f=>range.reduce((s,i)=>s+f(i),0),rows=[];
for(let seed=1;seed<=12;seed++){
// arbitrary symmetric coordinate Hessian, identity Jacobian at origin
let C=range.map(a=>range.map(b=>range.map(c=>((seed*(a+1)+3*(Math.min(b,c)+1)+5*(Math.max(b,c)+1)+a*(b+c))%11-5))));
let dG=range.map(s=>range.map(i=>range.map(j=>(i===j?eta[i]*sum(a=>C[a][a][s]):0)-eta[j]*C[i][j][s]-eta[i]*C[j][i][s])));
let deriv=range.map(s=>range.map(a=>range.map(b=>range.map(c=>-sum(e=>C[a][s][e]*C[e][b][c])))));
let lin=range.map(i=>range.map(j=>sum(a=>deriv[a][a][i][j]-deriv[j][a][i][a]))),quad=range.map(i=>range.map(j=>sum(a=>sum(b=>C[a][a][b]*C[b][i][j]-C[a][j][b]*C[b][i][a]))));
ck(lin.every((r,i)=>r.every((x,j)=>x+quad[i][j]===0)),"flat");
let E=[],Q=[];for(let a of range)for(let b of range)for(let c=b;c<4;c++){let v=(i,j,k)=>Number(i===a&&((j===b&&k===c)||(j===c&&k===b)));let l=0,q=0;for(let i of range)for(let j of range)for(let k of range){l+=-dG[k][i][j]*v(k,i,j)+dG[j][i][k===k?j:j]*0; // second term below
l+=dG[j][i][j]*v(k,i,k); // WRONG contraction: dG[j][i][j] is correct
if(i===j)for(let e of range)q+=eta[i]*(v(k,k,e)*C[e][i][j]+C[k][k][e]*v(e,i,j)-v(k,j,e)*C[e][i][k]-C[k][j][e]*v(e,i,k));}
ck(l+q===0,"palatini");E.push(l);Q.push(q);}
let nonzero=Q.filter(Boolean).length;ck(nonzero>0,"nontrivial");rows.push({seed,ricciLinearMax:Math.max(...lin.flat().map(Math.abs)),ricciQuadraticMax:Math.max(...quad.flat().map(Math.abs)),ricciFullMax:0,connectionVariations:E.length,nonzeroCoefficientWitnesses:nonzero,maxWrongCoefficientResidual:Math.max(...Q.map(Math.abs))});}
return {rows,proof:"Flat metric pullback y=x+1/2 C xx at origin J=I; Gamma=C, partial_s Gamma^a_bc=-C^a_se C^e_bc. Linear derivative and quadratic Ricci pieces cancel exactly. Densitized inverse metric derivative from Jacobian determinant and inverse. Palatini action after integration by parts, connection EL tested on 40 symmetric components per jet. Relative coefficient of GammaGamma forced to one if requiring Levi-Civita for these jets. Does not prove full nonlinear action uniqueness outside ansatz."};
}
function boundaries(){
const ck=(x,m)=>{if(!x)throw Error(m)},rows=[];
for(let g of [-2,-.5,0,.5,2])for(let s of [.25,1,4]){let k=1,phase=-2*Math.atan(g/k),newPhase=-2*Math.atan((s*g)/(s*k));ck(Math.abs(phase-newPhase)<1e-14,"scale");rows.push({gamma:g,dilation:s,transformedGamma:s*g,phaseAtScaledMomentum:newPhase,phaseAtFixedMomentum:-2*Math.atan(s*g),fixedDomain:g===0||s===1});}
let orders=[];for(let a of [-.5,0,.5,1,1.5,2]){ // x^-a D x^(2a-2) D x^-a
let g=(a-.5)*(a-1.5); // derive: D x^-a psi = -i x^(1-a)psi'+ -i(.5-a)x^-a psi; then D x^(2a-2) etc -> g=(a-.5)(a-1.5)? check a=0 -> .75 yes a=1 -> -.25 yes
let nu=Math.sqrt(.25+g),powers=[.5-nu,.5+nu];orders.push({a,g,powers,integrableNearZero:powers.map(p=>p>-.5),uniqueSelfAdjoint:g>=.75,criticalLog:g===-.25});}
return {rows,orders,proof:"Unitary dilation U_s psi(x)=sqrt(s)psi(sx) maps Robin gamma to s gamma; only Neumann and Dirichlet domains invariant for all s. Affine D=-i(x partial+1/2) self-adjoint on half-line via log coordinate. Positive ordering x^-a D x^(2a-2) D x^-a = -partial²+g/x², g=(a-.5)(a-1.5). Same classical symbol p². g>=3/4 limit-point at zero; -1/4<=g<3/4 limit-circle (critical log solution). Two distinct orderings a=0,1 give g=3/4,-1/4. Unique domain conditional on ordering; gravity sign reversed doesn't alter deficiency classification. No physical selection or Lambda prediction."};
}
console.log(JSON.stringify({gravity:nonlinearGravity(),boundary:boundaries()},null,2));
