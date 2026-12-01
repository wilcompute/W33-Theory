const C=require('../data/toe_20261130_signed_e6_cubic.json');
function run(C){
const I=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,v)=>s+v,0),ok=(v,m)=>{if(!v)throw Error(m)};let D=I(27).map(()=>I(27).map(()=>I(27).map(()=>0)));for(let {t,sign} of C.triples)for(let i of t){let [j,k]=t.filter(x=>x!==i);D[i][j][k]=D[i][k][j]=sign}
for(let i=0;i<27;i++)for(let j=0;j<27;j++)ok(sum(D[i].flat().map((v,k)=>v*D[j].flat()[k]))===10*+(i===j),"d contraction");
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),rat=(a,b)=>{let g=gcd(a,b);return `${a/g}/${b/g}`};
let rows=[];for(let n of [1,2,3]){let A=20+5*n,det=29*A-5*n,ny=49*29*3-95,nk=95*A-49*5*n*3,y=ny/(3*det),k=nk/(3*det);ok(y>0&&k>0,"positive");let J=[[A*y,y],[5*n*k,29*k]],tr=J[0][0]+J[1][1],de=J[0][0]*J[1][1]-J[0][1]*J[1][0];rows.push({matterCopies:n,ySquaredOverG2:rat(ny,3*det),kappaSquaredOverG2:rat(nk,3*det),linearEigenvalues:[(tr-Math.sqrt(tr*tr-4*de))/2,(tr+Math.sqrt(tr*tr-4*de))/2],gamma:{M:10*y-52/3,H:5*n*y+k-52/3,Hbar:k-52/3,S:27*k},equationResiduals:[A*y+k-49,5*n*y+29*k-95/3]})}
return {b0:36-(3*3+4*3+12),matterPartition:[2,1],rows,adjoint:{etaSquaredOverG2:"45/41",linearEigenvalue:45,gammaA:45/41-24,gammaT:39*45/41},scope:"N=1 E6, three chiral27 matter, two vectorlike 27 pairs, one adjoint78 and three singlet drivers; W= sum y_i d(M_i,M_i,H_group)/2 + kappa_a S_a(H_a Hbar_a-v_a²)+eta T(A²-w²)/2. Phase symmetries distinguish matter copies/groups, dimensionful terms soft in UV. One-loop complete AF ratios in restricted SUSY superpotential; positive Jacobian gives formal nonresonant reduction around Gaussian point, not all-order convergence, no isolated SM vacuum. Uses existing F/D-flat branch, does not claim new vacuum."}
}
console.log(JSON.stringify(run(C),null,2));
