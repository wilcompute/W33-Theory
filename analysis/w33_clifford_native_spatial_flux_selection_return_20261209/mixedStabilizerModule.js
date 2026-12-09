function flagModule(){
const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,sort=a=>a.sort((x,y)=>x-y),assert=(x,m)=>{if(!x)throw Error(m||"assert")},N=40;
let pts=[...new Set(R(81).slice(1).map(i=>{let v=R(4).map(j=>Math.floor(i/3**j)%3),a=v.find(x=>x);return v.map(x=>mod(x*a)).join("")}))].map(x=>x.split("").map(Number)),index=new Map(pts.map((x,i)=>[x.join(""),i])),canon=v=>{v=v.map(mod);let a=v.find(x=>x);return index.get(v.map(x=>mod(x*a)).join(""))},gens=[([a,b,c,d])=>[a+c,b,c,d],([a,b,c,d])=>[a,b+d,c,d],([a,b,c,d])=>[a+d,b+c,c,d],([a,b,c,d])=>[a+b,b,c,d-c],([a,b,c,d])=>[c,d,-a,-b]].map(f=>pts.map(x=>canon(f(x)))),adj=pts.map((a,i)=>pts.map((b,j)=>i!==j&&mod(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])===0));
let group=[R(N)],seen=new Set([group[0].join(",")]);for(let i=0;i<group.length;i++)for(let g of gens){let h=group[i].map(j=>g[j]),k=h.join(",");if(!seen.has(k)){seen.add(k);group.push(h)}}assert(group.length===25920);
let lines=[...new Set(R(N).flatMap(i=>R(N).filter(j=>j>i&&adj[i][j]).map(j=>sort([i,j,...R(N).filter(k=>adj[i][k]&&adj[j][k])]).join(","))))].map(s=>s.split(",").map(Number)),flags=lines.flatMap((l,i)=>l.map(p=>[p,i])),li=new Map(lines.map((l,i)=>[l.join(","),i])),la=lines.map((l,i)=>lines.map((m,j)=>i!==j&&l.some(x=>m.includes(x)))),edges=R(N).flatMap(i=>R(N).filter(j=>j>i&&adj[i][j]).map(j=>[i,j])),H=group.filter(g=>[0,1].includes(g[0])&&[0,1].includes(g[1]));assert(H.length===108);
let eid=new Map(edges.map((e,i)=>[e.join(","),i])),ep=g=>edges.map(e=>eid.get(sort(e.map(i=>g[i])).join(","))),chars=(g,A)=>{let f=g.reduce((s,j,i)=>s+(j===i),0),t=g.reduce((s,j,i)=>s+ +A[i][j],0),r=(t+4*f-16)/6;return [f-1-r,r]},ch=g=>{let h=lines.map(l=>li.get(sort(l.map(i=>g[i])).join(","))),[p,a]=chars(g,adj),[l,b]=chars(h,la),f=flags.filter(([i,j])=>g[i]===i&&h[j]===j).length;assert(a===b);return [1,p,l,a,f-1-p-l-2*a]};
let dims=[1,15,15,24,81],mult=[1,1,1,2,1],E=edges.length,found=null;
let invol=group.filter(g=>g.some((x,i)=>x!==i)&&g.every((x,i)=>g[x]===i));
for(let t of [invol[0],invol.at(-1),gens[0],gens[3]]){let cls=new Map();for(let g of group){let inv=R(N);g.forEach((j,i)=>inv[j]=i);let a=R(N).map(i=>g[t[inv[i]]]);cls.set(a.join(","),a)}let size=cls.size,A=R(E).map(()=>new Int32Array(E));for(let g of cls.values())ep(g).forEach((j,i)=>A[j][i]++);if(!A.every((row,i)=>row.every((x,j)=>x===A[j][i])))continue;
let ch0=ch(t),lam=ch0.map((x,i)=>size*x/dims[i]),tr1=R(E).reduce((z,i)=>z+A[i][i],0),tr2=0,tr3=0;for(let i of R(E))for(let j of R(E))if(A[i][j]){tr2+=A[i][j]*A[j][i];for(let k of R(E))tr3+=A[i][j]*A[j][k]*A[k][i]}
let moments=[tr1,tr2,tr3].map((x,k)=>x-lam.reduce((z,l,i)=>z+mult[i]*dims[i]*l**(k+1),0)),mean=moments[0]/80,v=moments[1]/80-mean**2,mu3=moments[2]/80-3*mean*moments[1]/80+2*mean**3;if(v<1e-9)continue;let delta=mu3/v,lo=mean+(delta-Math.sqrt(delta*delta+4*v))/2,hi=mean+(delta+Math.sqrt(delta*delta+4*v))/2,dlo=80*(hi-mean)/(hi-lo),dhi=80-dlo;assert(Math.abs(dlo-Math.round(dlo))<1e-7);found={size,lam,moments,lo,hi,dlo:Math.round(dlo),dhi:Math.round(dhi),A};break}
assert(found);let {A,lam,lo,hi,dlo,dhi,...rest}=found;
let mask=lines.map(l=>l.reduce((s,i)=>s|1n<<BigInt(i),0n)),at=R(N).map(i=>R(N).filter(j=>lines[j].includes(i))),all=(1n<<40n)-1n,sp=[];
function rec(m=0n,s=[]){if(m===all){sp.push(sort(s.slice()));return}let i=R(N).find(i=>!(m>>BigInt(i)&1n));for(let j of at[i])if(!(m&mask[j]))rec(m|mask[j],s.concat(j))}rec();assert(sp.length===36);
let inter=sp.map(a=>sp.map(b=>a.filter(i=>b.includes(i)).length)),hist={};for(let x of inter[0])hist[x]=(hist[x]||0)+1;
let rows=inter.map((r,i)=>r.reduce((m,x,j)=>m|(BigInt(i!==j&&x===1)<<BigInt(j)),0n));
let ss=new Set();for(let i of R(36))for(let j=i+1;j<36;j++)if(inter[i][j]===4)ss.add(rows[i]^rows[j]);let sing=[...ss];assert(sing.length===27,"sing "+sing.length);
let vec=[0n,...rows,...sing],set=new Set(vec);assert(set.size===64);assert(vec.every(a=>vec.every(b=>set.has(a^b))));
let si=new Map(sp.map((s,i)=>[s.join(","),i])),sidx=new Map(sing.map((x,i)=>[x,i]));
function spAct(g){let p=lines.map(l=>li.get(sort(l.map(i=>g[i])).join(",")));return sp.map(s=>si.get(sort(s.map(i=>p[i])).join(",")))}
function singularAct(g){let p=spAct(g),x=sing[0],z=0n;for(let i of R(36))if(x>>BigInt(i)&1n)z|=1n<<BigInt(p[i]);return sidx.get(z)}
let trans=new Set(group.map(singularAct));assert(trans.size===27);let HH=group.filter(g=>singularAct(g)===0);assert(HH.length===960);
let Hn=HH.filter(g=>spAct(g)[4]===4);assert(Hn.length===60);let coset=new Map(),cr=[];for(let g of group){let k=g.join(",");if(coset.has(k))continue;let n=cr.length;cr.push(g);for(let h of Hn)coset.set(h.map(i=>g[i]).join(","),n)}assert(cr.length===432&&coset.size===25920);let base=g=>coset.get(g.join(",")),lg=g=>cr.map(h=>coset.get(h.map(i=>g[i]).join(","))),pairs=R(432).map(i=>[i]);
let fullch=g=>{let e=ep(g),ch0=ch(g),f=e.reduce((z,j,i)=>z+(i===j),0),z=e.reduce((z,j,i)=>z+A[i][j],0),c=f-ch0.reduce((z,x,i)=>z+x*mult[i],0),w=z-ch0.reduce((z,x,i)=>z+x*mult[i]*lam[i],0);return [...ch0,(hi*c-w)/(hi-lo),(w-lo*c)/(hi-lo)]};
let pairid=new Map(pairs.map((p,i)=>[p.join(","),i])),act=g=>{let p=lg(g);return pairs.map(a=>pairid.get(sort(a.map(i=>p[i])).join(',')))},M=pairs.length,reps=R(M).map(()=>null);
for(let g of group){let p=pairid.get(sort([base(g)]).join(","));if(!reps[p]){let a=act(g),iv=R(M);a.forEach((x,i)=>iv[x]=i);reps[p]=iv}if(reps.every(Boolean))break}assert(reps.every(Boolean));
let orbit=new Int16Array(M).fill(-1),os=[];for(let i of R(M))if(orbit[i]<0){let set=[...new Set(Hn.map(g=>pairid.get(sort(pairs[i].map(j=>lg(g)[j])).join(","))))];for(let j of set)orbit[j]=os.length;os.push(set)}assert(os.length>0);
let gp=new Map(group.map((g,i)=>[g.join(","),i])),ginv=group.map(g=>{let iv=R(N);g.forEach((x,i)=>iv[x]=i);return iv}),seenC=new Set(),classes=[],skews=[];
for(let a=0;a<group.length;a++)if(!seenC.has(a)){let t=group[a],ids=new Set();for(let i=0;i<group.length;i++){let g=group[i],iv=ginv[i],h=R(N).map(j=>g[t[iv[j]]]);ids.add(gp.get(h.join(",")))}for(let k of ids)seenC.add(k);let invt=gp.get(ginv[a].join(",")),self=ids.has(invt);if(!self){let row=new Int32Array(M);for(let k of ids){let g=group[k],gi=ginv[k];row[pairid.get(sort([base(g)]).join(','))]++;row[pairid.get(sort([base(gi)]).join(','))]--}skews.push({size:ids.size,row});continue}let first=new Int32Array(M);for(let k of ids){let g=group[k];first[pairid.get(sort([base(g)]).join(","))]++}classes.push({size:ids.size,first,ch:fullch(t)})}
let dd=[...dims,dlo,dhi],ms=[1,2,0,2,1,3,1],known=[2,11,4,15,31,29,11];
function eigen(A){let n=A.length;A=A.map(r=>r.slice());for(let sw=0;sw<70;sw++){let max=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let z=A[i][j];max=Math.max(max,Math.abs(z));if(Math.abs(z)<1e-9)continue;let t=.5*Math.atan2(2*z,A[j][j]-A[i][i]),c=Math.cos(t),s=Math.sin(t),x=A[i][i],y=A[j][j];for(let k=0;k<n;k++)if(k!==i&&k!==j){let a=A[k][i],b=A[k][j];A[k][i]=A[i][k]=c*a-s*b;A[k][j]=A[j][k]=s*a+c*b}A[i][i]=c*c*x-2*c*s*z+s*s*y;A[j][j]=s*s*x+2*c*s*z+c*c*y;A[i][j]=A[j][i]=0}if(max<1e-7)break}return R(n).map(i=>A[i][i]).sort((a,b)=>a-b)}
let best=null;for(let k=0;k<1;k++){let weights=[5,0,1,-5,-5,1,0,5,3,-6],row=R(M).map(i=>classes.reduce((s,c,j)=>s+weights[j]*c.first[i],0)),A=os.map(a=>os.map(b=>a.reduce((s,x)=>s+b.reduce((z,y)=>z+row[reps[x][y]],0),0)/Math.sqrt(a.length*b.length))),vals=eigen(A),ev=[];for(let x of vals){let z=ev.at(-1);if(z&&Math.abs(x-z.x)<1e-5)z.m++;else ev.push({x,m:1})}let lams=dd.map((d,i)=>classes.reduce((s,c,j)=>s+weights[j]*c.size*c.ch[i]/d,0)),remaining=ev;if(ev.every(e=>Math.abs(e.x-Math.round(e.x))<1e-5))best={weights,row,ev,lams,remaining}}
assert(best);let {weights,row,ev,lams,remaining}=best;let roots=ev.map(e=>Math.round(e.x)),Q=os.map(a=>os.map(b=>BigInt(b.reduce((z,y)=>z+row[reps[a[0]][y]],0)))),mul=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((s,x,k)=>s+x*b[k][j],0n))),I=os.map((a,i)=>os.map((b,j)=>BigInt(i===j))),shift=x=>Q.map((r,i)=>r.map((v,j)=>v-(i===j?BigInt(x):0n)));
let poly=I;for(let x of roots)poly=mul(poly,shift(x));assert(poly.every(r=>r.every(x=>x===0n)),"exact polynomial");
let allOrbits=new Set(),stabs=[];function comb(a=[],lo=0){if(a.length===6){let key=a.join(",");if(allOrbits.has(key))return;let stab=[];for(let g of group){let b=sort(a.map(i=>g[i])).join(",");allOrbits.add(b);if(b===key)stab.push(g)}stabs.push(stab);return}for(let i=lo;i<N;i++)if(a.every(j=>!adj[i][j]))comb(a.concat(i),i+1)}comb();assert(allOrbits.size===10080&&stabs.length===2);
let quotient=(a,b)=>{assert(a%b===0n,'nonintegral '+a+'/'+b);return Number(a/b)};let newBlocks=[];for(let e of remaining){let x=Math.round(e.x),P=I,den=1n;for(let y of roots)if(y!==x){P=mul(P,shift(y));den*=BigInt(x-y)}
// Q acts on orbit-constant column vectors. Projector column at point 0 equals P times delta_0, reconstructed by orbit.
let col=R(M).map(i=>P[orbit[i]][orbit[0]]),tr=BigInt(M)*col[0],dim=quotient(tr,den);
let invCounts=stabs.map(st=>{let num=0n;for(let g of st){let a=act(g);for(let i of R(M))num+=col[reps[i][a[i]]]}return quotient(num,den*BigInt(st.length))});
let knownDim=0,knownSum=0;for(let i of R(7))if(Math.abs(lams[i]-x)<1e-5){knownDim+=ms[i]*dd[i];knownSum+=ms[i]*known[i]}
let residualDim=dim,residualFixed=invCounts.reduce((s,x)=>s+x,0);assert(Number.isInteger(residualDim)&&Number.isInteger(residualFixed));let skewWitness=null;if(e.m===2){for(let z of skews){let S=os.map(a=>os.map(b=>BigInt(b.reduce((t,y)=>t+z.row[reps[a[0]][y]],0)))),SP=mul(S,P);if(SP.some(r=>r.some(v=>v!==0n))){let S2P=mul(S,SP),i=P.findIndex(r=>r.some(v=>v!==0n)),j=P[i].findIndex(v=>v!==0n),num=S2P[i][j],d=P[i][j];assert(S2P.every((r,a)=>r.every((v,b)=>v*d===num*P[a][b])));skewWitness={classSize:z.size,squareScalar:Number(num)/Number(d),pairDimensions:[residualDim/2,residualDim/2],pairMultiplicities:[residualFixed/2,residualFixed/2]};break}}}let exactComm=quotient(P.reduce((z,r,i)=>z+r[i],0n),den);assert(exactComm===e.m);newBlocks.push({root:x,commutant:exactComm,residualDim,residualFixed,orbitInvariantCounts:invCounts,skewWitness})}
return {classCount:classes.length,weights,roots,knownLambdas:lams,remaining:newBlocks,exactPolynomial:true,scope:"exact integral spectral projectors; complex conjugate or same-root irreps may remain grouped"}}











console.log(JSON.stringify(flagModule(),null,2));
