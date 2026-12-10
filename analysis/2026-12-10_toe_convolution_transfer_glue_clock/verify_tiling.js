"use strict";
function verify(selected){
 const ck=(x,m)=>{if(!x)throw Error(m)}, R=n=>Array.from({length:n},(_,i)=>i), mod=x=>(x%3+3)%3, sp=(x,y)=>mod(x[0]*y[2]-x[2]*y[0]+x[1]*y[3]-x[3]*y[1]), P=[];
 for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){let v=[a,b,c,d];if(v.find(Boolean)===1)P.push(v)}
 const pk=x=>x.join(""),pi=new Map(P.map((x,i)=>[pk(x),i])),norm=v=>v.map(x=>mod(x*v.find(Boolean)));
 const ls=new Map(),key=a=>a.slice().sort((x,y)=>x-y).join(",");
 for(let i=0;i<40;i++)for(let j=i+1;j<40;j++)if(sp(P[i],P[j])===0){let a=R(40).filter(k=>sp(P[i],P[k])===0&&sp(P[j],P[k])===0);ls.set(key(a),a)}
 const L=[...ls.values()].sort((a,b)=>{for(let i=0;i<4;i++)if(a[i]!==b[i])return a[i]-b[i];return 0}),li=new Map(L.map((a,i)=>[key(a),i]));ck(L.length===40,"lines");
 const gens=P.map(v=>P.map(x=>pi.get(pk(norm(x.map((a,i)=>mod(a+sp(x,v)*v[i])))))));
 const compose=(a,b)=>b.map(x=>a[x]),id=R(40),gk=a=>String.fromCharCode(...a),group=[id],seen=new Set([gk(id)]);
 for(let k=0;k<group.length;k++)for(const g of gens){let h=compose(g,group[k]),s=gk(h);if(!seen.has(s)){seen.add(s);group.push(h)}}ck(group.length===25920,"PSp");
 const fromMask=s=>R(40).filter(i=>BigInt(s)&(1n<<BigInt(i))),A=selected.map(([p,l])=>[fromMask(p),fromMask(l)]),byP=new Map(A.map(([p],i)=>[key(p),i]));ck(new Set(A.flatMap(a=>a[0])).size===40&&new Set(A.flatMap(a=>a[1])).size===40,"tiling");
 const stab=[];
 for(const g of group){const a=A.map(([p])=>byP.get(key(p.map(i=>g[i]))));if(a.some(x=>x===undefined))continue;let good=true;for(let i=0;i<10;i++){const image=A[i][1].map(j=>li.get(key(L[j].map(p=>g[p]))));if(key(image)!==key(A[a[i]][1])){good=false;break}}if(good)stab.push({g,a})}
 ck(stab.length===80,"stabilizer");const N=stab.filter(({g})=>g.every((x,i)=>g[x]===i));ck(N.length===16,"N");
 const pairs=[];for(let i=0;i<10;i++)if(!pairs.some(p=>p.includes(i))){pairs.push([...new Set(N.map(n=>n.a[i]))].sort((a,b)=>a-b))}
 ck(pairs.length===5&&pairs.every(p=>p.length===2),"pairs");let flips=N.map(({a})=>pairs.reduce((v,p,i)=>v|((a[p[0]]===p[1]?1:0)<<i),0));const wt=x=>R(5).reduce((a,i)=>a+(x>>i&1),0);ck(new Set(flips).size===16&&flips.every(x=>wt(x)%2===0),"even flips");
 let five=stab.find(({a})=>{let t=R(10);for(let i=0;i<5;i++)t=compose(a,t);return key(a)!==""&&t.every((x,i)=>x===i)&&a.some((x,i)=>x!==i)});ck(five,"order5");const pairperm=pairs.map(p=>pairs.findIndex(q=>q.includes(five.a[p[0]])));ck(new Set(pairperm).size===5&&pairperm.every((p,i)=>p!==i),"5 cycle");
 const orbit10=new Set(stab.map(s=>s.a[0]));ck(orbit10.size===10,"transitive");ck(new Set(stab.map(s=>gk(s.a))).size===80,"faithful");
 const weights={};for(const x of flips)weights[wt(x)]=(weights[wt(x)]||0)+1;
 const rep={pairs,flips:flips.sort((a,b)=>a-b),weightEnumerator:weights,orderFivePairAction:pairperm,fullPointGroup:group.length,stabilizer:stab.length,faithfulApartmentAction:true};
 return rep;
}
console.log(JSON.stringify(verify([["8211","8211"],["277092499460","549760008832"],["69797412872","3221228544"],["589920","3538944"],["34896642176","154643988480"],["395520","34426847268"],["8598327808","275414843456"],["549890049024","13186891776"],["17216569344","68853710856"],["142019133440","561408"]]),null,2));
