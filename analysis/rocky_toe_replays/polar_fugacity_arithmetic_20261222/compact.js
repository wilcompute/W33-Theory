// Exact finite-eta external-monopole synchronization comparator.
// One square (d d^T=4) times path P3, root y=0. Numeric primal/dual theta replay.
const assert=(x,m)=>{if(!x)throw Error(m)};
const pi=Math.PI, N=3, G=5/9; // path endpoint pseudoinverse diagonal = 1/2+1/18
const lambdas=[1,3], us=[1/Math.sqrt(2),1/Math.sqrt(6)];
// r_m=P(0,a,b), projections onto normalized lambda=1,3 modes.
const T=[[0,-1/Math.sqrt(2)],[-2/Math.sqrt(6),1/Math.sqrt(6)]];
function quad(M,x,y){return M[0][0]*x*x+2*M[0][1]*x*y+M[1][1]*y*y}
function run(beta,kappa,eta){
 let Q=[[0,0],[0,0]], alpha=[0,0], V=0;
 for(let i=0;i<2;i++){
  let l=lambdas[i], M=4*beta+kappa*l;
  let z=4*pi*pi*beta*kappa*l/M+eta*l;
  V+=4*us[i]*us[i]/M;
  for(let j=0;j<2;j++){
   alpha[j]+=2*pi*us[i]*(-1+4*beta/M)*T[i][j];
   for(let k=0;k<2;k++)Q[j][k]+=z*T[i][j]*T[i][k];
  }
 }
 const det=Q[0][0]*Q[1][1]-Q[0][1]**2;
 assert(det>0,'positive Q');
 const Qi=[[Q[1][1]/det,-Q[0][1]/det],[-Q[1][0]/det,Q[0][0]/det]];
 let Z=0,C=0, Zd=0,Cd=0;
 for(let x=-150;x<=150;x++)for(let y=-150;y<=150;y++){
  let w=Math.exp(-quad(Q,x,y)/2);
  Z+=w; C+=w*Math.cos(alpha[0]*x+alpha[1]*y);
  Zd+=Math.exp(-quad(Qi,2*pi*x,2*pi*y)/2);
  Cd+=Math.exp(-quad(Qi,2*pi*x-alpha[0],2*pi*y-alpha[1])/2);
 }
 const chi=C/Z, dual=Cd/Zd, lower=Math.exp(-quad(Qi,...alpha)/2),
       analyticLower=Math.exp(-2*pi*pi*G/eta);
 assert(Math.abs(chi-dual)<2e-12,'Poisson replay mismatch');
 assert(dual>=lower-1e-12 && lower>=analyticLower-1e-12,'theta lower bound');
 const base=Math.exp(-1/(2*N*beta));
 return {beta,kappa,eta,defectNonzero:1-1/Z,chi,dual,poissonError:Math.abs(chi-dual),lower,analyticLower,
         gaussian:Math.exp(-V/2),fullWilson:base*Math.exp(-V/2)*dual,
         diagonalWilson:base,perimeterFactorLower:Math.exp(-4*G/(2*kappa))*analyticLower};
}
const rows=[];
for(const b of [.01,.2,1])for(const k of [.2,1,4])for(const eta of [.3,1,5,20,60]) rows.push(run(b,k,eta));
const g3Upper=Math.sqrt(3)*pi/8;
const fibreG={point:.008285030996918376,frame:.08670710516679037,cell:.12403072316735195,flag:.3479000225576886,tri:.3790456046515301};
const fibre=[];
for(const [label,g]of Object.entries(fibreG))for(const eta of [1,20,60]) fibre.push({label,eta,kappa:1,gaussianCoeff:g/2,thetaCoeffUpper:2*pi*pi*g*g3Upper/eta,combinedCoeffUpper:g/2+2*pi*pi*g*g3Upper/eta});
console.log(JSON.stringify({fixture:'open square times P3',tests:rows.length,maxPoissonError:Math.max(...rows.map(x=>x.poissonError)),N:27360,betaThreshold:1/(.168*27360),G,g3Upper,rows,fibre},null,2));
