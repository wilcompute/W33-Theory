// Native six-chart exchange, mediated stiffness, nonlinear matter covariance.
// Standalone node gravity.mjs, no dependencies.
const assert=(p,m)=>{if(!p)throw Error(m)};
const dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0),norm=u=>Math.sqrt(dot(u,u)),sc=(u,a)=>u.map(x=>x*a),add=(u,v)=>u.map((x,i)=>x+v[i]),sub=(u,v)=>u.map((x,i)=>x-v[i]),unit=u=>sc(u,1/norm(u));
function gram(vs){const R=[];for(const u of vs){let v=u.slice();for(const x of R)v=sub(v,sc(x,dot(v,x)));if(norm(v)>1e-10)R.push(unit(v))}return R}
const eig=(A)=>{
 A=A.map(r=>r.slice());const n=A.length;
 for(let it=0;it<100*n*n;it++){
 let p=0,q=1,m=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(Math.abs(A[i][j])>m){m=Math.abs(A[i][j]);p=i;q=j}
 if(m<1e-12)return A.map((r,i)=>r[i]).sort((a,b)=>a-b);
 const t=.5*Math.atan2(2*A[p][q],A[q][q]-A[p][p]),c=Math.cos(t),s=Math.sin(t);
 const x=A[p][p],y=A[q][q],z=A[p][q];
 for(let i=0;i<n;i++)if(i!==p&&i!==q){let a=A[i][p],b=A[i][q];A[i][p]=A[p][i]=c*a-s*b;A[i][q]=A[q][i]=s*a+c*b}
 A[p][p]=c*c*x+s*s*y-2*c*s*z;A[q][q]=s*s*x+c*c*y+2*c*s*z;A[p][q]=A[q][p]=0;
 }
 throw Error("Jacobi nonconvergence");
};
const cmp=(x,y)=>{assert(x.length===y.length,"spectrum dimension");return Math.max(...x.map((v,i)=>Math.abs(v-y[i])))};
const rep=(x,n)=>Array(n).fill(x),sort=a=>a.sort((x,y)=>x-y);
const n=6,e=i=>Array.from({length:6},(_,j)=>+(i===j)),one=Array(6).fill(1),B=Array.from({length:6},(_,i)=>unit(sub(e(i),sc(one,1/6))));
const V=gram(Array.from({length:5},(_,i)=>sub(e(i),e(5))));
const bc=B.map(b=>V.map(v=>dot(b,v)));
let exchangeErr=0;const exchangeCases=[];
for(const J of [.3,1,2])for(const D of [0,.2,1,3,10,50,200]){
 // Actual local 6-site one-color excitation Hamiltonian (6x5 modes).
 const H=Array.from({length:30},(_,a)=>Array.from({length:30},(_,b)=>{
 const i=Math.floor(a/5),j=Math.floor(b/5),x=a%5,y=b%5;
 return i===j?D*bc[i][x]*bc[i][y]:-J*(x===y);
 }));
 const es=eig(H),rad=Math.sqrt(D*D+36/5*J*D+36*J*J),lo=(D-4*J-rad)/2,hi=(D-4*J+rad)/2;
 const exp=sort([...rep(lo,5),...rep(hi,5),...rep(J,19),J+D]);
 const err=cmp(es,exp);assert(err<1e-9,"actual finite exchange spectrum");exchangeErr=Math.max(exchangeErr,err);
 exchangeCases.push({J,D,ground:lo,relativeGap:J-lo,traceGap:lo+5*J,onsiteLeakage:.5*(1-(D+18/5*J)/rad)});
}
// Build 30 chart modes (5 each, including trace) and 30 link mediator modes.
// Chart f_i belongs to W_i in V plus scalar trace coordinate.
const pairs=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)pairs.push([i,j]);
const W=Array.from({length:6},(_,i)=>{
 const kept=[0,1,2,3,4,5].filter(j=>j!==i),a=kept.pop();
 return [...gram(kept.map(j=>sub(e(j),e(a)))).map(f=>[...f,0]),[0,0,0,0,0,0,1]];
});
const Fs=[];for(let i=0;i<6;i++)for(const v of W[i])Fs.push(Array.from({length:6},(_,j)=>j===i?v:Array(7).fill(0)));
const A=Fs.map(F=>pairs.flatMap(([i,j])=>sub(F[i],F[j])));
const T=[];for(let l=0;l<pairs.length;l++){
 const [i,j]=pairs[l];for(const v of gram([B[i],B[j]])){
 T.push(pairs.flatMap((_,k)=>k===l?[...v,0]:Array(7).fill(0)));
 }
}
const all=[...A,...T.map(v=>sc(v,-1))],K=all.map(a=>all.map(b=>dot(a,b)));
const lambda=eig(K),spec=sort([...rep(0,6),...rep(11/5,5),...rep((7-Math.sqrt(31))/2,10),...rep((7+Math.sqrt(31))/2,10),...rep((7-Math.sqrt(29))/2,9),...rep((7+Math.sqrt(29))/2,9),...rep(1,6),...rep(6,5)]);
const lockErr=cmp(lambda,spec);assert(lockErr<1e-9,"actual 60D lock spectrum");
const mediatorCases=[];let mediatorErr=0;
const eig2=(a,b,c)=>[(a+c-Math.hypot(a-c,2*b))/2,(a+c+Math.hypot(a-c,2*b))/2];
for(const kappa of [0,.01,.1,1])for(const x of [0,.01,.4,2])for(const [rf,rm] of [[1,0],[1,1],[2,.3]]){
 const H=K.map((r,i)=>r.map((v,j)=>v+(i===j?(i<30?rf*x:kappa+rm*x):0)));
 const m=1+kappa+rm*x,g=rf*x;
 let exp=[];
 for(const [a,w,mul] of [[6/5,6/5,5],[6,1.5,10],[6,1,9]])for(const z of eig2(a+g,-Math.sqrt(w),m))exp.push(...rep(z,mul));
 exp.push(...rep(m,6),g,...rep(6+g,5));
 const es=eig(H),ee=cmp(es,sort(exp));assert(ee<2e-9,"shifted mediator spectrum");mediatorErr=Math.max(mediatorErr,ee);
 mediatorCases.push({kappa,x,rf,rm,tensorEigen:eig2(6/5+g,-Math.sqrt(6/5),m)[0],traceEigen:g});
}
// Matrix exponential and nonlinear scalar inverse metric from actual icosahedral axes.
const mI=[1,0,0,0,1,0,0,0,1],tr=A=>A[0]+A[4]+A[8],mul=(A,B)=>Array.from({length:9},(_,x)=>{const i=Math.floor(x/3),j=x%3;return [0,1,2].reduce((s,k)=>s+A[3*i+k]*B[3*k+j],0)});
function exp(A){let T=mI.slice(),S=T.slice();for(let k=1;k<=50;k++){T=sc(mul(T,A),1/k);S=add(S,T)}return S}
const det=A=>A[0]*(A[4]*A[8]-A[5]*A[7])-A[1]*(A[3]*A[8]-A[5]*A[6])+A[2]*(A[3]*A[7]-A[4]*A[6]);
const outer=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
const phi=(1+Math.sqrt(5))/2,axes=[[0,1,phi],[0,-1,phi],[1,phi,0],[-1,phi,0],[phi,0,1],[phi,0,-1]].map(unit);
const Bs=axes.map(n=>sc(sub(outer(n,n),sc(mI,1/3)),Math.sqrt(1.5)));
let seed=20261229;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
const matterCases=[],ratios={};let meanError=0,varianceError=0,localDetError=0,bracketGapMin=Infinity;
for(let size of [.005,.02,.1,.3,1,2]){
 let rr=[];
 for(let j=0;j<100;j++){
 const r=Array.from({length:9},()=>2*rnd()-1),h0=r.map((x,i)=>(x+r[(i%3)*3+Math.floor(i/3)])/2),h=sc(unit(sub(h0,sc(mI,tr(h0)/3))),size);
 const hs=Bs.map(B=>sc(sub(h,sc(B,dot(h,B))),5/4));
 const avg=hs.reduce((x,y)=>add(x,sc(y,1/6)),Array(9).fill(0));meanError=Math.max(meanError,norm(sub(avg,h)));
 const variance=hs.reduce((z,a)=>z+dot(sub(a,h),sub(a,h))/6,0);varianceError=Math.max(varianceError,Math.abs(variance-size*size/4));
 const qs=hs.map(h1=>exp(sc(h1,-1)));for(const q of qs)localDetError=Math.max(localDetError,Math.abs(det(q)-1));
 const Q=qs.reduce((x,y)=>add(x,sc(y,1/6)),Array(9).fill(0)),G=exp(sc(h,-1)),diff=sub(Q,G),logdet=Math.log(det(Q));
 assert(logdet>0&&tr(diff)>0,"strict matter volume and trace anomaly");
 rr.push(logdet/(size*size));bracketGapMin=Math.min(bracketGapMin,norm(diff));
 if(j===0)matterCases.push({size,traceDifference:tr(diff),logdet,ratio:logdet/size**2,bracketMetricGap:norm(diff)});
 }
 ratios[size]={min:Math.min(...rr),mean:rr.reduce((a,b)=>a+b,0)/rr.length,max:Math.max(...rr)};
}
assert(meanError<1e-12&&varianceError<1e-12&&localDetError<1e-10,"matter calibrated variance");
// Full finite onsite penalty: add 6 forbidden local amplitudes to actual 60D spring matrix.
const Aforbid=Array.from({length:6},(_,i)=>pairs.flatMap(([j,k])=>j===i?[...B[i],0]:k===i?[-B[i][0],-B[i][1],-B[i][2],-B[i][3],-B[i][4],-B[i][5],0]:Array(7).fill(0)));
const every=[...all,...Aforbid],K66=every.map(a=>every.map(b=>dot(a,b)));
const fullFinite=[];
for(const D of [.01,.1,1,3,10,100]){
 const es=eig(K66.map((r,i)=>r.map((v,j)=>v+(i===j&&i>=60?D:0))));
 const lower=Math.min(D/(D+12)*(7-Math.sqrt(31))/2,D/2);
 assert(Math.max(...es.slice(0,6).map(Math.abs))<1e-9&&es[6]>=lower-1e-10,"finite positive onsite gap");
 fullFinite.push({D,zeroResidual:Math.max(...es.slice(0,6).map(Math.abs)),gap:es[6],lower});
}
// Noncommuting log-metric kinetic test. g=exp h, Dexp_h in eigenbasis.
// Dexp is symmetric wrt Frobenius; canonical momentum p=(Dexp_h)^T pi.
let logResidual=0;const logKinetic=[];
for(const s of [.1,.5,1,2,4]){
 const h=[s,0,0,0,-s,0,0,0,0],p=[0,1/Math.sqrt(2),0,1/Math.sqrt(2),0,0,0,0,0];
 const delta=1e-5,actual=sc(sub(exp(add(h,sc(p,delta))),exp(sub(h,sc(p,delta)))),1/(2*delta));
 const expected=sc(p,Math.sinh(s)/s),err=norm(sub(actual,expected));logResidual=Math.max(logResidual,err);
 assert(err<1e-8,"Dexp noncommuting log derivative");
 logKinetic.push({s,flatLogWeight:1,requiredDeWittWeight:(s/Math.sinh(s))**2,derivativeResidual:err});
}
const result={fullFinite,logResidual,logKinetic,exchangeErr,exchangeCases,lockErr,lockSpectrum:lambda,mediatorErr,mediatorCases,matterCases,matterRatios:ratios,meanError,varianceError,localDetError,bracketGapMin};
console.log(JSON.stringify(result,null,2));
