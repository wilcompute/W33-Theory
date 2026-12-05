const fs=require('fs');
function audit(w){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=x=>(x%3+3)%3,dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),assert=(x,m)=>{if(!x)throw Error(m)},unit=(n,i)=>R(n).map(j=>+(i===j)),add=(a,b,k=1)=>a.map((x,i)=>mod(x+k*b[i]));
 const lab=R(21).map(i=>[Math.floor(i/3),i%3]),t=[0,6,4],L=(m,d)=>(m+t[d])%7,ix=(m,d)=>3*((m%7+7)%7)+d,P=lab.map(([m,d])=>ix(m,(d+1)%3)),Q=lab.map(([m,d])=>ix(L(m,d)-t[(d+1)%3],(d+1)%3)),inv=p=>R(p.length).map(i=>p.indexOf(i)),Pi=inv(P),Qi=inv(Q),E=lab.map(([m,d])=>[m,7+L(m,d)]),stars=R(14).map(v=>R(21).filter(j=>E[j].includes(v)));
 let par=R(14),root=i=>{while(par[i]!==i)i=par[i];return i},tree=[],ch=[];
 E.forEach(([a,b],i)=>{let x=root(a),y=root(b);if(x===y)ch.push(i);else{tree.push(i);par[x]=y}});
 function gauge(x){let p=R(14).map(()=>null);p[0]=0;let todo=[0];for(let v of todo)for(let j of tree){let [a,b]=E[j];if(a===v&&p[b]===null){p[b]=mod(p[a]+x[j]);todo.push(b)}if(b===v&&p[a]===null){p[a]=mod(p[b]-x[j]);todo.push(a)}}return ch.map(j=>mod(x[j]-p[E[j][1]]+p[E[j][0]]))}
 const U=R(21).map(j=>gauge(unit(21,j))),N=24;
 function faces(bits){let p=P.map((x,i)=>(bits>>lab[i][0]&1)?Pi[i]:x),q=Q.map((x,i)=>(bits>>(7+L(...lab[i]))&1)?Qi[i]:x),c=q.map(x=>p[x]),seen=new Uint8Array(21),fs=[];for(let i=0;i<21;i++)if(!seen[i]){let z=R(21).map(()=>0),j=i;while(!seen[j]){seen[j]=1;z[j]++;z[q[j]]--;j=c[j]}fs.push(z)}return fs}
 function rref(A){A=A.map(r=>r.map(mod));let k=0,p=[];for(let j=0;j<8&&k<A.length;j++){let i=A.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[A[i],A[k]]=[A[k],A[i]];A[k]=A[k].map(x=>mod(x*A[k][j]));for(let i=0;i<A.length;i++)if(i!==k){let c=A[i][j];A[i]=A[i].map((x,j)=>mod(x-c*A[k][j]))}p.push(j);k++}return {rows:A.slice(0,k),p}}
 function kernel(A){let r=rref(A);return R(8).filter(i=>!r.p.includes(i)).map(j=>{let x=unit(8,j);for(let i=0;i<r.p.length;i++)x[r.p[i]]=mod(-r.rows[i][j]);return x})}
 const lift=x=>R(N).map(j=>ch.includes(j)?x[ch.indexOf(j)]:0);
 function gates(a,b,tag){
 let v=tag%14,s=stars[v],opt=Math.floor(tag/14),A=faces(a),B=faces(b),gs=[];
 const push=(c,t,k)=>{if(mod(k))gs.push([c,t,mod(k)])};
 if(A.length!==B.length){
  let rev=A.length<B.length;if(rev)[A,B]=[B,A];
  let lost=A.filter(f=>s.some(j=>f[j])),j=s[0],k=s[1],d=mod(lost[0][j]*lost[1][k]-lost[0][k]*lost[1][j]);assert(d,"minor");
  let M=[[lost[1][k],-lost[0][k]],[-lost[1][j],lost[0][j]]].map(row=>row.map(x=>mod(d*x)));
  for(let i=0;i<2;i++)for(let h=0;h<2;h++)push(21+h,s[i],M[i][h]);
  for(let h=0;h<2;h++)for(let i=0;i<21;i++)push(i,21+h,-lost[h][i]);
  if(rev)gs=gs.reverse().map(([c,t,k])=>[c,t,mod(-k)]);
 }else{
  let rev=a>b;if(rev)[A,B]=[B,A];
  let f=A.find(f=>s.some(j=>f[j])),g=B.find(f=>s.some(j=>f[j])),basis=kernel(A.map(f=>ch.map(j=>f[j]))),seen=new Set(),options=[];
  for(let i of [0,1,2])for(let j of [0,1,2]){if(!i&&!j)continue;let up=add(unit(21,s[0]).map(x=>mod(i*x)),unit(21,s[1]),j),u=gauge(up),aa=mod(dot(f,up)),bb=mod(dot(g,up));if(!aa||!bb)continue;let row=f.map((x,k)=>mod(aa*x-bb*g[k])),h=ch.map(k=>row[k]);let key=basis.map(x=>add(x,u,dot(h,x)).join("")).join(",");if(seen.has(key))continue;seen.add(key);options.push({up,row})}
  let {up,row}=options[opt];if(rev)row=row.map(x=>mod(-x));assert(mod(dot(up,row))===0,"orthogonal");
  for(let i=0;i<21;i++)push(i,23,row[i]);for(let i=0;i<21;i++)push(23,i,up[i]);for(let i=20;i>=0;i--)push(i,23,-row[i]);
 }
 return gs
 }
 function apply(x,z,g){let [a,b,c]=g;x[b]=mod(x[b]+c*x[a]);z[a]=mod(z[a]-c*z[b])}
 const errs=R(9).slice(1).map(k=>[k%3,Math.floor(k/3)]);
 let stages=[];
 for(let n=0;n<w.loop.length;n++){
 let A=w.exact_stage_checks[n],B=w.exact_stage_checks[n+1],gs=gates(A.mask,B.mask,w.loop[n]),bx=B.active_basis,ax=A.active_basis;
 for(let i=0;i<2;i++){let x=lift(ax[i]),z=R(N).map(()=>0);for(let g of gs)apply(x,z,g);assert(gauge(x).join("")===bx[i].join("")&&x.slice(21).every(v=>!v),"active map "+n)}
 const zrows=[...faces(B.mask),...B.guards.map(g=>R(21).map(i=>g.edges.find(([j])=>j===i)?.[1]||0))],seen=new Map();let events=0,conflict=0,undetected=0,first=null,byType={};
 function signature(x,z){const gx=gauge(x),xSyn=zrows.map(f=>mod(dot(f,x))).concat(x.slice(21)),zSyn=stars.map(s=>mod(s.reduce((v,j)=>v+z[j],0))),logical= gx.join("")+"|"+bx.map(v=>mod(dot(z,lift(v)))).join("");return [xSyn.concat(zSyn).join(""),logical]}
 function inject(after,terms,type){
  let x=R(N).map(()=>0),z=x.slice();for(let [j,a,b] of terms){x[j]=a;z[j]=b}for(let g of gs.slice(after))apply(x,z,g);
  let [syn,log]=signature(x,z);events++;let old=seen.get(syn);if(old&&old.log!==log){conflict++;byType[type]=(byType[type]||0)+1;if(!first)first={syndrome:syn,first:old,second:{log,after,terms,type}}}
  else if(!old)seen.set(syn,{log,after,terms,type});
  if(syn.split("").every(x=>x==="0")&&log!=="00000000|00")undetected++;
 }
 inject(gs.length,[],"none");
 for(let j=0;j<N;j++)for(let [a,b] of errs)inject(0,[[j,a,b]],"input");
 for(let k=0;k<gs.length;k++){let [a,b]=gs[k];for(let e=1;e<81;e++){let u=e%9,v=Math.floor(e/9);inject(k+1,[[a,u%3,Math.floor(u/3)],[b,v%3,Math.floor(v/3)]],"gate")}
 // single-qudit idle after each gate (including active wires; intentionally redundant)
 for(let j=0;j<N;j++)for(let [a,b] of errs)inject(k+1,[[j,a,b]],"idle");
 }
 stages.push({step:n+1,tag:w.loop[n],source:A.mask,target:B.mask,gates:gs,events,syndromes:seen.size,conflict,undetected,byType,first})
 }
 return {physical_wires:N,steps:stages,total_gates:stages.reduce((s,x)=>s+x.gates.length,0),total_events:stages.reduce((s,x)=>s+x.events,0),total_conflicts:stages.reduce((s,x)=>s+x.conflict,0),total_undetected:stages.reduce((s,x)=>s+x.undetected,0),scope:"Ideal full endpoint syndrome, Pauli input/idle/two-wire gate faults, direct unflagged SUM compilation. Per-step single fault model; no syndrome extraction faults or protection during primitive syndrome read. Counts depend on enumeration and collision representative, not failure probabilities."};
}
console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(0,'utf8')).thresholds[0].SUM),null,2));
