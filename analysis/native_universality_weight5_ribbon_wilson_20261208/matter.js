function matter(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0),assert=(x,m)=>{if(!x)throw Error(m||"assert")},pop=x=>{let n=0;while(x){x&=x-1n;n++}return n},par=(a,b)=>pop(a&b)%2,eps=(a,b)=>a===b?0:a===0?1/Math.sqrt(2):-1/Math.sqrt(2);
let L=5,V=2*L*L,vid=(x,y,s)=>2*((x+L)%L+L*((y+L)%L))+s,fid=(x,y)=>(x+L)%L+L*((y+L)%L),edges=[],em=new Map();function e(a,b){return em.get(Math.min(a,b)+","+Math.max(a,b))}
for(let y=0;y<L;y++)for(let x=0;x<L;x++){let a=vid(x,y,0);for(let b of [vid(x,y,1),vid(x-1,y,1),vid(x,y-1,1)]){em.set(Math.min(a,b)+","+Math.max(a,b),edges.length);edges.push([a,b])}}
let faces=[];for(let y=0;y<L;y++)for(let x=0;x<L;x++){let v=[vid(x,y,0),vid(x,y,1),vid(x+1,y,0),vid(x+1,y-1,1),vid(x+1,y-1,0),vid(x,y-1,1)],f=0n;for(let i=0;i<6;i++)f^=1n<<BigInt(e(v[i],v[(i+1)%6]));faces.push(f)}
let stars=R(V).map(v=>edges.reduce((s,[a,b],i)=>a===v||b===v?s^1n<<BigInt(i):s,0n)),center=vid(0,0,0),fc=fid(0,0),neighbors=[];
for(let [x,y] of [[1,0],[0,1],[-1,0],[0,-1],[1,-1],[-1,1]]){let v=vid(x,y,0),f=fid(x,y),mid=R(V).find(k=>e(center,k)!==undefined&&e(k,v)!==undefined);let overlap=faces[fc]&faces[f];if(mid===undefined||pop(overlap)!==1)continue;let X=(1n<<BigInt(e(center,mid)))^(1n<<BigInt(e(mid,v))),Z=overlap;assert(stars.every((s,i)=>par(s,X)===+(i===v||i===center)));assert(faces.every((s,i)=>par(s,Z)===+(i===f||i===fc)));neighbors.push({x,y,v,f,X,Z})}
let pairs=neighbors.map(a=>neighbors.map(b=>par(a.X,b.Z)^par(a.Z,b.X))),triple=null;for(let i=0;i<neighbors.length;i++)for(let j=i+1;j<neighbors.length;j++)for(let k=j+1;k<neighbors.length;k++)if(pairs[i][j]^pairs[i][k]^pairs[j][k])triple=[i,j,k];assert(triple);
let [a,b,c]=triple.map(i=>neighbors[i]),seq=[a,c,b,a,c,b],mul=(u,v)=>({X:u.X^v.X,Z:u.Z^v.Z,sign:u.sign*v.sign*(par(u.Z,v.X)?-1:1)}),prod=seq.reduce((u,v)=>mul({...v,sign:1},u),{X:0n,Z:0n,sign:1});assert(prod.X===0n&&prod.Z===0n&&prod.sign===-1);
// Verify intermediate endpoints on both e and m sectors are two distinct particles with no extra endpoint.
let charges=new Set([a.v,b.v]),flux=new Set([a.f,b.f]),steps=[];function toggle(S,i){if(S.has(i))S.delete(i);else S.add(i)}
for(let t of seq){toggle(charges,center);toggle(charges,t.v);toggle(flux,fc);toggle(flux,t.f);assert(charges.size===2&&flux.size===2);steps.push({charges:[...charges],flux:[...flux]})}
let local=[];for(let mask=0;mask<8;mask++){let k=R(3).filter(i=>mask>>i&1).length,q=k%2,m=k+q,v=R(2**m).map(s=>{let x=1;for(let j=0;j<m;j+=2)x*=eps(s>>j&1,s>>(j+1)&1);return x}),norm=sum(v.map(x=>x*x)),z=0,raise=Array(v.length).fill(0);for(let s of R(v.length)){z=Math.max(z,Math.abs(v[s]*(m/2-R(m).filter(i=>s>>i&1).length)));for(let j=0;j<m;j++)if(s>>j&1)raise[s^(1<<j)]+=v[s]}assert(Math.abs(norm-1)<1e-12&&z<1e-12&&Math.max(...raise.map(Math.abs))<1e-12);local.push({mask,charge:q,halfFactors:m,selectedNorm:norm,gaussResidual:Math.max(z,...raise.map(Math.abs))})}
return {L,neighbors:neighbors.map(n=>({...n,X:n.X.toString(),Z:n.Z.toString()})),pairs,triple,steps,exchangePhase:prod.sign,local}
}
console.log(JSON.stringify(matter(),null,2));
