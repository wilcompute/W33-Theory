function duality(){
 const ok=(x,s)=>{if(!x)throw Error(s)},ps=[];function perm(a,i){if(i===4){ps.push(a.slice());return}for(let j=i;j<4;j++){[a[i],a[j]]=[a[j],a[i]];perm(a,i+1);[a[i],a[j]]=[a[j],a[i]]}}perm([0,1,2,3],0);
 const ix=new Map(ps.map((p,i)=>[p.join(),i])),mul=ps.map(p=>ps.map(q=>ix.get(p.map((_,i)=>p[q[i]]).join()))),id=ix.get("0,1,2,3"),inv=ps.map((_,i)=>mul[i].indexOf(id)),pop=x=>{let n=0;while(x){x&=x-1;n++}return n},raw=(p,x)=>ps[p].reduce((s,j,i)=>s|((x>>i&1)<<j),0),canon=x=>Math.min(x,x^15),dot=(x,y)=>pop(x&y)%2;
 let pairs=[];for(let p=0;p<24;p++)for(let q=0;q<24;q++)if(mul[p][q]===mul[q][p])pairs.push([p,q]);
 function build(isDual){let V=Array.from({length:16},(_,i)=>i).filter(x=>isDual?pop(x)%2===0:x<8),act=(p,x)=>isDual?raw(p,x):canon(raw(p,x)),D=(p,x)=>x^act(p,x),fib=new Map(),states=[];for(let [p,q] of pairs){let F=new Map(),reps=[];for(let a of V)for(let b of V)if(D(q,a)===D(p,b)){let k=16*a+b;if(F.has(k))continue;let s=states.length;states.push({p,q,a,b});reps.push(s);for(let x of V)F.set(16*(a^D(p,x))+(b^D(q,x)),s)}fib.set(24*p+q,{F,reps})}
 const locate=(p,q,a,b)=>fib.get(24*p+q).F.get(16*a+b),orb=[],labels=Array(states.length).fill(-1);for(let i=0;i<states.length;i++)if(labels[i]<0){let {p,q,a,b}=states[i],O=[...new Set(ps.map((_,r)=>locate(mul[mul[r][p]][inv[r]],mul[mul[r][q]][inv[r]],act(r,a),act(r,b))))];for(let j of O)labels[j]=orb.length;orb.push(O)}
 const S=orb.map(O=>{let {p,q,a,b}=states[O[0]];return labels[locate(q,inv[p],b,act(inv[p],a))]}),T=orb.map(O=>{let {p,q,a,b}=states[O[0]];return labels[locate(p,mul[p][q],a,a^act(p,b))]});
 return {V,act,fib,states,orb,labels,S,T}}
 let A=build(false),B=build(true),n=A.orb.length;ok(n===146&&B.orb.length===n,"rank");let F=Array.from({length:n},()=>Array(n).fill(0)),fiberHist={},checks=0;
 for(let [p,q] of pairs){let ar=A.fib.get(24*p+q).reps,br=B.fib.get(24*p+q).reps,h=ar.length;ok(h===br.length,"fiber sizes");fiberHist[h]=(fiberHist[h]||0)+1;
 let W=ar.map(i=>br.map(j=>{let {a,b}=A.states[i],{a:c,b:d}=B.states[j];return (-1)**(dot(a,B.act(p,d))^dot(b,B.act(q,c)))}));
 for(let i=0;i<h;i++)for(let j=0;j<h;j++){ok(W[i].reduce((s,x,k)=>s+x*W[j][k],0)===(i===j?h:0),"fiber Fourier orthogonal");checks++}
 for(let i=0;i<h;i++)for(let j=0;j<h;j++){let x=A.labels[ar[i]],y=B.labels[br[j]];F[y][x]+=W[i][j]/Math.sqrt(h*A.orb[x].length*B.orb[y].length)}}
 let orth=0,s=0,t=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++){orth=Math.max(orth,Math.abs(F.reduce((v,r)=>v+r[i]*r[j],0)-(i===j?1:0)));s=Math.max(s,Math.abs(F[B.S[i]][A.S[j]]-F[i][j]));t=Math.max(t,Math.abs(F[B.T[i]][A.T[j]]-F[i][j]))}
 ok(Math.max(orth,s,t)<1e-12,"modular intertwiner");function cycles(a){let seen=new Set(),hist={};for(let i=0;i<a.length;i++)if(!seen.has(i)){let j=i,k=0;while(!seen.has(j)){seen.add(j);j=a[j];k++}hist[k]=(hist[k]||0)+1}return hist}
 return {rank:n,commutingQuotientPairs:pairs.length,cohomologyFiberHistogram:fiberHist,states:[A.states.length,B.states.length],fiberOrthogonalityChecks:checks,orthogonalityResidual:orth,SResidual:s,TResidual:t,S_cycles:[cycles(A.S),cycles(B.S)],T_cycles:[cycles(A.T),cycles(B.T)],S_permutations:[A.S,B.S],T_permutations:[A.T,B.T],intertwiner:F};
}
console.log(JSON.stringify(duality(),null,2));
