// H27 coherent syndrome feedback, phase error census and shared-source faults.
const result=(()=>{

const as=(p,m)=>{if(!p)throw Error(m)},m=x=>((x%3)+3)%3,dot=(a,b)=>m(a.reduce((s,x,i)=>s+x*b[i],0)),dig=(i,n)=>Array.from({length:n},()=>{let v=i%3;i=Math.floor(i/3);return v}),idx=a=>a.reduceRight((s,x)=>3*s+x,0),vsum=(a,b)=>a.map((x,i)=>m(x+b[i])),vscale=(a,k)=>a.map(x=>m(x*k)),z=Array(9).fill(0),X=[0,1,2].map(i=>z.map((_,j)=>+(Math.floor(j/3)===i)));X.push([0,1,2,0,1,2,0,1,2]); // replace final row by outer stabilizer lifted (same inner LX)
const LX=[0,1,2].flatMap(a=>[0,1,2].map(b=>m(a*b))),LZ=[2,1,0].flatMap(a=>[2,1,0].map(b=>m(a*b))),active=[0,1,3,4],w=[1,-1,-1,1],sy=e=>X.map(r=>dot(e,r)).join(""),pauli=(i,a)=>z.map((_,j)=>i===j?a:0);
as(dot(LX,LZ)===1&&X.every(x=>dot(x,LZ)===0),"logical coordinates");
const A=Array.from({length:81},(_,i)=>dig(i,4).reduce((s,a,j)=>vsum(s,vscale(X[j],a)),z)),words=Array.from({length:3},(_,a)=>A.map(v=>vsum(v,vscale(LX,a))));
as(new Set(A.map(idx)).size===81,"X rank");
let sumChecks=0,phaseChecks=0;
for(let a=0;a<3;a++)for(const x of words[a])for(const b of A){const y=vsum(x,b);as(words[a].some(v=>idx(v)===idx(y)),"Steane data unchanged");sumChecks++;}
const E=[];for(let i=0;i<81;i++){const e=dig(i,4).reduce((v,x,j)=>vsum(v,pauli(active[j],x)),z);E.push({e,loc:dig(i,4),s:sy(e),l:dot(e,LX),wt:e.filter(Boolean).length})}
let groups=new Map;for(let t of E){let g=groups.get(t.s)||[];g.push(t);groups.set(t.s,g)}as(groups.size===27&&[...groups.values()].every(g=>g.length===3&&new Set(g.map(t=>t.l)).size===3),"81 active Pauli terms");
for(const t of E)for(const b of A){const alpha=dig(A.indexOf(b),4);as(dot(t.e,b)===dot(alpha,t.s.split("").map(Number)),"ancilla Fourier phase");phaseChecks++;}
const rank=A=>{A=A.map(a=>a.slice());let r=0;for(let j=0;j<9&&r<A.length;j++){let i=r;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[i],A[r]]=[A[r],A[i]];A[r]=vscale(A[r],A[r][j]);for(let i=0;i<A.length;i++)if(i!==r&&A[i][j])A[i]=vsum(A[i],vscale(A[r],-A[i][j]));r++}return r};
let B=X.map(a=>a.slice());for(let j=0;j<9;j++){let e=pauli(j,1);if(rank([...B,e])>B.length)B.push(e)}as(B.length===9,"basis extended");
let C=B.map(a=>a.slice()),ops=[];for(let j=0;j<9;j++){let i=j;while(!C[i][j])i++;if(i!==j){[C[i],C[j]]=[C[j],C[i]];ops.push(["swap",i,j])}if(C[j][j]===2){C[j]=vscale(C[j],2);ops.push(["neg",j])}for(let i=0;i<9;i++)if(i!==j&&C[i][j]){let k=m(-C[i][j]);C[i]=vsum(C[i],vscale(C[j],k));ops.push(["add",j,i,k])}}as(C.every((a,i)=>a.every((x,j)=>x===+(i===j))),"Gaussian basis");
let decodeChecks=0;for(let i=0;i<3**9;i++){let v=dig(i,9),out=v.slice();for(const op of ops.slice().reverse()){let [kind,p,q,k]=op;if(kind==="add")out[p]=m(out[p]+k*out[q]);else if(kind==="swap")[out[p],out[q]]=[out[q],out[p]];else out[p]=m(2*out[p])}let replay=out.reduce((s,a,j)=>vsum(s,vscale(B[j],a)),z);as(idx(replay)===i,"actual decoder gate sequence");decodeChecks++}let allSingles=new Map;for(let i=0;i<9;i++)for(let a=1;a<3;a++){let e=pauli(i,a),s=sy(e);as(!allSingles.has(s)&&s!=="0000","unique single syndromes");allSingles.set(s,{e,l:dot(e,LX)})}
const reps=[...groups.values()].map(g=>g.slice().sort((a,b)=>a.wt-b.wt||idx(a.e)-idx(b.e))[0]),repmap=new Map(reps.map(r=>[r.s,r])),singleSyndromes=reps.filter(r=>r.wt<=1);as(singleSyndromes.length===9,"active single syndromes");
let dist={};for(const g of groups.values()){const k=g.map(t=>t.wt).sort().join(",");dist[k]=(dist[k]||0)+1}
let pSingle=0;for(let i=0;i<9;i++)for(let a=1;a<3;a++)for(let h=0;h<3;h++){let e=pauli(i,a),r=allSingles.get(sy(e));as(dot(vsum(e,vscale(r.e,-1)),LX)===0,"phase correction");pSingle++;}
const add=([a,b],[c,d])=>[a+c,b+d],mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c],sc=([a,b],s)=>[a*s,b*s],cj=([a,b])=>[a,-b],ab=([a,b])=>a*a+b*b,ph=t=>[Math.cos(t),Math.sin(t)],om=t=>ph(2*Math.PI*m(t)/3);
function calc(eps){let cs=w.map(wi=>Array.from({length:3},(_,t)=>[0,1,2].reduce((s,a)=>add(s,sc(ph(eps*wi*a-2*Math.PI*t*a/3),1/3)),[0,0]))),K=[];
for(const g of groups.values()){const r=repmap.get(g[0].s);let a=Array.from({length:3},()=>[0,0]);for(const e of g){let c=e.loc.reduce((s,t,i)=>mul(s,cs[i][t]),[1,0]);for(let j=0;j<3;j++)a[j]=add(a[j],mul(c,om((e.l-r.l)*j)))}K.push({s:r.s,wt:r.wt,a})}
let p=K.reduce((s,k)=>s+k.a.reduce((q,z)=>q+ab(z),0)/3,0);as(Math.abs(p-1)<1e-12,"trace preserved");
const F=K.reduce((s,k)=>s+ab(k.a.reduce(add,[0,0]))/9,0);
const Fopt=K.reduce((s,k)=>s+(k.a.reduce((q,z)=>q+Math.sqrt(ab(z)),0))**2/9,0);
const Fpauli=K.reduce((s,k)=>s+Math.max(...[0,1,2].map(b=>ab(k.a.reduce((q,z,j)=>add(q,mul(z,om(-b*j))),[0,0]))/9)),0);
const good=K.filter(k=>k.wt<=1),pg=good.reduce((s,k)=>s+k.a.reduce((q,z)=>q+ab(z),0)/3,0),Fg=good.reduce((s,k)=>s+ab(k.a.reduce(add,[0,0]))/9,0)/pg,Fgopt=good.reduce((s,k)=>s+(k.a.reduce((q,z)=>q+Math.sqrt(ab(z)),0))**2/9,0)/pg;
const bestExactProb=K.filter(k=>Math.max(...k.a.map(ab))-Math.min(...k.a.map(ab))<1e-10).reduce((s,k)=>s+k.a.reduce((q,z)=>q+ab(z),0)/3,0);
// coherent syndrome sign measurement: ideal corrected syndrome vector at derivative at zero.
// gauge all reps, known sign vector derived from Pauli expansion.
return {eps,F,Fopt,Fpauli,postAcceptance:pg,postF:Fg,postFopt:Fgopt,bestExactProb,codeOnlyP:K.find(k=>k.s==="0000").a.reduce((s,z)=>s+ab(z),0)/3,syndromeProb:K.map(k=>k.a.reduce((s,z)=>s+ab(z),0)/3),K};
}

const v=8/3,sv=Math.sqrt(v),c=[1,2].map(t=>[0,1,2].reduce((s,a)=>add(s,sc(om(-t*a),a/3)),[0,0])),W=new Map;
for(let i=0;i<4;i++)for(let t=1;t<3;t++)W.set(sy(pauli(active[i],t)),sc(c[t-1],w[i]/sv));
as(Math.abs([...W.values()].reduce((s,a)=>s+ab(a),0)-1)<1e-14,"normalized syndrome W");
function feedback(e){let K=calc(e).K,map=new Map(K.map(k=>[k.s,k.a])),A=map.get("0000");
let b=[0,1,2].map(j=>[...W].reduce((s,[sy,v])=>add(s,mul(cj(v),map.get(sy)[j])),[0,0]));
let Y=2*A.reduce((s,a,j)=>s+mul(cj(a),b[j])[1],0)/3;
let p0=(123+112*Math.cos(3*e)+8*Math.cos(6*e))/243,formula=16*Math.sin(3*e)*(7+2*Math.cos(3*e))/(81*sv);
as(Math.abs(Y-formula)<1e-12&&Math.abs(p0-calc(e).codeOnlyP)<1e-12,"feedback curve");
let next=e-Y/(2*sv);as(Math.abs(e)>=Math.PI/3||Math.abs(next)<=Math.abs(e)+1e-14,"monotone within basin");
return {e,Y,next,p0,cubicRatio:e!==0?next/e**3:2.5,varianceBound:1/(4*v)}}

// Explicit syndrome Y readout: ternary index map from 0 and eight single-actuator syndromes
// to a flag plus three binary digits; all other 72 labels map to complement.
// |B> amplitudes have equal modulus, so a diagonal phase makes them uniform.
let targets=new Map([["0000","0000"]]),i=0;for(const [s,a] of W)targets.set(s,"1"+(i++).toString(2).padStart(3,"0")); 

const allLabels=Array.from({length:81},(_,i)=>dig(i,4).join("")),values=new Set(targets.values());for(const s of [...targets.keys()])if(!values.has(s)){let t=s;while(targets.has(t))t=targets.get(t);targets.set(t,s)}
for(const s of allLabels)if(!targets.has(s))targets.set(s,s);as(new Set(targets.values()).size===81,"readout permutation");
let normalized=new Map;for(const [s,a] of W){as(Math.abs(ab(a)-1/8)<1e-14,"uniform signed syndrome amplitude");normalized.set(targets.get(s),[Math.sqrt(ab(a)),0])}
// Controlled Hadamard within digits 1-3 when flag digit=1; apply only to 0,1 levels.
for(let d=1;d<=3;d++){let u=new Map;for(const [s,a] of normalized){let b=s.split("");as(b[0]==="1"&&(b[d]==="0"||b[d]==="1"),"binary block");let t=Number(b[d]);for(let j=0;j<2;j++){b[d]=String(j);let q=b.join("");u.set(q,add(u.get(q)||[0,0],sc(a,((t&&j)?-1:1)/Math.sqrt(2))))}}normalized=u}
as(Math.abs(ab(normalized.get("1000"))-1)<1e-14&&[...normalized].every(([s,a])=>s==="1000"||ab(a)<1e-14),"explicit syndrome preparation inverse");
// count arbitrary transpositions needed for permutation; each can decompose through qutrit basis
// controlled swaps along a Hamming path, exact basis permutation; no local-depth or FT claims.
let seen=new Set,permCycles=[],transpositions=0;for(const s of allLabels)if(!seen.has(s)){let t=s,n=0;do{seen.add(t);n++;t=targets.get(t)}while(t!==s);permCycles.push(n);transpositions+=n-1}
const syndromeReadout={targets:[...targets.entries()].slice(0,9),permutationChecks:81,transpositions,cycles:permCycles,controlledBinaryHadamards:3,conditionalMeasurement:"Pauli Y on first trit within 0,1 when other three are zero",residual:Math.max(...[...normalized].map(([s,a])=>s==="1000"?Math.abs(ab(a)-1):ab(a)))};
let feedbackGrid=[];for(let i=0;i<=1000;i++){let e=-Math.PI/3+2*Math.PI/3*i/1000,k=feedback(e);if(i%100===0)feedbackGrid.push(k)}
let trajectories=[];for(let e0 of [.1,.3,.8,1.04,-.9]){let e=e0,vals=[e];for(let i=0;i<15;i++){e=feedback(e).next;vals.push(e);if(Math.abs(e)<1e-12)break}trajectories.push({e0,vals})}
// Persistent source fault: any full permutation of the four actuator interactions, and either ternary jump.
// For each fault boundary, conditional on correct lower digits the added physical phase is a signed Z,
// with support a suffix of the actuator schedule.
function perms(a){return a.length?a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p])):[[]]}
let faultByPosition=Array.from({length:5},()=>({correct:0,wrong:0,reject:0}));
for(const p of perms([0,1,2,3]))for(let jump=1;jump<=2;jump++)for(let pos=0;pos<=4;pos++){let e=p.slice(pos).reduce((z,i)=>vsum(z,pauli(active[i],m(w[i]*jump))),z),s=sy(e),r=allSingles.get(s);
if(s==="0000")r={l:0};if(!r)faultByPosition[pos].reject++;else if(m(dot(e,LX)-r.l))faultByPosition[pos].wrong++;else faultByPosition[pos].correct++}
as(faultByPosition[0].wrong===48&&faultByPosition[1].wrong===48&&faultByPosition[2].reject===48&&faultByPosition[3].correct===48&&faultByPosition[4].correct===48,"shared source boundary behavior");
let equalityChecks=0,majorityChecks=0;for(let label=0;label<3;label++)for(let i=0;i<2;i++)for(let bad=-1;bad<3;bad++){let x=[label,label];x[i]=bad;as(x[0]!==x[1]||x[0]===label,"two independent source equality");equalityChecks++}
for(let label=0;label<3;label++)for(let i=0;i<3;i++)for(let bad=-1;bad<3;bad++){let x=[label,label,label];x[i]=bad;as(x.filter(v=>v===label).length>=2,"three independent source majority");majorityChecks++}

let seed=0x1234abcd;function rand(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}
function exactYdist(e){let p0=(123+112*Math.cos(3*e)+8*Math.cos(6*e))/243,Y=16*Math.sin(3*e)*(7+2*Math.cos(3*e))/(81*sv),hist=[[-3,12,0,57,3,12],[-2,30,1,48,4,3],[-4,3,-1,48,2,30]];let B=hist.map(row=>{let s=[0,0];for(let i=0;i<row.length;i+=2)s=add(s,sc(ph(e*row[i]),row[i+1]*row[i]/(81*sv)));return s}),pB=B.reduce((s,x)=>s+ab(x),0)/3;
let plus=(p0+pB+Y)/2,minus=(p0+pB-Y)/2;as(plus>=-1e-12&&minus>=-1e-12&&plus+minus<=1+1e-12,"syndrome outcome probability");return [Math.max(0,plus),Math.max(0,minus)]}
let simulations=[];for(let initial of [.3,.8])for(let spec of [[128,128,128,128,128,128,128,128],[128,128,256,512,1024,2048,4096,8192]]){let R=500,paths=Array.from({length:R},()=>initial),rms=[];for(let N of spec){for(let i=0;i<R;i++){let [p,m]=exactYdist(paths[i]),sum=0;for(let j=0;j<N;j++){let u=rand();if(u<p)sum++;else if(u<p+m)sum--;}paths[i]-=sum/N/(2*sv)}rms.push(Math.sqrt(paths.reduce((s,x)=>s+x*x,0)/R))}simulations.push({initial,spec,shotsPerTrajectory:spec.reduce((s,x)=>s+x,0),rms,finalMean:paths.reduce((s,x)=>s+x,0)/R,fracWithin01:paths.filter(x=>Math.abs(x)<.01).length/R,escaped:paths.filter(x=>Math.abs(x)>Math.PI/3).length})}
const rows=[.001,.003,.01,.03,.1,.2,1/3,.5,1].map(e=>{let k=calc(e);delete k.K;delete k.syndromeProb;return k});
let asympt=[];for(let e of [.01,.02,.04,.08]){let k=calc(e);asympt.push({eps:e,detFailure:(1-k.F)/e**4,detOptFailure:(1-k.Fopt)/e**4,postReject:(1-k.postAcceptance)/e**4,postFailure:(1-k.postF)/e**6,postOptFailure:(1-k.postFopt)/e**6})}
return {syndromeReadout,simulations,decodeChecks,sumChecks,phaseChecks,feedbackGrid,trajectories,faultByPosition,equalityChecks,majorityChecks,syndromeTriples:groups.size,syndromeWeightClasses:dist,ancillaDecode:{operations:ops,counts:Object.fromEntries(["add","neg","swap"].map(k=>[k,ops.filter(o=>o[0]===k).length]))},allSingleSyndromes:allSingles.size,pSingle,rows,asympt};

})();
console.log(JSON.stringify(result,null,2));
