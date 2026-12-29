// Translation leakage Clifford limits, quaternion gates, controller synthesis and selective protection.
const result=(()=>{

const as=(p,m)=>{if(!p)throw Error(m)},mod=x=>((x%3)+3)%3,om=x=>[Math.cos(2*Math.PI*x/3),Math.sin(2*Math.PI*x/3)],zero=[0,0],one=[1,0],add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],sc=(a,s)=>a.map(x=>x*s),cj=([a,b])=>[a,-b],ab=([a,b])=>a*a+b*b,sub=(a,b)=>add(a,sc(b,-1));
const mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j))),I=n=>mat(n,n,(i,j)=>i===j?one:zero),mm=(A,B)=>mat(A.length,B[0].length,(i,j)=>A[i].reduce((s,a,k)=>add(s,mul(a,B[k][j])),zero)),tr=A=>mat(A[0].length,A.length,(i,j)=>A[j][i]),conj=A=>A.map(r=>r.map(cj)),dg=A=>conj(tr(A)),err=(A,B)=>Math.max(...A.flatMap((r,i)=>r.map((a,j)=>Math.sqrt(ab(sub(a,B[i][j])))))),kr=(A,B)=>mat(A.length*B.length,A[0].length*B[0].length,(i,j)=>mul(A[Math.floor(i/B.length)][Math.floor(j/B[0].length)],B[i%B.length][j%B[0].length])),mvC=(A,v)=>mm(A,v.map(x=>[x])).map(r=>r[0]),trace=A=>A.reduce((s,r,i)=>add(s,r[i]),zero),outer=(u,v)=>mat(u.length,v.length,(i,j)=>mul(u[i],cj(v[j])));
const ph=t=>[Math.cos(t),Math.sin(t)],F=mat(3,3,(i,j)=>sc(om(i*j),1/Math.sqrt(3))),P=mat(3,3,(i,j)=>i===j?om(2*i*i):zero),W=(p,q)=>mat(3,3,(i,j)=>i===mod(j+p)?om(2*p*q+q*j):zero),vec=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]),wk=vec.map(t=>W(...t));
const Id=[1,0,0,1],Fs=[0,2,1,0],Ps=[1,0,1,1],key=A=>A.join(""),mulF=(A,B)=>[mod(A[0]*B[0]+A[1]*B[2]),mod(A[0]*B[1]+A[1]*B[3]),mod(A[2]*B[0]+A[3]*B[2]),mod(A[2]*B[1]+A[3]*B[3])],mvF=(A,t)=>[mod(A[0]*t[0]+A[1]*t[1]),mod(A[2]*t[0]+A[3]*t[1])],ti=t=>3*t[0]+t[1];
let Q=[{A:Id,U:I(3),word:""}],Qmap=new Map([[key(Id),0]]);for(const q of Q)for(const [A,U,L] of [[Fs,F,"F"],[Ps,P,"P"]]){let z=mulF(q.A,A);if(!Qmap.has(key(z))){Qmap.set(key(z),Q.length);Q.push({A:z,U:mm(q.U,U),word:q.word+L})}}as(Q.length===24,"SL2");
const product=(i,j)=>{let a=Q[Math.floor(i/9)].A,b=Q[Math.floor(j/9)].A,t=vec[i%9],v=mvF(a,vec[j%9]);return 9*Qmap.get(key(mulF(a,b)))+ti(t.map((x,k)=>mod(x+v[k])))};
let M=Array.from({length:216},(_,i)=>Array.from({length:216},(_,j)=>product(i,j))),inv=M.map(r=>r.indexOf(0)),c=Array(216).fill(0n);for(let i=0;i<216;i++)for(let j=0;j<216;j++)c[M[M[M[i][j]][inv[i]]][inv[j]]]++;let support=c.map((x,i)=>x?i:-1).filter(i=>i>=0),qs=[...new Set(support.map(i=>Math.floor(i/9)))];as(support.length===72&&qs.length===8,"derived group");const local=new Map(support.map((x,i)=>[x,i])),conv=support.map(i=>support.map(j=>local.get(M[i][j]))),cc=support.map(i=>c[i]);for(const a of qs.slice(1))as(vec.slice(1).every(t=>ti(mvF(Q[a].A,t))!==ti(t)),"fixed point free");
const B=mat(9,9,(i,t)=>sc(wk[t].flat()[i],1/Math.sqrt(3))),SUM=mat(9,9,(i,j)=>i===3*mod(Math.floor(j/3)+j%3)+j%3?one:zero),CZ=mat(9,9,(i,j)=>i===j?om(2*Math.floor(j/3)*(j%3)):zero);
as(err(B,mm(SUM,mm(kr(I(3),F),CZ)))<1e-12,"Bell circuit");
let localCert=[],Dqs=[];for(const q of qs){let U=Q[q].U,C=mat(9,9,(t,v)=>sc(trace(mm(dg(wk[v]),mm(wk[t],U))),1/3)),D=mm(tr(B),mm(kr(I(3),dg(U)),conj(B)));as(err(D,dg(C))<1e-12&&err(mm(D,C),I(9))<1e-12,"conditional Clifford");Dqs.push(D);localCert.push({q,word:Q[q].word,coefficientUnitary:err(mm(D,C),I(9)),bellCircuit:err(D,dg(C))})}

const rt=Math.sqrt(2),T=[[one,zero,zero],[zero,[1/rt,0],[1/rt,0]],[zero,[1/rt,0],[-1/rt,0]]],po=mat(3,3,(i,j)=>i===2&&j===2?one:zero),pe=mat(3,3,(i,j)=>i===j&&i<2?one:zero);
function normU(q){let A=mm(dg(T),mm(Q[q].U,T));let ph=cj(A[2][2]);return A.map(r=>r.map(x=>mul(x,ph)))}
const uq=qs.map(normU),axisQ=[0];for(let k=1;k<8;k++){const u=uq[k],trE=add(u[0][0],u[1][1]);if(Math.sqrt(ab(trE))<1e-9&&axisQ.slice(1).every(j=>Math.sqrt(ab(add(trace(mm(dg(uq[j]),u)),[-1,0])))<1e-9))axisQ.push(k)}
as(axisQ.length===4,"quaternion axes");
const even=A=>A.map((r,i)=>r.map((x,j)=>i<2&&j<2?x:zero)),axes=axisQ.map(i=>even(uq[i])),addM=(A,B)=>A.map((r,i)=>r.map((x,j)=>add(x,B[i][j]))),scaleM=(A,s)=>A.map(r=>r.map(x=>sc(x,s))),unit=q=>q.reduce((A,a,i)=>addM(A,scaleM(axes[i],a)),po);
const coords=A=>axes.map(E=>sc(trace(mm(dg(E),even(A))),.5));
let coordQ=uq.map(A=>coords(A).map(x=>{as(Math.abs(x[1])<1e-12,"real quaternion");return Math.round(x[0]*2)/2}));
let phaseSigns=[];let hurwitz=Q.map((q,i)=>{let z=coords(normU(i)),a=z.find(x=>Math.abs(x[1])>.1),sgn=a?Math.sign(a[0]*a[1]):0;phaseSigns.push(sgn);let qv=z.map(([x,y])=>Math.round(sgn?x+sgn*Math.sqrt(3)*y:2*x));let ref=qv.map(v=>sgn?sc(ph(sgn*Math.PI/3),v/2):[v/2,0]);as(err([z],[ref])<1e-12,"Hurwitz grid with relative phase");return qv});
as(new Set(hurwitz.map(x=>x.join(","))).size===24,"24 distinct");as(hurwitz.filter(x=>x.some(v=>Math.abs(v)===2)).length===8&&hurwitz.filter(x=>x.every(v=>Math.abs(v)===1)).length===16,"24 cell");
// Identify +axis/-axis context rows reliably.
const qiAxes=Array.from({length:4},(_,i)=>[coordQ.findIndex(q=>q[i]===1),coordQ.findIndex(q=>q[i]===-1)]);
as(qiAxes.flat().every(i=>i>=0)&&new Set(qiAxes.flat()).size===8,"Q8 axial context");
const norm=a=>Math.sqrt(a.reduce((s,x)=>s+x*x,0)),d0=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),Rmul=(A,B)=>Array.from({length:A.length},(_,i)=>Array.from({length:B[0].length},(_,j)=>d0(A[i],B.map(r=>r[j])))),Rtr=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>r[i])),RI=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))),Rerr=(A,B)=>Math.max(...A.flatMap((r,i)=>r.map((x,j)=>Math.abs(x-B[i][j]))));
const signs=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],simplex=x=>[[1,0,0,0],...signs.map(s=>[x,...s.map(v=>v*Math.sqrt((1-x*x)/3))])];
function outerR(a,b){return a.map(x=>b.map(y=>x*y))}
function moment(qs,p){let M=RI(5).map(r=>r.map(()=>0));for(let j=0;j<p.length;j++){let v=[1,...qs[j]];M=M.map((r,i)=>r.map((x,k)=>x+p[j]*v[i]*v[k]))}return M}
function gath(a){let u=a.map(x=>x/norm(a)),O=RI(a.length); // Givens gather real vector into first coordinate.
for(let j=a.length-1;j>0;j--){let c=u[0]/Math.hypot(u[0],u[j]),s=u[j]/Math.hypot(u[0],u[j]),r=O[0].slice(),t=O[j].slice();O[0]=r.map((x,k)=>c*x+s*t[k]);O[j]=r.map((x,k)=>-s*x+c*t[k]);u[0]=Math.hypot(u[0],u[j]);u[j]=0}
return O}
function orth3(A){let u=A[0].map(x=>x/norm(A[0])),b=A[1].map((x,i)=>x-d0(A[1],u)*u[i]),v=b.map(x=>x/norm(b)),w=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];return [u,v,w]}
const walsh=[[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]].map(r=>r.map(x=>x/2));
let weights=Array(72).fill(0n);weights[0]=1n;let den=1n,genus=[],jointChecks=0,maxresid=0;for(let g=0;g<=8;g++){
 if(g===0){weights=Array(72).fill(1n);den=72n}else if(g===1){weights=cc.slice();den=46656n}else{let nw=Array(72).fill(0n);for(let i=0;i<72;i++)for(let j=0;j<72;j++)nw[conv[i][j]]+=weights[i]*cc[j];weights=nw;den*=46656n}
let allRows=[];for(const t of [0,1]){let p=qs.map((_,i)=>Number(weights[9*i+t]));let s=p.reduce((a,b)=>a+b,0);p=p.map(x=>x/s);let pplus=p[qiAxes[0][0]],pminus=p[qiAxes[0][1]],ps=p[qiAxes[1][0]];as(qiAxes.slice(1).flat().every(i=>Math.abs(p[i]-ps)<1e-12),"isotropic spatial");
let m=pplus-pminus,a=pplus+pminus,x=(m-a)/(1-m),w=(m-x)/(1-x),lat=simplex(x),ww=[w,...Array(4).fill((1-w)/4)];as(w>0&&w<1&&x>-1&&x<1,"valid latitude");
let mr=Rerr(moment(coordQ,p),moment(lat,ww));as(mr<1e-12,"moment equality");
// Actual small-register Kraus basis construction. After 3 sign Hadamards and 2 gather rotations,
// the real axis pair + gathered spatial-plus hold P_o and Q0 vectors, with three spatial-minus separate.
let inp=[[Math.sqrt(pplus),Math.sqrt(pminus),Math.sqrt(6*ps)],[Math.sqrt(pplus),-Math.sqrt(pminus),0]],out=[[Math.sqrt(w),Math.sqrt(1-w),0],[Math.sqrt(w),x*Math.sqrt(1-w),0]],rot=Rmul(Rtr(orth3(out)),orth3(inp));as(Rerr(Rmul(rot,Rtr(inp)),Rtr(out))<1e-12,"3d context rotation");
let sp=Math.sqrt(2*ps),kraus0=scaleM(unit(lat[0]),Math.sqrt(w)),actual=[scaleM(unit([1,0,0,0]),Math.sqrt(w))];
let maty=[addM(scaleM(po,Math.sqrt(1-w)),scaleM(axes[0],x*Math.sqrt(1-w))),...axes.slice(1).map(E=>scaleM(E,sp))];
for(let j=0;j<4;j++)actual.push(maty.reduce((A,U,i)=>addM(A,scaleM(U,walsh[j][i])),mat(3,3,()=>zero)));

let actualK=qiAxes.flat().map(i=>scaleM(uq[i],Math.sqrt(p[i])));
function applySub(rows,O){let prev=rows.map(i=>actualK[i]);for(let j=0;j<rows.length;j++)actualK[rows[j]]=prev.reduce((S,K,i)=>addM(S,scaleM(K,O[j][i])),mat(3,3,()=>zero))}
const H=[[1/rt,1/rt],[1/rt,-1/rt]];for(const j of [2,4,6])applySub([j,j+1],H);applySub([2,4,6],gath([1,1,1]));applySub([0,1,2],rot);applySub([1,3,5,7],walsh);
let fullCompileResidual=Math.max(...[0,1,3,5,7].map((i,j)=>err(actualK[i],actual[j])),...[2,4,6].map(i=>err(actualK[i],mat(3,3,()=>zero))));as(fullCompileResidual<1e-12,"full 8 context circuit");
let mr2=Math.max(...actual.map((A,j)=>err(A,scaleM(unit(lat[j]),Math.sqrt(ww[j])))));as(mr2<1e-12,"compiled Kraus");
for(let j=1;j<5;j++){let U=unit(lat[j]);as(err(mm(U,dg(U)),I(3))<1e-12,"unitary");let traceSq=ab(trace(U));as(traceSq>0&&traceSq<1,"not Clifford trace");}
// actual complete channel equality all 9 matrix units
let cr=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=mat(3,3,(a,b)=>a===i&&b===j?one:zero),A=uq.reduce((S,U,k)=>addM(S,scaleM(mm(U,mm(E,dg(U))),p[k])),mat(3,3,()=>zero)),B=actual.reduce((S,K)=>addM(S,mm(K,mm(E,dg(K)))),mat(3,3,()=>zero));cr=Math.max(cr,err(A,B));jointChecks++}as(cr<1e-12,"channel");maxresid=Math.max(maxresid,cr);
allRows.push({t,x,w,traceSq:ab(trace(unit(lat[1]))),momentResidual:mr,compiledKrausResidual:mr2,fullCompileResidual,channelResidual:cr,contextRot:rot})}
as(Math.abs(allRows[0].x-allRows[1].x)<1e-12,"translation-independent latitude");genus.push({g,uniform:g===0,rows:allRows})}
// Uniform Clifford-restricted parity twirl: exact support exclusion on 16 half-sign vertices.
// Columns [1, sign coordinates, pair products], RHS e0. Minimal support columns independent.
const signs16=hurwitz.filter(x=>x.every(v=>Math.abs(v)===1));const cols=signs16.map(x=>[1,...x,...x.flatMap((a,i)=>x.slice(i+1).map(b=>a*b))]);
function det(A){let B=A.map(r=>r.map(BigInt)),n=B.length,p=1n,s=1n;for(let k=0;k<n-1;k++){let i=k;while(i<n&&B[i][k]===0n)i++;if(i===n)return 0n;if(i!==k){[B[i],B[k]]=[B[k],B[i]];s=-s}let v=B[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++)B[i][j]=(B[i][j]*v-B[i][k]*B[k][j])/p;for(let i=k+1;i<n;i++)B[i][k]=0n;p=v}return s*B[n-1][n-1]}
let census=[];for(let k=5;k<=7;k++){let tested=0,indep=0,feasible=0;function rec(a,i){if(a.length===k){tested++;let C=a.map(j=>cols[j]),G=C.map(x=>C.map(y=>d0(x,y))),D=det(G);if(!D)return;indep++;let num=G.map((r,i)=>det(G.map((v,j)=>v.map((x,l)=>l===i?1:x))));if(num.some(v=>v*D<=0n))return;let v=C[0].map((x,i)=>C.reduce((s,c,j)=>s+BigInt(c[i])*num[j],0n));if(v.every((x,i)=>x===(i===0?D:0n)))feasible++;return}for(let j=i;j<=16-(k-a.length);j++)rec([...a,j],j+1)}rec([],0);as(feasible===0,"clifford support below8");census.push({k,tested,independent:indep,feasible})}

// Uniform one-coordinate leakage: explicit 27-dimensional controller basis instrument for each p.
function inner(a,b){return a.reduce((s,x,i)=>add(s,mul(cj(x),b[i])),zero)}
function orthExtend(vs,n){let out=vs.map(v=>v.slice());for(let i=0;i<n;i++){let v=Array.from({length:n},(_,k)=>k===i?one:zero);for(let u of out){let c=inner(u,v);v=v.map((x,j)=>sub(x,mul(u[j],c)))}let l=Math.sqrt(inner(v,v)[0]);if(l>1e-9)out.push(v.map(x=>sc(x,1/l)))}as(out.length===n,"basis extend");return tr(out)}
function qrCount(M){let A=M.map(r=>r.map(x=>x.slice())),n=A.length,count=0;for(let j=0;j<n;j++)for(let i=n-1;i>j;i--){let a=A[j][j],b=A[i][j];if(ab(b)<1e-24)continue;let r=Math.sqrt(ab(a)+ab(b)),u=A[j].slice(),v=A[i].slice();A[j]=u.map((x,k)=>sc(add(mul(cj(a),x),mul(cj(b),v[k])),1/r));A[i]=u.map((x,k)=>sc(add(sc(mul(b,x),-1),mul(a,v[k])),1/r));count++}let diag=mat(n,n,(i,j)=>i===j?A[i][i]:zero),res=err(A,diag);as(res<1e-10,"QR decomposition");return {givens:count,diagonalPhases:n,qrResidual:res}}
let partial=[];
for(let p=0;p<3;p++){
 let K=[];for(let z=0;z<3;z++)for(let U of uq)K.push(scaleM(mm(W(p,z),mm(T,U)),1/Math.sqrt(24)));
 let L=[];for(let r=0;r<3;r++)if(r!==p){let rows=[0,1,2].filter(a=>a!==r);rows.push(r);let R=mat(3,3,(i,j)=>i===rows[j]?one:zero);for(let q of simplex(-.25))L.push(scaleM(mm(R,unit(q)),1/Math.sqrt(10)))}
 let Kf=K.map(U=>U.flat()),Lf=L.map(U=>U.flat()),Kmat=tr(Kf),Lmat=tr(Lf),M=mm(Kmat,dg(Kmat)),N=mm(Lmat,dg(Lmat));as(err(M,N)<1e-12,"15 partial channel equal");
 let occupied=Array.from({length:9},(_,i)=>i).filter(i=>ab(M[i][i])>1e-9);as(occupied.length===8,"rank8");
 const pad=(a,n)=>[...a,...Array(n-a.length).fill(zero)],Ei=occupied.map(i=>pad(Kmat[i].map(x=>sc(x,1/Math.sqrt(M[i][i][0]))),27)),Fo=occupied.map(i=>pad(Lmat[i].map(x=>sc(x,1/Math.sqrt(M[i][i][0]))),27));
 let U=mm(orthExtend(Fo,27),dg(orthExtend(Ei,27)));as(err(mm(dg(U),U),I(27))<1e-10,"controller unitary");
 let direct=mm(U,[...Kf,...Array(3).fill(Array(9).fill(zero))]),desired=[...Lf,...Array(17).fill(Array(9).fill(zero))],res=err(direct,desired);as(res<1e-10,"actual 10 outcomes");
 partial.push({p,rank:occupied.length,channelResidual:err(M,N),compiledKrausResidual:res,...qrCount(U)});
}

// Exact class recurrence certificate for all genera.
const clas=i=>i===0?0:Math.floor(i/9)===0?1:key(Q[Math.floor(i/9)].A)==="2002"?2:3;
const reps=Array.from({length:4},(_,j)=>support.find(i=>clas(i)===j)),Tm=reps.map(y=>Array.from({length:4},(_,j)=>support.filter(x=>clas(x)===j).reduce((s,x)=>s+Number(c[M[inv[x]][y]]),0))),vdelta=[1,-1,0,0],vell=[0,1,1,-2],vv=[0,0,-1,1],lmul=v=>Tm[0].map((_,j)=>v.reduce((s,x,i)=>s+x*Tm[i][j],0));
as(lmul(vdelta).every((x,i)=>x===729*vdelta[i]),"delta recurrence");
as(lmul(vell).every((x,i)=>x===5184*vell[i]+495*vdelta[i]),"ell recurrence");
as(lmul(vv).every((x,i)=>x===11664*vv[i]+3240*vell[i]+360*vdelta[i]),"v recurrence");
// Independent ideal flagged erasures: exact mask census of hierarchical [[9,1,4]]_3 and 3-copy labels.
let masksByWeight=Array(10).fill(0),okByWeight=Array(10).fill(0);for(let b=0;b<512;b++){let bits=Array.from({length:9},(_,i)=>(b>>i)&1),w=bits.reduce((s,x)=>s+x,0),bad=[0,1,2].filter(j=>bits.slice(3*j,3*j+3).reduce((s,x)=>s+x,0)>=2).length;masksByWeight[w]++;if(bad<2)okByWeight[w]++}
function erasure(p){let good=okByWeight.reduce((s,x,w)=>s+x*p**w*(1-p)**(9-w),0),f=x=>3*x*x-2*x*x*x;as(Math.abs(good-(1-f(f(p))))<1e-13,"recursive ideal erasure");
return {p,physicalQutritsSelective:24,physicalQutritsFiveCopy:28,physicalQutritsUniform:36,selectiveSuccess:good**2*(1-p**3)**2,fiveCopySelectiveSuccess:good**2*(1-p**5)**2,uniformSuccess:good**4,twoTranslationSuccess:good**2,contextLabelSuccess:(1-p**3)**2}}
let erasures=[.01,.05,.1,.2,.3,.4,.49].map(erasure);
return {classRecurrence:{Tm,divisor:46656},erasure:{masksByWeight,okByWeight,rows:erasures},partial,phaseSigns,hurwitz24:hurwitz,axisQ,qiAxes,genus,census,jointMatrixUnitChecks:jointChecks,maxChannelResidual:maxresid};

})();
console.log(JSON.stringify(result,null,2));
