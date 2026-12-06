function recoupling(){
 const ok=(x,s)=>{if(!x)throw Error(s)},ps=[];function perm(a,i){if(i===4){ps.push(a.slice());return}for(let j=i;j<4;j++){[a[i],a[j]]=[a[j],a[i]];perm(a,i+1);[a[i],a[j]]=[a[j],a[i]]}}perm([0,1,2,3],0);
 const ix=new Map(ps.map((p,i)=>[p.join(),i])),id=ix.get("0,1,2,3"),pm=ps.map(p=>ps.map(q=>ix.get(p.map((_,i)=>p[q[i]]).join()))),inv=ps.map((_,i)=>pm[i].indexOf(id)),act=(p,x)=>{let y=ps[p].reduce((s,j,i)=>s|((x>>i&1)<<j),0);return Math.min(y,y^15)},gen=["1,0,2,3","0,2,1,3","0,1,3,2"].map(s=>ix.get(s)),z=Array(24).fill(-1),Q=[id];z[id]=0;for(let p of Q)for(let j=0;j<3;j++){let r=pm[p][gen[j]],v=z[p]^act(p,[4,1,1][j]);if(z[r]<0){z[r]=v;Q.push(r)}else ok(z[r]===v,"cocycle")}
 const C=ps.flatMap((_,i)=>z[i]===0?[i]:[]),V=Array.from({length:8},(_,i)=>i),cycles=p=>{let s=new Set([0,1,2,3]),r=[];while(s.size){let i=s.values().next().value,j=i,k=0;do{s.delete(j);j=ps[p][j];k++}while(j!==i);r.push(k)}return r.sort().join("")},table={"1111":[1,1,2,3,3],"112":[1,-1,0,1,-1],"22":[1,1,2,-1,-1],"13":[1,1,-1,0,0],"4":[1,-1,0,-1,1]},orbits=[],lab=Array(64).fill(-1);
 for(let i=0;i<64;i++)if(lab[i]<0){let O=[...new Set(C.map(p=>8*act(p,i>>3)+act(p,i&7)))];for(let j of O)lab[j]=orbits.length;orbits.push(O)}ok(orbits.length===24,"invariant");
 const inner=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),J=Array.from({length:24},(_,i)=>i),reps=[0,1,3],channels=[];
 for(let r of reps){let K=J.filter(p=>act(p,r)===r),ch=[];
 if(K.length===24)for(let j=0;j<5;j++)ch.push({d:table["1111"][j],chi:p=>table[cycles(p)][j]});
 else if(K.length===6){ch=[{d:1,chi:p=>1},{d:1,chi:p=>cycles(p)==="112"?-1:1},{d:2,chi:p=>p===id?2:cycles(p)==="13"?-1:0}]}
 else if(K.length===8){let chars=[];for(let m=0;m<256;m++){let h=K.map((_,i)=>(m>>i&1)?-1:1);if(K.every((p,i)=>K.every((q,j)=>h[K.indexOf(pm[p][q])]===h[i]*h[j])))chars.push(h)}ok(chars.length===4,"D8 chars");ch=chars.map(h=>({d:1,chi:p=>h[K.indexOf(p)]}));ch.push({d:2,chi:p=>(8*+(p===id)-chars.reduce((s,h)=>s+h[K.indexOf(p)],0))/2})}
 for(let j=0;j<ch.length;j++){let {d,chi}=ch[j],P=Array.from({length:24},()=>Array(24).fill(0));
 // P restricted to normalized C3 orbit basis. Left channel acts on y at fixed x.
 for(let k=0;k<24;k++)for(let state of orbits[k]){let x=state&7,y=state>>3,t=J.find(p=>act(p,r)===x);if(t===undefined)continue;for(let h of K){let p=pm[pm[t][h]][inv[t]],w=8*(act(p,y)^z[p])+x,o=lab[w];P[o][k]+=d*chi(h)/(K.length*Math.sqrt(orbits[k].length*orbits[o].length))}}
 let basis=[];for(let k=0;k<24;k++){let v=P.map(a=>a[k]);for(let b of basis){let c=inner(v,b);v=v.map((x,i)=>x-c*b[i])}let n=Math.sqrt(inner(v,v));if(n>1e-8)basis.push(v.map(x=>x/n))}
 let trace=P.reduce((s,a,i)=>s+a[i],0),err=0;for(let i=0;i<24;i++)for(let k=0;k<24;k++){err=Math.max(err,Math.abs(P[i][k]-P[k][i]),Math.abs(inner(P[i],P.map(a=>a[k]))-P[i][k]))}ok(err<1e-10&&Math.abs(trace-basis.length)<1e-10,"projector");channels.push({r,stabilizer:K.length,irrep:j,d,rank:basis.length,basis,projectorResidual:err})}}
 let B=channels.flatMap(x=>x.basis);ok(B.length===24,"complete");let swap=orbits.map(O=>lab[8*(O[0]&7)+(O[0]>>3)]),R=B.map(v=>swap.map(i=>v[i])),F=B.map(v=>R.map(w=>inner(v,w)));let err=0,orth=0;for(let i=0;i<24;i++)for(let j=0;j<24;j++){err=Math.max(err,Math.abs(inner(F[i],F[j])-+(i===j)),Math.abs(F[i][j]-F[j][i]));orth=Math.max(orth,Math.abs(inner(B[i],B[j])-+(i===j)))}ok(err<1e-10&&orth<1e-10,"F");return {channels:channels.map(({basis,...x})=>x),orbits,leftBasis:B,swap,F,orthogonalityResidual:err,basisResidual:orth,vacuumOverlap:F[0][0]};
}
console.log(JSON.stringify(recoupling(),null,2));
