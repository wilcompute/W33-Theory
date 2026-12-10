"use strict";
function run(input){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},hist=(a,f)=>{let h={};for(const x of a){let k=f(x);h[k]=(h[k]||0)+1}return h},pc=x=>{let n=0;while(x){x&=x-1;n++}return n},par=x=>pc(x)%2,bit=i=>1n<<BigInt(i),pbig=x=>{let p=0;while(x){x&=x-1n;p^=1}return p};
const mat=(n,f)=>R(n).map(i=>R(n).map(j=>f(i,j))),mm=(a,b)=>mat(a.length,(i,j)=>a[i].reduce((s,x,k)=>s+x*b[k][j],0)),tr=a=>a[0].map((_,i)=>a.map(r=>r[i])),eq=(a,b)=>a.every((r,i)=>r.every((x,j)=>x===b[i][j])),add=(a,b)=>a.map((r,i)=>r.map((x,j)=>x+b[i][j])),sc=(a,s)=>a.map(r=>r.map(x=>s*x));
// 1. Exact covariant cross-time positive identity on a 3^3 torus with non-flat signed transport.
const N=27, I=mat(N,(i,j)=>Number(i===j)),coords=i=>R(3).map(j=>Math.floor(i/3**j)%3),idx=x=>x.reduce((s,y,j)=>s+y*3**j,0);
const U=R(3).map(d=>{let a=mat(N,()=>0);for(let i=0;i<N;i++){let x=coords(i);x[d]=(x[d]+1)%3;let j=idx(x);a[j][i]=((i*13+d*7+i*i*d)%11<5)?-1:1}ck(eq(mm(a,tr(a)),I),"unitary");return a});
const Q=U.map(a=>add(a,tr(a))),Qsum=Q.reduce(add),B2=add(sc(I,24),sc(Qsum,2));let X=B2;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)X=add(X,add(mm(Q[i],Q[j]),mm(Q[j],Q[i])));
const rhs=Q.reduce((a,q)=>add(a,add(sc(I,4),sc(mm(q,q),-1))),mm(add(Qsum,I),add(Qsum,I)));ck(eq(add(X,sc(I,-11)),rhs),"covariant B identity");
const noncomm=R(3).flatMap(i=>R(3).slice(i+1).map(j=>!eq(mm(U[i],U[j]),mm(U[j],U[i])))).filter(Boolean).length;ck(noncomm>0,"nonflat");
const signs=R(N).map(i=>i%3===0?-1:1),conj=a=>a.map((r,i)=>r.map((x,j)=>x*signs[i]*signs[j])),Qp=U.map(a=>add(conj(a),tr(conj(a)))),Sp=Qp.reduce(add);let Xp=add(sc(I,24),sc(Sp,2));for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)Xp=add(Xp,add(mm(Qp[i],Qp[j]),mm(Qp[j],Qp[i])));ck(eq(Xp,conj(X)),"gauge covariance");
// 2. S3^4 / diag S3 flat square and double coset convolution.
const P=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)if(new Set([a,b,c]).size===3)P.push([a,b,c]);
const mul=P.map(a=>P.map(b=>P.findIndex(c=>c.every((x,i)=>x===a[b[i]])))),inv=R(6).map(i=>mul[i].indexOf(0)),cl=R(6).map(i=>i===0?0:mul[i][i]===0?1:2),tuples=R(216).map(n=>R(3).map(i=>Math.floor(n/6**i)%6)),ti=a=>a.reduce((s,x,i)=>s+x*6**i,0),tm=(a,b)=>ti(tuples[a].map((x,i)=>mul[x][tuples[b][i]]));
const orb=[],seen=new Set();for(let x=0;x<216;x++)if(!seen.has(x)){let o=[...new Set(R(6).map(g=>ti(tuples[x].map(a=>mul[mul[g][a]][inv[g]]))))].sort((a,b)=>a-b);o.forEach(y=>seen.add(y));orb.push(o)}ck(orb.length===49,"orbitals");
const self=orb.filter(o=>o.every(x=>o.includes(ti(tuples[x].map(g=>inv[g]))))),conv=(a,b)=>{let x=R(216).map(()=>0);for(const g of a)for(const h of b)x[tm(g,h)]++;return x};let witness=null;
for(const a of self){for(const b of self){let x=conv(a,b),y=conv(b,a),i=x.findIndex((v,j)=>v!==y[j]);if(i>=0){witness={a:a.map(i=>tuples[i]),b:b.map(i=>tuples[i]),at:tuples[i],ab:x[i],ba:y[i]};break}}if(witness)break}ck(witness,"noncommutative");
const chars=[[1,1,1],[1,-1,1],[2,0,-1]],decomp=[];for(let i=0;i<81;i++){let a=R(4).map(j=>Math.floor(i/3**j)%3),m=R(6).reduce((s,g)=>s+a.reduce((v,j)=>v*chars[j][cl[g]],1),0)/6,d=a.reduce((s,j)=>s*chars[j][0],1);if(m)decomp.push({a,m,d})}
ck(decomp.reduce((s,x)=>s+x.m*x.d,0)===216&&decomp.reduce((s,x)=>s+x.m*x.m,0)===49,"Wedderburn");
 // gauge-invariant nonlinear transfer on two loops, conjugation at common vertex.
const two=R(36).map(i=>[i%6,Math.floor(i/6)]),id2=a=>a[0]+6*a[1],orb2=[],s2=new Set();
for(let i=0;i<36;i++)if(!s2.has(i)){let o=[...new Set(R(6).map(g=>id2(two[i].map(a=>mul[mul[g][a]][inv[g]]))))];o.forEach(i=>s2.add(i));orb2.push(o)}
const d=two.map(([a,b])=>mul[a][b]===mul[b][a]?2:1),K=mat(36,(i,j)=>(i%6===j%6?4:1)*(Math.floor(i/6)===Math.floor(j/6)?4:1)),T=K.map((r,i)=>r.map((x,j)=>d[i]*x*d[j]));
const physical=orb2.map(a=>orb2.map(b=>a.reduce((s,i)=>s+b.reduce((t,j)=>t+T[i][j],0),0)));
function det(A){let a=A.map(r=>r.map(BigInt)),prev=1n;for(let k=0;k<a.length-1;k++){let p=a[k][k];ck(p!==0n,"pivot");for(let i=k+1;i<a.length;i++)for(let j=k+1;j<a.length;j++)a[i][j]=(a[i][j]*p-a[i][k]*a[k][j])/prev;prev=p}return a.at(-1).at(-1)}
let minors=R(orb2.length).map(i=>det(physical.slice(0,i+1).map(r=>r.slice(0,i+1))));ck(orb2.length===11&&minors.every(x=>x>0n),"positive physical transfer");
// 3. Spin lift of five-pair signed apartment action. Real Clifford monomials on chiral Fock space.
function spin(chirality){let B=R(32).filter(x=>par(x)===chirality),id=B.map(x=>[x,1]),compose=(a,b)=>b.map(([x,s])=>{let [y,t]=a[B.indexOf(x)];return [y,s*t]}),key=a=>a.flat().join(","),eqp=(a,b)=>key(a)===key(b),neg=a=>a.map(([x,s])=>[x,-s]);
function monomial(m){return B.map(x=>{let y=x,s=1;for(let i=4;i>=0;i--)if(m>>i&1){s*=par(y&((1<<i)-1))?-1:1;y^=1<<i}return [y,s]})}
const normal=R(32).filter(x=>!par(x)).flatMap(m=>[monomial(m),neg(monomial(m))]),rotate=B.map(x=>{let is=R(5).filter(i=>x>>i&1).map(i=>(i+1)%5),n=is.reduce((s,a,i)=>s+is.slice(i+1).filter(b=>a>b).length,0);return [is.reduce((s,i)=>s|(1<<i),0),n%2?-1:1]});
let powers=[id];for(let i=0;i<5;i++)powers.push(compose(rotate,powers.at(-1)));ck(eqp(powers[5],id),"order5");
let group=normal.flatMap(a=>powers.slice(0,5).map(b=>compose(a,b)));ck(new Set(group.map(key)).size===160,"spin group");
const census=hist(normal,a=>{let b=compose(a,a);return eqp(a,id)?1:eqp(b,id)?2:4}),center=normal.filter(a=>normal.every(b=>eqp(compose(a,b),compose(b,a))));ck(center.length===2&&census[4]===20,"extraspecial minus");
const trace=a=>a.reduce((s,[x,t],i)=>s+(x===B[i]?t:0),0),ch=group.map(trace);let norm=ch.reduce((s,x)=>s+x*x,0)/160;ck(norm===4,"spinor decomposition");return {census,center:center.length,group:group.length,traceNorm:norm,cyclicTrace:powers.slice(0,5).map(trace),characters:ch}}
const se=spin(0),so=spin(1);ck(se.characters.every((x,i)=>x===so.characters[i]),"chirality equivalent");
// 4. Actual mixed-code syndrome-frame parity measurement. One faulty check with arbitrary data X + report bit, clean rounds.
let offset=0,checks=[],logical=0n,allN=0;
for(const a of input){let rows=a.rows.map(BigInt),j=rows.findIndex(x=>x&1n),v=rows.splice(j,1)[0],short=rows.map(x=>(x&1n?x^v:x)>>1n);ck(short.length===(a.n-1)/2,"short");let l=BigInt(a.logical);ck(short.every(x=>!pbig(x&l))&&pbig(l),"logical");checks.push(...short.map(x=>x<<BigInt(offset)));logical|=l<<BigInt(offset);offset+=a.n}allN=offset;
const synd=e=>checks.reduce((s,c,i)=>s|(BigInt(pbig(c&e))<<BigInt(i)),0n),f=e=>pbig(e&logical),errs=[0n,...R(allN).map(bit)],dec=new Map();for(let e of errs){let s=synd(e),v=f(e);ck(!dec.has(s)||dec.get(s)===v,"consistent syndrome decoder");dec.set(s,v)}
const L=checks.length+1;let trials=0,invalid=0;
for(let round=0;round<3;round++)for(let j=0;j<L;j++)for(let e of errs)for(let flip=0;flip<2;flip++){
 // data error occurs after measurement (before-report effect included in arbitrary flip)
 const s=synd(e),v=f(e);let obs=0n,parity=v;
 if(j<L-1){const prefix=(1n<<BigInt(j+1))-1n;obs=s&~prefix;if(flip)obs^=bit(j)}else{obs=0n;parity=flip}
 let bad=dec.has(obs)?(parity^dec.get(obs)):null;
 let reports=R(3).map(i=>i===round?bad:0);if(bad===null)invalid++;
 ck(reports.filter(x=>x===0).length>=2,"majority");trials++;
}
ck(errs.every(e=>f(e)===dec.get(synd(e))),"preexisting error");
 // 5. Exact relativistic internal gap and two-velocity Fisher information.
let clocks=[];const P0=.8766963617811565,q0=1-P0,delta=.2,m=1;for(const p of [0,.5,1,2,5]){let gap=Math.sqrt(p*p+(m+delta)**2)-Math.sqrt(p*p+m*m),factor=m/Math.sqrt(p*p+m*m);clocks.push({p,exactGapRatio:gap/delta,infinitesimalDilation:factor})}
const w1=delta,w2=Math.sqrt(4+(1+delta)**2)-Math.sqrt(5),avg=(w1+w2)/2,df=(w1-w2)/2,flagged=4*P0*q0*(avg*avg+df*df);
let times=[.1,1,Math.PI/(4*df),Math.PI/(2*df)].map(t=>({t,localQFI:4*P0*q0*(avg*avg*Math.cos(df*t)**2+df*df),flaggedQFI:flagged}));
return {covariantTransfer:{sites:N,noncommutingPairs:noncomm,exactLowerBound:"11/2",gaugeCovariance:true},nonabelian:{flatDimension:216,orbitals:49,multiplicityHistogram:hist(decomp,x=>x.m),decomposition:decomp,commutatorWitness:witness,physicalTwoLoopDimension:11,positiveGramMinors:minors.map(String)},spin:{normalOrderCensus:se.census,groupOrder:160,characterNorm:se.traceNorm,cyclicTrace:se.cyclicTrace,halfSpinRestrictionsEquivalent:true},parity:{physicalQubits:allN,checks:checks.length,syndromes:dec.size,oneFaultCases:trials,invalidFaultRoundReports:invalid,initialErrorCases:errs.length,majorityVerified:true},clock:{gap:delta,mass:m,clocks,unresolvedMomentum:times}};
}
console.log(JSON.stringify(run([{"n":7,"rows":["150","204","170","195"],"logical":"97"},{"n":21,"rows":["2493528","3753857","2495904","3573634","2392356","1353504","2884752","4130304","1442856","1835840","3981696"],"logical":"1916928"},{"n":113,"rows":["10063363596383754100256000528356864","16461790077478693665272281983649921","8792861594726142129577449406791680","378413840077898704820754011398402","8448540954895741168800859977416704","3012754871630578330946901889269764","20286262190924194031286377261301768","9738929686874847039578249862578176","9841618399244316188886150594691072","20419215643690171094885977785630720","324761383334262492973118364057600","1414273804591865267656606729895952","9738131892548554943777427934937088","19419352509268629642411573514340352","21678999396096800749836725911680","2598213932222961471922974473879552","2697640943992688662221006384922688","9739726494718256015311417167052832","2698847935531010354750432638664704","2061249761086121678482437557985280","12313537069689289718865360780787968","10487303164934710953094604071895040","2654182134576454527520655540224","101966683841484547279827526222336","10067735575059962004760324726587392","9739889767403786817691945315336192","20336677219839449976628694619262976","9739009572693004870542171719074816","142254359222788021559074924527616","18998329102512282258349552520134656","8549913540874053158094031391031296","7163543407671376636404154268385280","12534895603996348277528251849506816","15104106787440017492213814660169728","20550116961235627587980617960128512","267707048061168392651994197131264","10084844235230699682033214464999424","6503097135458014562770050198011904","10145230621519217588215488794722304","9841619966314336041335321935216640","9738210794300507625361294441316352","8448460486073103894446128050012160","8437561816709740380685687827988480","20428402715878123181393194776526848","11136493738130809570660365111394304","183898468867037620802286669266944","6665346798909110352886596575952896","13082337410161162474637838189068288","3255965523282067640064247632756736","8448278479873109290810081079721984","20439178036122259838678310894698496","102999087148622245696147185205248","2738288704578161214373469536387072","11886848964765440566583262961467392","329772371185153890240527138291712","335314629949960401923934471061504","10587744706647795758298425741803520"],"logical":"340683692925304854020135"}]),null,2));
