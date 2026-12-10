"use strict";
function verify(){
const R=n=>Array.from({length:n},(_,i)=>i),ck=(x,m)=>{if(!x)throw Error(m)},mod=(x,n)=>(x%n+n)%n,pc=x=>{let p=0;while(x){x&=x-1n;p++}return p};
let step=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let a of [-1,1])for(let b of [-1,1])step.push(R(3).map(h=>h===i?a:h===j?b:0));
function rank(rows){let piv=new Map();for(let r of rows){while(r){let j=r.toString(2).length-1;if(!piv.has(j)){piv.set(j,r);break}r^=piv.get(j)}}return piv.size}
let codes=[];
for(let k of [2,3,4,5]){let L=2*k,sites=[];for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(let z=0;z<L;z++)if((x+y+z)%2===0)sites.push([x,y,z]);let ids=new Map(sites.map((x,i)=>[x.join(),i])),idx=x=>ids.get(x.map(v=>mod(v,L)).join()),nbr=sites.map(x=>step.map(s=>idx(x.map((a,i)=>a+s[i])))),E=[],emap=new Map(),ek=(i,j)=>i<j?i+","+j:j+","+i;
for(let i=0;i<sites.length;i++)for(let j of nbr[i])if(i<j){emap.set(ek(i,j),E.length);E.push([i,j])}
let tris=[];for(let i=0;i<sites.length;i++)for(let j of nbr[i])if(j>i)for(let h of nbr[i])if(h>j&&nbr[j].includes(h))tris.push([i,j,h]);ck(E.length===24*k**3&&tris.length===32*k**3,"counts");
const bit=i=>1n<<BigInt(i),stars=sites.map((_,i)=>nbr[i].reduce((a,j)=>a|bit(emap.get(ek(i,j))),0n)),faces=tris.map(([i,j,h])=>bit(emap.get(ek(i,j)))|bit(emap.get(ek(i,h)))|bit(emap.get(ek(j,h))));
const rx=rank(stars),rz=rank(faces);ck(E.length-rx-rz===3,"homology");
let ds=[];for(let axis=0;axis<3;axis++){
let cut=E.reduce((a,[i,j],e)=>Math.abs(sites[i][axis]-sites[j][axis])===L-1?a|bit(e):a,0n);
ck(pc(cut)===8*k*k&&faces.every(f=>pc(f&cut)%2===0),"cut");
let used=new Set(),ncycles=0;for(let j=0;j<3;j++)if(j!==axis)for(let sign of [-1,1])for(let i=0;i<sites.length;i++)if(sites[i][axis]===0){let x=sites[i].slice(),cur=i,cycle=0n;for(let t=0;t<L;t++){let y=x.slice();y[axis]++;y[j]+=sign*(t%2?-1:1);let n=idx(y),e=emap.get(ek(cur,n));ck(!used.has(e),"disjoint");used.add(e);cycle|=bit(e);x=y;cur=n}ck(cur===i&&pc(cycle)===L&&pc(cycle&cut)===1,"winding");ck(stars.every(s=>pc(s&cycle)%2===0),"cycle");ncycles++}
ck(ncycles===8*k*k,"packing");ds.push({axis,cutWeight:pc(cut),edgeDisjointWindingCycles:ncycles,cycleLength:L})}
codes.push({k,V:sites.length,E:E.length,F:tris.length,rankX:rx,rankZ:rz,logical:E.length-rx-rz,dZ:L,dX:8*k*k,certificates:ds});
}
let nativeRecords=[];for(let k of [2,3,4,8,16,32]){let L=2*k;for(let t of [0,1,k-1,k,k+1]){let cnt=0;for(let x=0;x<L;x++)if((x<k)!==(mod(x+2*t,L)<k))cnt+=2*k*k;ck(cnt*16===128*k*k*Math.min(t%k,k-t%k),"native records");nativeRecords.push({k,t,crossings:cnt*16})}}
const f=(p)=>{let [x,y,z]=p.map(Math.cos),[a,b,c]=p.map(Math.sin);return [x*y*z-a*b*c,a*y*z+x*b*c,x*b*z-a*y*c,a*b*z+x*y*c]};
let nodes=[];for(let half of [0,1])for(let m=0;m<8;m++){let p=R(3).map(i=>Math.PI*((m>>i&1)+half/2)),v=f(p),s=Math.round(v[0]),h=1e-5,der=R(3).map(i=>R(3).map(j=>{let x=p.slice(),y=p.slice();x[j]+=h;y[j]-=h;return (f(x)[i+1]-f(y)[i+1])/(2*h*s)}));let det=der[0][0]*(der[1][1]*der[2][2]-der[1][2]*der[2][1])-der[0][1]*(der[1][0]*der[2][2]-der[1][2]*der[2][0])+der[0][2]*(der[1][0]*der[2][1]-der[1][1]*der[2][0]);ck(Math.abs(Math.abs(det)-1)<1e-7&&Math.hypot(...v.slice(1))<1e-10,"node");nodes.push({half,m,quasienergy:s===1?0:"pi",chirality:Math.sign(det)})}
// A5 action on P1(F5): PSL2(5) 60 permutations, and 5D augmentation rep. Four charge orbit Gram.
const inv=x=>R(5).find(y=>mod(x*y,5)===1),g=new Map();for(let a of R(5))for(let b of R(5))for(let c of R(5))for(let d of R(5))if(mod(a*d-b*c,5)===1){let p=R(6).map(x=>{let u=x===5?a:mod(a*x+b,5),v=x===5?c:mod(c*x+d,5);return v===0?5:mod(u*inv(v),5)});g.set(p.join(),p)}let G=[...g.values()];ck(G.length===60,"A5");
const tuple=i=>R(4).map(j=>Math.floor(i/6**j)%6),ix=a=>a.reduce((s,x,j)=>s+x*6**j,0),seen=new Set(),orbits=[];
for(let i=0;i<1296;i++)if(!seen.has(i)){let o=[...new Set(G.map(p=>ix(tuple(i).map(x=>p[x]))))];o.forEach(x=>seen.add(x));orbits.push(o)}
// use unnormalized average over orbit, projected via 6I-J at each tensor factor, exact Gram
let O=orbits.map(o=>o.map(tuple)),gram=O.map(A=>O.map(B=>A.reduce((s,a)=>s+B.reduce((t,b)=>t+a.reduce((v,x,j)=>v*(x===b[j]?5:-1),1),0),0)));
function modularRank(A){let p=101,rows=A.map(r=>r.map(x=>mod(x,p))),basis=[],row=0;for(let j=0;j<A.length;j++){let i=rows.findIndex((r,i)=>i>=row&&r[j]);if(i<0)continue;[rows[i],rows[row]]=[rows[row],rows[i]];let v=R(p).find(x=>mod(x*rows[row][j],p)===1);rows[row]=rows[row].map(x=>mod(x*v,p));for(let i=0;i<rows.length;i++)if(i!==row){let q=rows[i][j];rows[i]=rows[i].map((x,h)=>mod(x-q*rows[row][h],p))}basis.push(j);row++}return basis}
let basis=modularRank(gram);ck(basis.length===11,"singlet rank");let conn=new Set([basis[0]]);for(let i of conn)for(let j of basis)if(gram[i][j])conn.add(j);ck(conn.size===11,"overlap connected");
const char=G.map(p=>p.filter((x,i)=>x===i).length-1),char4=char.reduce((s,x)=>s+x**4,0)/60;ck(char4===11,"character");
return {codes,nativeRecords,weyl:{nodes,zeroEnergyChiralities:nodes.filter(x=>x.quasienergy===0).map(x=>x.chirality)},A5:{groupOrder:G.length,orbits:O.length,characterHistogram:char.reduce((h,x)=>(h[x]=(h[x]||0)+1,h),{}),singletDimension:char4,gramBasis:basis,basisGram:basis.map(i=>basis.map(j=>gram[i][j])),connectedRankOneProjectors:conn.size,operatorDimension:121}}
}
console.log(JSON.stringify(verify(),null,2));
