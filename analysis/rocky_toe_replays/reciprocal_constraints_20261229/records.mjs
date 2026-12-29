// Reversal return laws and deterministic-record recovery.
// Node 20+ dependency-free. Outputs replayable JSON; no hardware claims.
function assert(x,m){if(!x)throw Error(m)}
const dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0), unit=a=>a.map(x=>x/Math.sqrt(dot(a,a)));
const phi=(1+Math.sqrt(5))/2;
const ten=[[0,0,1],[0,0,-1]],w10=[1/12,1/12];
for(let k=0;k<8;k++){let a=(k%4)*Math.PI/2+(k>=4?Math.PI/4:0);ten.push([2*Math.cos(a)/Math.sqrt(5),2*Math.sin(a)/Math.sqrt(5),(k>=4?-1:1)/Math.sqrt(5)]);w10.push(5/48)}
const ico=[],dodeca=[];
for(const a of [-1,1])for(const b of [-1,1])for(let j=0;j<3;j++){
 let v=[0,a,b*phi];ico.push(unit(v.slice(j).concat(v.slice(0,j))));
 let u=[0,a/phi,b*phi];dodeca.push(unit(u.slice(j).concat(u.slice(0,j))));
}
for(const a of [-1,1])for(const b of [-1,1])for(const c of [-1,1])dodeca.push(unit([a,b,c]));
const designs=[{name:"ten",v:ten,w:w10,integerWeights:[4,4,...Array(8).fill(5)],den:48},{name:"icosa",v:ico,w:Array(12).fill(1/12),integerWeights:Array(12).fill(1),den:12},{name:"dodeca",v:dodeca,w:Array(20).fill(1/20),integerWeights:Array(20).fill(1),den:20}];
function momentError(d){let e=0;const df=n=>{let a=1;for(;n>1;n-=2)a*=n;return a};
for(let a=0;a<5;a++)for(let b=0;b<5-a;b++)for(let c=0;c<5-a-b;c++){let m=d.v.reduce((s,v,i)=>s+d.w[i]*v[0]**a*v[1]**b*v[2]**c,0),target=(a%2||b%2||c%2)?0:df(a-1)*df(b-1)*df(c-1)/df(a+b+c+1);e=Math.max(e,Math.abs(m-target));}return e}
function step(x,v,n,c,s){const t=dot(n,v);return [c*x+s*t,v.map((a,i)=>a+n[i]*((c-1)*t+s*x))]}
function inversePay(x,N=2){x=Math.max(1,x);return Math.pow(x+Math.sqrt((x-1)*(x+1)),-N)}
function bigChoose(n,k){let r=1n;for(let j=1;j<=k;j++)r=r*BigInt(n-j+1)/BigInt(j);return r}
function treeReturns(D,M){let state=[1n],out=[1n];
 for(let m=1;m<=M;m++){let next=Array(m+1).fill(0n);for(let l=0;l<state.length;l++){if(l===0)next[1]+=state[0]*BigInt(D);else {next[l-1]+=state[l];next[l+1]+=state[l]*BigInt(D-1)}}state=next;out.push(next[0]);}return out}
function treeReturnLower(D,m){let k=m/2;if(m===0)return 1;if(m%2)return 0;return Number(bigChoose(2*k,k))*Math.pow(D-1,k)/(Math.pow(D,m)*(k+1))*D/(D-1)}
function exactReturn(d,m){if(m%2)return 0;if(d.name==="ten")return Number(bigChoose(m,m/2))/12**m;return Number(d.returnCounts[m])/d.den**m}
for(const d of designs){
 d.inv=d.v.map(n=>d.v.findIndex(a=>dot(n,a)<-1+1e-12));
 d.delta=Math.min(...d.v.flatMap((n,i)=>d.v.map((u,j)=>j===d.inv[i]?Infinity:Math.sqrt(Math.max(0,(1+dot(n,u))/2)))));
 d.returnCounts=treeReturns(d.den,100); // unused for ten
 assert(momentError(d)<1e-14,d.name+" moment");
}
const proofThresholds=designs.map(d=>({name:d.name,delta:d.delta,coneEta:Math.log(8/d.delta**2),growthEta:2*Math.log(2/d.delta),antipodalCount:d.inv.filter(i=>i>=0).length,momentError:momentError(d),finiteEta5:{g:Math.exp(2.5)*d.delta/2,z:(Math.exp(2.5)*d.delta/2)**-4}}));
function reduce(w,i,d){if(w.length&&d.inv[i]===w[w.length-1])return w.slice(0,-1);return [...w,i]}
function enumer(d,eta,m) {
 const c=Math.cosh(eta),s=Math.sinh(eta),lam=(4*c*c-1)/3;
 let count=0,weightedReturn=0n,sumW=0n,scaledRecover=0,det=0,coneViolations=0,minimumGrowth=Infinity,maxDirectReduced=0;
 const g=Math.exp(eta/2)*d.delta/2,active=Math.exp(-eta)<=d.delta*d.delta/8&&g>1;
 function rec(k,seq,prob,iw){
 if(k===m){
  count++;sumW+=iw;
  let [x,v]=[1,[0,0,0]];for(const i of seq)[x,v]=step(x,v,d.v[i],c,s);
  let word=[];for(const i of seq)word=reduce(word,i,d);
  let [xr,vr]=[1,[0,0,0]];for(const i of word)[xr,vr]=step(xr,vr,d.v[i],c,s);
  maxDirectReduced=Math.max(maxDirectReduced,Math.abs(x-xr)/Math.max(1,Math.abs(xr)));
  if(word.length===0) weightedReturn+=iw;
  if(active&&word.length){const norm=Math.sqrt(xr+Math.sqrt(Math.max(0,xr*xr-1)));minimumGrowth=Math.min(minimumGrowth,norm**(1/word.length));if(norm+1e-10<g**word.length)coneViolations++;}
  scaledRecover+=prob*inversePay(xr);det+=prob*(1+2*xr)**2/(9*lam**m);
  return;
 }
 for(let i=0;i<d.v.length;i++)rec(k+1,[...seq,i],prob*d.w[i],iw*BigInt(d.integerWeights[i]))
 }
 rec(0,[],1,1n);
 const ret=d.name==="ten"?bigChoose(m,m/2)*4n**BigInt(m):d.returnCounts[m]; // even m only
 assert(sumW===BigInt(d.den)**BigInt(m),"total weights");
 assert(weightedReturn===ret,d.name+" exact return count");
 const target=1/3+(2+4*c**m)/(9*lam**m);
 assert(Math.abs(det-target)<3e-10,d.name+" deterministic fidelity");
 assert(coneViolations===0,"cone violation");
 return {name:d.name,eta,m,histories:count,returnNumerator:weightedReturn.toString(),returnDenominator:sumW.toString(),returnProbability:Number(weightedReturn)/Number(sumW),scaledOptimalReversal:scaledRecover,actualOptimalReversal:scaledRecover/lam**m,deterministicFeedbackFidelity:det,deterministicTheory:target,maxDirectReducedRelativeResidual:maxDirectReduced,minimumGrowth:active?minimumGrowth:null,coneBound:active?g:null};
}
const enumeration=[];
for(const eta of [.2,1,2.5,5])for(const d of designs)for(const m of [2,4])enumeration.push(enumer(d,eta,m));
const long=[];
for(let m=2;m<=100;m+=2){
 let [t,i,d]=designs.map(x=>exactReturn(x,m));
 let rhoI=Math.sqrt(11)/6,rhoD=Math.sqrt(19)/10;
 assert(i<=rhoI**m+1e-13,"tree upper");
 assert(d<=rhoD**m+1e-13,"tree upper");
 assert(i>=treeReturnLower(12,m)-1e-13&&d>=treeReturnLower(20,m)-1e-13,"tree lower");
 long.push({m,ten:t,icosa:i,dodeca:d,icosaToTen:i/t,icosaRate:i**(1/m),dodecaRate:d**(1/m),tenRate:t**(1/m)});
}
const fixedStrength=[];
for(const eta of [5,6,8]){
 const cases=designs.map(d=>{
  const g=Math.exp(eta/2)*d.delta/2,z=g**-4,alpha=(1/6)+(5/6)*z;
  assert(Math.exp(-eta)<=d.delta*d.delta/8&&g>1,"cone insufficient");
  const rho=d.name==="ten"?alpha:2*Math.sqrt(d.v.length-1)/d.v.length;
  if(d.name!=="ten")assert(z<=1/Math.sqrt(d.v.length-1),"insufficient moment threshold");
  return {name:d.name,eta,g,z,rhoOrUpper:rho};
 });
 fixedStrength.push({eta,cases,guaranteedIcoTenExponentialRatioBase:(Math.sqrt(11)/6)/cases[0].rhoOrUpper});
}

const tetra=[];for(const a of [-1,1])for(const b of [-1,1])tetra.push(unit([a,b,a*b]));
const octa=[];for(let i=0;i<3;i++)for(const a of [-1,1])octa.push(Array.from({length:3},(_,j)=>j===i?a:0));
const anti=[[0,0,1],[0,0,-1]];
function U(n,x){if(n===0)return 1;let a=1,b=2*x;for(let k=2;k<=n;k++)[a,b]=[b,2*x*b-a];return b}
function lambda(n,eta){return U(n,Math.cosh(eta))/(n+1)}
const completeCases=[{name:"anti",N:1,v:anti},{name:"tetra",N:2,v:tetra},{name:"octa",N:3,v:octa},{name:"ten",N:4,v:ten,w:w10},{name:"icosa",N:5,v:ico},{name:"tetra",N:1,v:tetra},{name:"icosa",N:2,v:ico}];
const generalDet=[];
for(const d of completeCases)for(const strengths of [[.15,.35,.7],[.2,1,1.4],[1.1,.25,2,.05], [.8,.8,.8,.8]]){
 const {N,v}=d,w=d.w??Array(v.length).fill(1/v.length);let det=0,history=0,mean=Array(N+1).fill(0),totalLam=strengths.reduce((p,e)=>p*lambda(N,e),1);
 function rec(k,x,v0,prob){
 if(k===strengths.length){history++;let f=U(N,x);for(let l=0;l<N;l++)f+=2*U(l,x);det+=prob*f/((N+1)**2*totalLam);for(let l=0;l<=N;l++)mean[l]+=prob*U(l,x);return}
 // Vary orientation with preceding outcome. Every z-axis rotation preserves completeness.
 let a=.2*k+.2*Math.sin(v0[2]),ca=Math.cos(a),sa=Math.sin(a);
 for(let i=0;i<v.length;i++){
  const n=[ca*v[i][0]-sa*v[i][1],sa*v[i][0]+ca*v[i][1],v[i][2]],e=strengths[k];
  const [xx,vv]=step(x,v0,n,Math.cosh(e),Math.sinh(e));rec(k+1,xx,vv,prob*w[i])
 }
 }
 rec(0,1,[0,0,0],1);
 let target=1/(N+1);for(let l=0;l<N;l++)target+=2*(l+1)/(N+1)**2*strengths.reduce((p,e)=>p*lambda(l,e)/lambda(N,e),1);
 let maxMomentResidual=0;for(let l=0;l<=N;l++){let t=(l+1)*strengths.reduce((p,e)=>p*lambda(l,e),1);maxMomentResidual=Math.max(maxMomentResidual,Math.abs(mean[l]-t)/t)}
 assert(Math.abs(det-target)<1e-10,"general deterministic fidelity");
 assert(maxMomentResidual<3e-10,"conditional moment");
 generalDet.push({name:d.name,N,strengths,history,det,target,maxMomentResidual})
}


// Full normalized complex Choi equivalence and coherent record measurement frame.
const ca=(a,b)=>[a[0]+b[0],a[1]+b[1]], cm=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], cj=a=>[a[0],-a[1]],cs=(a,x)=>[a[0]*x,a[1]*x], cdist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),cz=()=>[0,0];
function inner(a,b){return a.reduce((s,x,i)=>ca(s,cm(cj(x),b[i])),cz())}
function cross(n){return [[0,-n[2],n[1]],[n[2],0,-n[0]],[-n[1],n[0],0]]}
function matrix(n,c,s,isBoost,weight){
 const C=cross(n),a=1-c;
 return Array.from({length:9},(_,k)=>{let i=Math.floor(k/3),j=k%3,re=c*(i===j?1:0)+a*n[i]*n[j],im=0;if(isBoost)im=s*C[i][j];else re+=s*C[i][j];return [weight*re,weight*im]})
}
function choi(A){return Array.from({length:9},(_,i)=>Array.from({length:9},(_,j)=>A.reduce((s,v)=>ca(s,cm(v[i],cj(v[j]))),cz())))}
function projectionInv(v,p){
 let trace=cs(ca(ca(v[0],v[4]),v[8]),1/3);
 return v.map((x,k)=>{let i=Math.floor(k/3),j=k%3,y=v[3*j+i],sc=i===j?trace:cz(),sk=cs(ca(x,cs(y,-1)),.5),sy=ca(cs(ca(x,y),.5),cs(sc,-1));return ca(ca(cs(sc,1/p[0]),cs(sk,1/p[1])),cs(sy,1/p[2]))})
}
const coherent=[];
for(const eta of [.05,.2,.6,1,2,5,8]){
 const c=Math.cosh(eta),s=Math.sinh(eta),D=4*c*c-1,lam=D/3,wi=(c*c-1)/D,wr=3*c*c/D,rc=1/c,rs=Math.sqrt(1-rc*rc);
 const R=[matrix([0,0,1],1,0,false,Math.sqrt(wi/3))];
 for(let i=0;i<ten.length;i++)R.push(matrix(ten[i],rc,rs,false,Math.sqrt(wr*w10[i]/3)));
 const target=choi(R),p=[((1+2*c)/3)**2/lam,2*s*s/(9*lam),2*(c-1)**2/(45*lam)];
 let unitResidual=0;
 for(let k=0;k<R.length;k++){
  const w=k===0?wi:wr*w10[k-1],r=R[k].map(v=>cs(v,Math.sqrt(3/w)));
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)unitResidual=Math.max(unitResidual,cdist(inner([r[i],r[3+i],r[6+i]],[r[j],r[3+j],r[6+j]]),[i===j?1:0,0]));
 }
 for(const d of designs){
  const A=d.v.map((n,i)=>matrix(n,c,s,true,Math.sqrt(d.w[i]/(3*lam)))),C=choi(A);
  let choiResidual=0,measurementResidual=0,frameResidual=0;
  for(let i=0;i<9;i++)for(let j=0;j<9;j++)choiResidual=Math.max(choiResidual,cdist(C[i][j],target[i][j]));
  const W=R.map(r=>projectionInv(r,p)),Z=A.map(a=>projectionInv(a,p)),V=A.map(a=>W.map(w=>inner(a,w)));
  // A V = R where A is 9×m. Rows of V form a tight frame on support of A.
  for(let k=0;k<R.length;k++)for(let j=0;j<9;j++){let v=cz();for(let i=0;i<A.length;i++)v=ca(v,cm(A[i][j],V[i][k]));measurementResidual=Math.max(measurementResidual,cdist(v,R[k][j]));}
  for(let i=0;i<A.length;i++)for(let j=0;j<A.length;j++){let v=cz();for(let k=0;k<R.length;k++)v=ca(v,cm(V[i][k],cj(V[j][k])));frameResidual=Math.max(frameResidual,cdist(v,inner(A[i],Z[j])));}
  assert(choiResidual<1e-13&&unitResidual<1e-13,"random rotation Choi mismatch");
  assert(measurementResidual<2e-8&&frameResidual<2e-8,"coherent frame");
  coherent.push({eta,name:d.name,originalLabels:A.length,correctionLabels:R.length,wi,wr,theta:Math.acos(rc),choiResidual,unitResidual,measurementResidual,frameResidual});
 }
}

console.log(JSON.stringify({proofThresholds,enumeration,long,fixedStrength,generalDet,coherent},null,2));
