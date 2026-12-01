function run(){
const N=650,C=18,A=12,T=150,D=78,a=(N+8)/(N*(N+2)),G=12*(D*T*T+2*(C-A/4)*C*N);
const controlN=4,controlC=.75,controlA=2,controlT=1,controlD=3;let higgs={scalar:(controlN+8)/(controlN*(controlN+2))*48,gaugeLinear:-12*controlC,gaugeQuartic:12*(controlD*controlT**2+2*(controlC-controlA/4)*controlC*controlN)/48};if(higgs.scalar!==24||higgs.gaugeLinear!==-9||higgs.gaugeQuartic!==1.125)throw Error("Higgs control");
let rows=[];for(let n=0;n<=2;n++){let b0=9-4*n,yRatio=n?52/(654/27+2*n):0,box=32*n*N*(N+1)/27*yRatio*yRatio,b=-12*C+8*n*yRatio,c=G-box,disc=b*b-4*a*c,afB=b+2*b0,afDisc=afB*afB-4*a*c;rows.push({vectorlikePairs:n,b0,yRatio,b,c,discriminant:disc,min:c-b*b/(4*a),afDiscriminant:afDisc,afMin:c-afB*afB/(4*a)})}
if(rows.some(r=>r.discriminant>=0||r.afDiscriminant>=0))throw Error("no-go");
return {N,C,A,T,D,a,G,higgs,rows,scope:"one-loop scalar trace inequality at weak coupling, 650 no direct Yukawa to chiral 27x27. Other scalar portals add nonnegative squared Hessian blocks; vectorlike test assumes flavor-universal 650 Yukawa and no other Yukawas of those vectorlike fields. No all-order or strong-coupling no-go."}
}
console.log(JSON.stringify(run(),null,2));
