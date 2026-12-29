// Conditional quaternion controller circuit, context side-information and protected readout.
const result=(()=>{

const as=(p,m)=>{if(!p)throw Error(m)},mod=x=>((x%3)+3)%3,om=x=>[Math.cos(2*Math.PI*x/3),Math.sin(2*Math.PI*x/3)],zero=[0,0],one=[1,0],add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],sc=(a,s)=>a.map(x=>x*s),cj=([a,b])=>[a,-b],ab=([a,b])=>a*a+b*b,sub=(a,b)=>add(a,sc(b,-1));
const mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j))),I=n=>mat(n,n,(i,j)=>i===j?one:zero),mm=(A,B)=>mat(A.length,B[0].length,(i,j)=>A[i].reduce((s,a,k)=>add(s,mul(a,B[k][j])),zero)),tr=A=>mat(A[0].length,A.length,(i,j)=>A[j][i]),conj=A=>A.map(r=>r.map(cj)),dg=A=>conj(tr(A)),err=(A,B)=>Math.max(...A.flatMap((r,i)=>r.map((a,j)=>Math.sqrt(ab(sub(a,B[i][j])))))),kr=(A,B)=>mat(A.length*B.length,A[0].length*B[0].length,(i,j)=>mul(A[Math.floor(i/B.length)][Math.floor(j/B[0].length)],B[i%B.length][j%B[0].length])),mvC=(A,v)=>mm(A,v.map(x=>[x])).map(r=>r[0]),trace=A=>A.reduce((s,r,i)=>add(s,r[i]),zero),outer=(u,v)=>mat(u.length,v.length,(i,j)=>mul(u[i],cj(v[j])));
const F=mat(3,3,(i,j)=>sc(om(i*j),1/Math.sqrt(3))),P=mat(3,3,(i,j)=>i===j?om(2*i*i):zero),W=(p,q)=>mat(3,3,(i,j)=>i===mod(j+p)?om(2*p*q+q*j):zero),vec=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]),wk=vec.map(t=>W(...t));
const Id=[1,0,0,1],Fs=[0,2,1,0],Ps=[1,0,1,1],key=A=>A.join(""),mulF=(A,B)=>[mod(A[0]*B[0]+A[1]*B[2]),mod(A[0]*B[1]+A[1]*B[3]),mod(A[2]*B[0]+A[3]*B[2]),mod(A[2]*B[1]+A[3]*B[3])],mvF=(A,t)=>[mod(A[0]*t[0]+A[1]*t[1]),mod(A[2]*t[0]+A[3]*t[1])],ti=t=>3*t[0]+t[1];
let Q=[{A:Id,U:I(3),word:""}],Qmap=new Map([[key(Id),0]]);for(const q of Q)for(const [A,U,L] of [[Fs,F,"F"],[Ps,P,"P"]]){let z=mulF(q.A,A);if(!Qmap.has(key(z))){Qmap.set(key(z),Q.length);Q.push({A:z,U:mm(q.U,U),word:q.word+L})}}as(Q.length===24,"SL2");
const product=(i,j)=>{let a=Q[Math.floor(i/9)].A,b=Q[Math.floor(j/9)].A,t=vec[i%9],v=mvF(a,vec[j%9]);return 9*Qmap.get(key(mulF(a,b)))+ti(t.map((x,k)=>mod(x+v[k])))};
let M=Array.from({length:216},(_,i)=>Array.from({length:216},(_,j)=>product(i,j))),inv=M.map(r=>r.indexOf(0)),c=Array(216).fill(0n);for(let i=0;i<216;i++)for(let j=0;j<216;j++)c[M[M[M[i][j]][inv[i]]][inv[j]]]++;let support=c.map((x,i)=>x?i:-1).filter(i=>i>=0),qs=[...new Set(support.map(i=>Math.floor(i/9)))];as(support.length===72&&qs.length===8,"derived group");const local=new Map(support.map((x,i)=>[x,i])),conv=support.map(i=>support.map(j=>local.get(M[i][j]))),cc=support.map(i=>c[i]);for(const a of qs.slice(1))as(vec.slice(1).every(t=>ti(mvF(Q[a].A,t))!==ti(t)),"fixed point free");
const B=mat(9,9,(i,t)=>sc(wk[t].flat()[i],1/Math.sqrt(3))),SUM=mat(9,9,(i,j)=>i===3*mod(Math.floor(j/3)+j%3)+j%3?one:zero),CZ=mat(9,9,(i,j)=>i===j?om(2*Math.floor(j/3)*(j%3)):zero);
as(err(B,mm(SUM,mm(kr(I(3),F),CZ)))<1e-12,"Bell circuit");
let localCert=[],Dqs=[];for(const q of qs){let U=Q[q].U,C=mat(9,9,(t,v)=>sc(trace(mm(dg(wk[v]),mm(wk[t],U))),1/3)),D=mm(tr(B),mm(kr(I(3),dg(U)),conj(B)));as(err(D,dg(C))<1e-12&&err(mm(D,C),I(9))<1e-12,"conditional Clifford");Dqs.push(D);localCert.push({q,word:Q[q].word,coefficientUnitary:err(mm(D,C),I(9)),bellCircuit:err(D,dg(C))})}
let weights=Array(72).fill(0n);weights[0]=1n;let den=1n,genus=[];for(let g=1;g<=8;g++){let nw=Array(72).fill(0n);for(let i=0;i<72;i++)for(let j=0;j<72;j++)nw[conv[i][j]]+=weights[i]*cc[j];weights=nw;den*=46656n;as(weights.reduce((a,b)=>a+b,0n)===den,"normalization");
for(let qi=1;qi<8;qi++)as(weights.slice(9*qi,9*qi+9).every(x=>x===weights[9*qi]),"uniform translations conditional on context");
as(weights.slice(1,9).every(x=>x===weights[1]),"identity block radial");
const prob=weights.map(x=>Number(x)/Number(den)),pQ=qs.map((_,i)=>prob.slice(9*i,9*i+9).reduce((s,x)=>s+x,0)),r=Array(9).fill(0);let conditional=[],resid=0;
for(let qi=0;qi<8;qi++){let U=Q[qs[qi]].U,Ds=Dqs[qi];for(let v=0;v<9;v++){let K=mat(3,3,()=>zero);for(let t=0;t<9;t++){let term=mm(wk[t],U);K=K.map((row,i)=>row.map((a,j)=>add(a,mul(sc(Ds[v][t],Math.sqrt(prob[9*qi+t])),term[i][j]))))}
let p=qi===0?prob[v]:prob[9*qi];r[v]+=p;resid=Math.max(resid,err(K,wk[v].map(row=>row.map(x=>sc(x,Math.sqrt(p))))));conditional.push(p)}}
as(resid<1e-12,"exact conditioned Kraus");let vv=(1+8*64**(-g))/9;as(Math.abs(r[0]-vv)<1e-12&&r.slice(1).every(x=>Math.abs(x-(1-vv)/8)<1e-12),"depolarizing weights");
const A0=Math.sqrt(prob[0]),A1=Math.sqrt(prob[1]),B0=Math.sqrt(prob.slice(9).reduce((s,x)=>s+x,0)/9),theta0=Math.atan2(B0,A0),theta1=Math.atan2(B0,A1),rotate=(a,b,t)=>[a*Math.cos(t)+b*Math.sin(t),-a*Math.sin(t)+b*Math.cos(t)],t0=rotate(A0,B0,theta0),t1=rotate(A1,B0,theta1);as(Math.abs(t0[1])<1e-12&&Math.abs(t1[1])<1e-12&&Math.abs(t0[0]**2-r[0])<1e-12&&Math.abs(t1[0]**2-r[1])<1e-12,"context two-angle erase");
let crossOverlap=Math.sqrt(prob[0]/pQ[0])/3+8*Math.sqrt(prob[1]/pQ[0])/3;as(crossOverlap>0&&crossOverlap<=1+1e-12,"KL overlap");// If the coherent context is discarded AFTER D_q, the payload remains exactly correctable.
// Only v=0 vs v!=0 coherence of the retained controller suffers.
let ctheta=Math.cos(theta0-theta1),oneMinusCos=2*Math.sin((theta0-theta1)/2)**2,sin2=Math.sin(theta0-theta1)**2,controllerTraceDistance=oneMinusCos*Math.sqrt(r[0]*(1-r[0])),controllerInfidelity=2*r[0]*(1-r[0])*oneMinusCos,controllerPurityDefect=2*r[0]*(1-r[0])*sin2;
as(Math.abs(prob[0]-prob[1]-64**(-g))<1e-12,"exact marginal identity");
let contextEntropy=-pQ.reduce((s,p)=>s+p*Math.log2(p),0);
genus.push({g,conditionedKrausResidual:resid,contextProbabilities:pQ,contextEntropy,controllerTraceDistance,controllerInfidelity,controllerPurityDefect,theta0,theta1,conditionalAngle:theta0-theta1,contextOverlap:crossOverlap,r,conditionedRecovery:true,contextEraseResidual:Math.max(Math.abs(t0[1]),Math.abs(t1[1]))})}

let wrongContextTests=0,wrongContextError=0,minWrongF=1,maxWrongF=0; // uniform t sector q!=I
for(let qi=1;qi<8;qi++)for(let qj=0;qj<8;qj++)if(qi!==qj){let U=Q[qs[qi]].U,V=Q[qs[qj]].U,D=Dqs[qj],res=mm(dg(V),U),f=ab(trace(res))/9;minWrongF=Math.min(minWrongF,f);maxWrongF=Math.max(maxWrongF,f);
for(let v=0;v<9;v++){let K=mat(3,3,()=>zero);for(let t=0;t<9;t++){let term=mm(wk[t],U);K=K.map((row,i)=>row.map((a,j)=>add(a,mul(sc(D[v][t],1/3),term[i][j]))))}
let Kc=mm(dg(wk[v]),K),expect=res.map(r=>r.map(x=>sc(x,1/3)));wrongContextError=Math.max(wrongContextError,err(Kc,expect));wrongContextTests++}}
as(wrongContextError<1e-12&&Math.abs(minWrongF-1/9)<1e-12&&Math.abs(maxWrongF-1/9)<1e-12,"undetected wrong context");
// Knill-Laflamme: all pairs overlap positive scalar times a nontrivial Clifford.
let klPairs=0,minNonScalar=100;
for(const g of genus)for(let a=0;a<8;a++)for(let b=a+1;b<8;b++){let U=mm(dg(Q[qs[a]].U),Q[qs[b]].U),scalar=sc(trace(U),1/3),res=err(U,I(3).map(r=>r.map(x=>mul(scalar,x))))*((a===0||b===0)?g.contextOverlap:1);as(res>0.1,"KL fails");minNonScalar=Math.min(minNonScalar,res);klPairs++}
const parity=mm(F,F),projPlus=I(3).map((r,i)=>r.map((a,j)=>sc(add(a,parity[i][j]),.5))),projMinus=I(3).map((r,i)=>r.map((a,j)=>sc(sub(a,parity[i][j]),.5)));
let tw=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++){let E=mat(3,3,(a,b)=>a===i&&b===j?one:zero),A=mat(3,3,()=>zero);for(const q of qs){let U=Q[q].U,T=mm(U,mm(E,dg(U)));A=A.map((r,i)=>r.map((a,j)=>add(a,sc(T[i][j],1/8))))}let t1=sc(trace(mm(projPlus,E)),.5),t2=trace(mm(projMinus,E)),expected=projPlus.map((r,i)=>r.map((p,j)=>add(mul(p,t1),mul(projMinus[i][j],t2))));tw=Math.max(tw,err(A,expected))}as(tw<1e-12,"Q8 twirl");
const bw=(j,a)=>[a,mod(a+j),mod(a+2*j)],words=[];for(let j=0;j<3;j++){let z=[];for(let a=0;a<3;a++)for(let b=0;b<27;b++){let x=[b%3,Math.floor(b/3)%3,Math.floor(b/9)%3];z.push(bw(j,a).flatMap((t,i)=>bw(t,x[i])))}words.push(z)}
const wordIndex=new Map;for(let j=0;j<3;j++)for(const w of words[j])wordIndex.set(w.join(""),j);
let phaseChecks=0,sumChecks=0,cosetDist=9;for(let j=0;j<3;j++)for(const a of words[j]){as(mod(2*a.reduce((s,x)=>s+x*x,0))===mod(2*j*j),"transversal P");phaseChecks++;for(let k=0;k<3;k++)for(const b of words[k]){as(wordIndex.get(a.map((x,i)=>mod(x+b[i])).join(""))===mod(j+k),"transversal SUM");as(mod(a.reduce((s,x,i)=>s+x*b[i],0))===mod(j*k),"transversal CZ");sumChecks++;if(j!==k)cosetDist=Math.min(cosetDist,a.reduce((s,x,i)=>s+(x!==b[i]),0))}}
as(cosetDist===4,"distance");
let fcc=0; // F tensor: character sum over codewords vanishes outside logical F support
const digs=(v,n)=>Array.from({length:n},()=>{let x=v%3;v=Math.floor(v/3);return x});
for(let j=0;j<3;j++)for(let y=0;y<3**9;y++){let v=digs(y,9),ch=[0,0,0];for(const a of words[j])ch[mod(a.reduce((s,x,i)=>s+x*v[i],0))]++;let k=wordIndex.get(v.join(""));if(k===undefined)as(ch.every(x=>x===27),"F cancels");else as(ch[mod(j*k)]===81,"F logical");fcc++}
let read=0,repContext=0;for(let k=0;k<3;k++)for(const v of words[k])for(let j=0;j<9;j++)for(let e=1;e<3;e++){let u=v.slice();u[j]=mod(u[j]+e);let found=new Set;for(let a=0;a<3;a++)if(words[a].some(w=>w.reduce((s,x,i)=>s+(x!==u[i]),0)<=1))found.add(a);as(found.size===1&&found.has(k),"one fault decoder");read++}
for(let q=0;q<8;q++)for(let trit=0;trit<2;trit++)for(let share=0;share<3;share++)for(let e=1;e<3;e++){let d=[Math.floor(q/3),q%3],copies=[d.slice(),d.slice(),d.slice()];copies[share][trit]=mod(copies[share][trit]+e);let a=[0,1].map(i=>[0,1,2].find(t=>copies.filter(x=>x[i]===t).length>=2));as(3*a[0]+a[1]===q,"classical repeat context");repContext++}
return {wrongContextTests,wrongContextError,minWrongF,maxWrongF,klPairs,minNonScalar,commutatorPairs:216*216,contexts:qs.map(q=>({A:Q[q].A,word:Q[q].word})),localCert,genus,uniformQ8TwirlResidual:tw,twirlOptimalEntanglementFidelity:2/9,encoded:{phaseChecks,sumAndCZChecks:sumChecks,fourierCharacterChecks:fcc,cosetDistance:cosetDist,correctedSingleColumnReadouts:read,repetitionContextChecks:repContext}};

})();
console.log(JSON.stringify(result,null,2));
